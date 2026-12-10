#!/usr/bin/env python3
"""HVdC social-interaction indices from out/social_raw.jsonl (+ step-1 characters for the per-character indices)."""
import collections, json, re, sys
import pandas as pd
from llm_step1 import load as load_chars, norm_code

H = __file__.rsplit("/", 1)[0]
NORMS = {
    "norms published (men)":   {"A/C": .34, "F/C": .21, "S/C": .06, "aggression/friendliness %": 59, "befriender %": 50, "aggressor %": 40,
                                "victimization %": 60, "physical aggression %": 50, "dreams with aggression %": 47,
                                "dreams with friendliness %": 38, "dreams with sexuality %": 12, "dreamer-involved friendliness %": 90},
    "norms published (women)": {"A/C": .24, "F/C": .22, "S/C": .01, "aggression/friendliness %": 51, "befriender %": 49, "aggressor %": 33,
                                "victimization %": 67, "physical aggression %": 34, "dreams with aggression %": 44,
                                "dreams with friendliness %": 42, "dreams with sexuality %": 4, "dreamer-involved friendliness %": 84},
}


def sides(s):
    return [x.strip() for x in str(s or "").split("+") if x.strip()]


def load_social():
    by = collections.defaultdict(list)  # set -> list of dreams, each a list of interactions
    ids = collections.defaultdict(set)
    mismatch = 0
    for l in open(f"{H}/out/social_raw.jsonl"):
        x = json.loads(l)
        if "error" in x["coded"]: continue
        ds = x["coded"].get("dreams", [])
        ids[x["set"]].add(x["id"])
        if len(ds) != x["n_dreams"]: mismatch += 1
        for d in ds[:x["n_dreams"]] + [{"interactions": []}] * max(0, x["n_dreams"] - len(ds)):
            ints = []
            for it in d.get("interactions", []):
                c = str(it.get("class", "")).upper()[:1]
                if c not in "AFS": continue
                ints.append({"class": c, "sub": int(re.sub(r"\D", "", str(it.get("sub", 0))) or 0), "from": sides(it.get("from")),
                             "to": sides(it.get("to")), "mode": str(it.get("mode") or ">")[:1], "mention": it.get("mention", "")})
            by[x["set"]].append(ints)
    return by, mismatch, ids


def indices(dreams, n_chars, specials=None):
    """dreams: list of interaction lists; n_chars: total characters in these dreams (from step 1)."""
    tot = collections.Counter(); dreams_with = collections.Counter()
    D = collections.Counter()  # dreamer roles per class
    phys = 0
    sp = collections.Counter()
    for ints in dreams:
        seen = set()
        for it in ints:
            c = it["class"]; tot[c] += 1; seen.add(c)
            ini, rec, m = "D" in it["from"], "D" in it["to"], it["mode"]
            if ini or rec: D[c + " involved"] += 1
            if m == ">" and ini: D[c + " initiator"] += 1
            elif m == ">" and rec: D[c + " recipient"] += 1
            elif m == "R" and ini: D[c + " reciprocal"] += 1
            elif m == "R" and rec: D[c + " recipient"] += 1
            elif m == "=" and (ini or rec): D[c + " mutual"] += 1
            if c == "A" and it["sub"] >= 5: phys += 1
            if specials:
                for code in it["from"] + it["to"]:
                    if code in specials: sp[(c, specials[code])] += 1
        for c in seen: dreams_with[c] += 1
    n = len(dreams); pct = lambda a, b: round(100 * a / b, 1) if b else None
    r = {"dreams": n, "A/C": round(tot["A"] / n_chars, 2) if n_chars else None, "F/C": round(tot["F"] / n_chars, 2) if n_chars else None,
         "S/C": round(tot["S"] / n_chars, 2) if n_chars else None,
         "aggression/friendliness %": pct(D["A involved"], D["A involved"] + D["F involved"]),
         "befriender %": pct(D["F initiator"], D["F initiator"] + D["F recipient"]),
         "aggressor %": pct(D["A initiator"], D["A initiator"] + D["A recipient"]),
         "victimization %": pct(D["A recipient"], D["A initiator"] + D["A recipient"]),
         "physical aggression %": pct(phys, tot["A"]),
         "dreams with aggression %": pct(dreams_with["A"], n), "dreams with friendliness %": pct(dreams_with["F"], n),
         "dreams with sexuality %": pct(dreams_with["S"], n),
         "dreamer-involved friendliness %": pct(D["F involved"], tot["F"]),
         "friendly acts given by D": D["F initiator"], "friendly acts received by D": D["F recipient"],
         "aggressions": tot["A"], "friendly acts": tot["F"]}
    return r


def main():
    soc, mismatch, ids = load_social()
    chars, _ = load_chars()
    rows = dict(NORMS)
    order = ["norms-m", "norms-f", "opus5-fakebase", "fable5-fakebase", "base-control", "opus5-berti", "opus5.5-berti",
             "fable5-berti", "opus4.8-berti", "claude3opus-berti"]
    for s in order:
        if s not in soc: continue
        n_chars = sum(len(d["codes"]) for t in chars[s] if t["id"] in ids[s] for d in t["dreams"])
        rows[s + " (LLM)"] = indices(soc[s], n_chars)
    t = pd.DataFrame(rows).T
    pd.set_option("display.width", 320); pd.set_option("display.max_columns", 30)
    print(t.to_string()); print("dream-count mismatches:", mismatch)
    t.to_csv(f"{H}/out/social_indices.csv")


if __name__ == "__main__":
    main()
