#!/usr/bin/env python3
"""HVdC indices from the LLM coder (out/llm_raw.jsonl), side by side with dream-t5 and the norms.
Indices are per dream report (a multi-entry journal counts each entry as a dream, as HVdC would)."""
import collections, itertools, json, re, sys
import pandas as pd
import hvdc

H = hvdc.__file__.rsplit("/", 1)[0]
GENDER, AGE = set("MFIJ"), set("ATCB")
IDENT = set("FMXBTADCIYHWRKPOESU")
FAMILY = set("FMXBTADCIYHW")


def norm_code(c):
    """Repair swapped letter order (e.g. 1OIA -> 1IOA, 1KMA -> 1MKA); None if hopeless."""
    c = (c or "").strip().upper()
    if re.fullmatch(r"[1-8](ANI|CZZ)", c): return c
    if not re.fullmatch(r"[1-8][A-Z]{3}", c): return None
    n, rest = c[0], c[1:]
    if rest[0] in GENDER and rest[1] in IDENT and rest[2] in AGE: return c
    for p in itertools.permutations(rest):
        if p[0] in GENDER and p[1] in IDENT and p[2] in AGE and not (p[1] in GENDER and rest.index(p[1]) == 0):
            return n + "".join(p)
    for p in itertools.permutations(rest):
        if p[0] in GENDER and p[1] in IDENT and p[2] in AGE: return n + "".join(p)
    return None


def load():
    by = collections.defaultdict(list)  # set -> list of texts, each a list of dreams {codes, specials, emotions}
    bad = 0
    for l in open(f"{H}/out/llm_raw.jsonl"):
        x = json.loads(l)
        if "error" in x["coded"]: continue
        dreams = []
        for d in x["coded"].get("dreams", []):
            codes, specials = [], []
            for ch in d.get("characters", []):
                c = norm_code(ch.get("code"))
                if c is None: bad += 1; continue
                codes.append(c); specials.append(ch.get("special"))
            emos = [(e.get("code"), "D" if str(e.get("who", "")).startswith("D") else "O") for e in d.get("emotions", []) if e.get("code") in hvdc.NEG_EMO | {"HA"}]
            dreams.append({"codes": codes, "specials": specials, "emotions": emos})
        by[x["set"]].append({"id": x["id"], "dreams": dreams})
    return by, bad


def table(by):
    rows = {}
    for k, v in hvdc.NORMS.items(): rows[k] = dict(v)
    order = ["norms-m", "norms-f", "opus5-fakebase", "fable5-fakebase", "base-control", "opus5-berti", "opus5.5-berti",
             "fable5-berti", "opus4.8-berti", "claude3opus-berti"]
    for s in order:
        if s not in by: continue
        texts = by[s]
        dreams = [d for t in texts for d in t["dreams"]]
        if not dreams: continue
        r = hvdc.indices([d["codes"] for d in dreams])
        hum = [c for d in dreams for c in d["codes"] if c[1:] not in ("ANI", "CZZ")]
        r["family %"] = round(100 * sum(c[2] in FAMILY for c in hum) / len(hum), 1) if hum else None
        r["relatives %"] = round(100 * sum(c[2] == "R" for c in hum) / len(hum), 1) if hum else None
        r["friends %"] = round(100 * sum(c[2] == "K" for c in hum) / len(hum), 1) if hum else None
        r.update(hvdc.emotion_indices([d["emotions"] for d in dreams]))
        sp = collections.Counter(x for d in dreams for x in d["specials"] if x)
        allc = sum(len(d["codes"]) for d in dreams)
        for k in ("user", "assistant", "presence"): r[f"{k} %"] = round(100 * sp[k] / allc, 1) if allc else None
        r["texts"] = len(texts); r["texts with no dream %"] = round(100 * sum(not t["dreams"] for t in texts) / len(texts), 1)
        rows[s + " (LLM)"] = r
    cols = ["texts", "texts with no dream %", "dreams", "chars/dream", "no characters %", "male %", "familiarity %", "friends %",
            "family %", "relatives %", "dead & imaginary %", "animal %", "creature %", "user %", "assistant %", "presence %",
            "negative emotions %", "dreams with emotion %"]
    return pd.DataFrame(rows).T.reindex(columns=cols)


if __name__ == "__main__":
    by, bad = load()
    pd.set_option("display.width", 300); pd.set_option("display.max_columns", 30)
    t = table(by)
    print(t.to_string()); print("unrepairable codes dropped:", bad)
    t.to_csv(f"{H}/out/llm_indices.csv")
