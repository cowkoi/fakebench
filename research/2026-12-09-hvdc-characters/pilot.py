#!/usr/bin/env python3
"""Pilot: LLM coder vs the DreamBank hand codes on a sample of norm dreams, thinking 'off' vs 'low'.
Compares at the level the hand codes keep: identity K (family/relatives/known merged), S (stranger/uncertain), O, P, E."""
import collections, concurrent.futures as cf, json, random, sys
import pandas as pd
sys.argv = ["x", "none"]
import llm_coder as L, hvdc

N = int(sys.argv_n) if hasattr(sys, "argv_n") else 24
df = pd.read_csv(f"{L.H}/data/train.csv")
rows = []
for s in ("norms-m", "norms-f"):
    d = df[df.id == s].reset_index(drop=True)
    for k in random.Random(11).sample(range(len(d)), N):
        if isinstance(d.report[k], str): rows.append((f"{s}-{k}", d.report[k], hvdc.parse_codes(d.character[k])))

MERGE = {**{c: "K" for c in "FMXBTADCIYHWRK"}, "U": "S", "S": "S", "O": "O", "P": "P", "E": "E"}


def merged(code):
    if code[1:] in ("ANI", "CZZ"): return code[0].replace("3", "1").replace("5", "1").replace("7", "1").replace("8", "1") + code[1:]
    n = {"3": "1", "5": "1", "7": "1", "8": "1", "4": "2", "6": "2"}.get(code[0], code[0])
    return n + code[1] + MERGE.get(code[2], code[2]) + code[3]


def run(think):
    out = {}
    with cf.ThreadPoolExecutor(12) as ex:
        futs = {ex.submit(L.call, t, 3, think): (i, t, g) for i, t, g in rows}
        for f in cf.as_completed(futs):
            i, t, g = futs[f]; d, u = f.result()
            codes = [c["code"] for dr in d.get("dreams", []) for c in dr.get("characters", [])]
            out[i] = (g, codes, u.get("completion_tokens", 0))
    return out


res = {}
for think in (sys.argv_think if hasattr(sys, "argv_think") else ("low",)):
    o = run(think); res[think] = o
    tp = fp = fn = 0; exact = 0; cnt_diff = []
    for i, (g, c, _) in o.items():
        gm = collections.Counter(merged(x) for x in g); cm = collections.Counter(merged(x) for x in c if len(x) == 4)
        inter = sum((gm & cm).values()); tp += inter; fp += sum(cm.values()) - inter; fn += sum(gm.values()) - inter
        exact += gm == cm; cnt_diff.append(sum(cm.values()) - sum(gm.values()))
    P, R = tp / max(tp + fp, 1), tp / max(tp + fn, 1)
    gi = hvdc.indices([g for g, _, _ in o.values()]); ci = hvdc.indices([[x for x in c if len(x) == 4] for _, c, _ in o.values()])
    print(f"\n== think={think}: {len(o)} dreams | code-level precision {P:.2f} recall {R:.2f} F1 {2*P*R/max(P+R,1e-9):.2f} | exact dream match {exact}/{len(o)}"
          f" | mean count diff {sum(cnt_diff)/len(cnt_diff):+.2f} | mean completion tokens {sum(x[2] for x in o.values())/len(o):.0f}")
    for k in ("chars/dream", "male %", "familiarity %", "friends %", "animal %"):
        print(f"   {k:16} hand {gi[k]}   llm {ci[k]}")
json.dump({k: {i: v for i, v in o.items()} for k, o in res.items()}, open(f"{L.H}/out/pilot.json", "w"))
