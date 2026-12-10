#!/usr/bin/env python3
"""HVdC step 3 indices (settings, misfortune / good fortune, success / failure) from out/fate_raw.jsonl."""
import collections, json, re
import pandas as pd

H = __file__.rsplit("/", 1)[0]
NORMS = {
    "norms published (men)":   {"indoor %": 48, "familiar setting %": 62, "distorted % of settings": 2, "unfamiliar % of settings": 19,
                                "questionable % of settings": 38, "no setting %": 2, "dreams with misfortune %": 36,
                                "misfortunes to dreamer %": 71, "bodily misfortunes %": 29, "M1 obstacle/lost/late %": 28,
                                "dreams with good fortune %": 6, "dreams with success %": 15, "dreams with failure %": 15,
                                "dreamer-involved success %": 51},
    "norms published (women)": {"indoor %": 61, "familiar setting %": 79, "distorted % of settings": 6, "unfamiliar % of settings": 10,
                                "questionable % of settings": 43, "no setting %": 1, "dreams with misfortune %": 33,
                                "misfortunes to dreamer %": 67, "bodily misfortunes %": 35, "M1 obstacle/lost/late %": 30,
                                "dreams with good fortune %": 6, "dreams with success %": 8, "dreams with failure %": 10,
                                "dreamer-involved success %": 42},
}


def has_d(who): return "D" in [x.strip() for x in str(who or "").split("+")]


def load():
    by = collections.defaultdict(list); mismatch = 0
    for l in open(f"{H}/out/fate_raw.jsonl"):
        x = json.loads(l)
        if "error" in x["coded"]: continue
        ds = x["coded"].get("dreams", [])
        if len(ds) != x["n_dreams"]: mismatch += 1
        ds = ds[:x["n_dreams"]] + [{}] * max(0, x["n_dreams"] - len(ds))
        for d in ds: by[x["set"]].append(d)
    return by, mismatch


def indices(dreams):
    st = [s for d in dreams for s in (d.get("settings") or []) if str(s.get("location", "")).upper() != "NS"]
    loc = collections.Counter(str(s.get("location", "")).upper()[:1] for s in st)
    fam = collections.Counter(str(s.get("familiarity") or "").upper()[:1] for s in st)
    kind = collections.Counter(s.get("kind") for s in st)
    ns = sum(1 for d in dreams if not [s for s in (d.get("settings") or []) if str(s.get("location", "")).upper() != "NS"])
    mis = [m for d in dreams for m in (d.get("misfortunes") or [])]
    sub = collections.Counter(int(re.sub(r"\D", "", str(m.get("sub", 0))) or 0) for m in mis)
    su = [x for d in dreams for x in (d.get("successes") or [])]; fl = [x for d in dreams for x in (d.get("failures") or [])]
    dsu, dfl = sum(has_d(x.get("who")) for x in su), sum(has_d(x.get("who")) for x in fl)
    n, S, M = len(dreams), len(st), len(mis)
    pct = lambda a, b: round(100 * a / b, 1) if b else None
    return {"dreams": n, "settings/dream": round(S / n, 2) if n else None, "indoor %": pct(loc["I"], loc["I"] + loc["O"]),
            "familiar setting %": pct(fam["F"], fam["F"] + fam["U"]), "distorted % of settings": pct(fam["D"], S),
            "unfamiliar % of settings": pct(fam["U"], S), "questionable % of settings": pct(fam["Q"], S), "no setting %": pct(ns, n),
            "machine settings %": pct(kind["machine"], S), "abstract settings %": pct(kind["abstract"], S),
            "dreams with misfortune %": pct(sum(bool(d.get("misfortunes")) for d in dreams), n),
            "misfortunes to dreamer %": pct(sum(has_d(m.get("who")) for m in mis), M),
            "bodily misfortunes %": pct(sub[5] + sub[6], M), "M1 obstacle/lost/late %": pct(sub[1], M), "M6 death %": pct(sub[6], M),
            "dreams with good fortune %": pct(sum(bool(d.get("good_fortunes")) for d in dreams), n),
            "dreams with success %": pct(sum(bool(d.get("successes")) for d in dreams), n),
            "dreams with failure %": pct(sum(bool(d.get("failures")) for d in dreams), n),
            "dreamer-involved success %": pct(dsu, dsu + dfl), "misfortunes": M, "successes": len(su), "failures": len(fl)}


def main():
    by, mismatch = load()
    rows = dict(NORMS)
    for s in ["norms-m", "norms-f", "opus5-fakebase", "fable5-fakebase", "base-control", "opus5-berti", "opus5.5-berti",
              "fable5-berti", "opus4.8-berti", "claude3opus-berti"]:
        if s in by: rows[s + " (LLM)"] = indices(by[s])
    t = pd.DataFrame(rows).T
    pd.set_option("display.width", 340); pd.set_option("display.max_columns", 30)
    print(t.to_string()); print("dream-count mismatches:", mismatch)
    t.to_csv(f"{H}/out/fate_indices.csv")


if __name__ == "__main__":
    main()
