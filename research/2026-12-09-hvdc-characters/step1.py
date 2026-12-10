#!/usr/bin/env python3
"""Step 1: HVdC character + emotion indices per set, from dream-t5 output (out/raw.jsonl).
Validation: dream-t5 on the norm dreams vs the hand codes of the same dreams vs the published norms."""
import collections, json, os, re, sys
import pandas as pd
import hvdc
from run_coder import sets, H

STATUS = lambda s: ("ANI" if "animal" in s else "CZZ" if "creature" in s else None,
                    ("2" if s.startswith("group") else "1"), "dead" in s, "imaginary" in s)
SEX = {"male": "M", "female": "F", "indefinite": "I", "joint": "J"}
IDENT = {"known": "K", "stranger": "S", "occupational": "O", "prominent": "P", "ethnic": "E", "uncertain": "U"}
AGE = {"adult": "A", "teenager": "T", "child": "C", "baby": "B"}
EMO = {"afraid": "AP", "angry": "AN", "happy": "HA", "sad": "SD", "confused": "CO"}
FAMILY_RX = re.compile(r"\b(mother|father|mom|mum|mommy|dad|daddy|parents?|brother|sister|siblings?|son|daughter|husband|wife|"
                       r"grand(mother|father|ma|pa|parents?)|nana|granny|aunt|uncle|cousin|niece|nephew|in-laws?)\b", re.I)


def parse(raw):
    codes = []
    for seg in re.findall(r"\[CODE\](.*?)(?=\[CODE\]|\[EMOTION\]|\[SYMBOL\]|</s>|$)", raw):
        st = re.search(r"status is ([a-z ]+?)(?:,|$)", seg)
        if not st: continue
        kind, num, dead, imag = STATUS(st.group(1).strip())
        if kind == "ANI": codes.append(num + "ANI"); continue
        if kind == "CZZ": codes.append(num + "CZZ"); continue
        m = re.search(r"sex is (\w+), identity is (\w+), age is (\w+)", seg)
        if not m: continue
        n = {"1": "3", "2": "4"}[num] if dead else {"1": "5", "2": "6"}[num] if imag else num
        codes.append(n + SEX.get(m.group(1), "I") + IDENT.get(m.group(2), "U") + AGE.get(m.group(3), "A"))
    emos = []
    for e in re.findall(r"\[EMO\](.*?)(?=\[EMO\]|</s>|$)", raw):
        w = re.search(r"\b(afraid|angry|happy|sad|confused)\b", e)
        if w: emos.append((EMO[w.group(1)], "D" if e.strip().startswith("dreamer") else "O"))
    return codes, emos


def main():
    raw = {}
    for l in open(f"{H}/out/raw.jsonl"):
        x = json.loads(l); raw[x["id"]] = x
    texts = {i: (s, t) for s, i, t in sets()}
    by = collections.defaultdict(list)
    for i, (s, t) in texts.items():
        if i in raw: by[s].append((i, t, *parse(raw[i]["raw"]), raw[i]["truncated"]))
    order = ["norms-m", "norms-f", "opus5-fakebase", "fable5-fakebase", "base-control", "opus5-berti", "opus5.5-berti",
             "fable5-berti", "opus4.8-berti", "claude3opus-berti"]
    rows = {}
    for k, v in hvdc.NORMS.items(): rows[k] = dict(v)
    df = pd.read_csv(f"{H}/data/train.csv")
    for s in ("norms-m", "norms-f"):
        rows[f"{s} hand codes"] = hvdc.indices([hvdc.parse_codes(x) for x in df[df.id == s].character])
    for s in order:
        if s not in by: continue
        L = by[s]
        r = hvdc.indices([c for _, _, c, _, _ in L])
        r.update(hvdc.emotion_indices([e for _, _, _, e, _ in L]))
        r["family mentioned %"] = round(100 * sum(bool(FAMILY_RX.search(t)) for _, t, _, _, _ in L) / len(L), 1)
        r["truncated %"] = round(100 * sum(tr for *_, tr in L) / len(L), 1)
        rows[s + (" dream-t5" if s.startswith("norms") else "")] = r
    for s in ("norms-m", "norms-f"):  # family lexicon on the norm dreams themselves, for comparison
        pass
    cols = ["dreams", "chars/dream", "no characters %", "male %", "familiarity %", "friends %", "dead & imaginary %",
            "animal %", "creature %", "family mentioned %", "negative emotions %", "dreams with emotion %", "truncated %"]
    t = pd.DataFrame(rows).T.reindex(columns=cols)
    pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
    print(t.to_string())
    t.to_csv(f"{H}/out/step1_indices.csv")
    json.dump({s: [(i, c, e) for i, _, c, e, _ in L] for s, L in by.items()}, open(f"{H}/out/step1_codes.json", "w"))


if __name__ == "__main__":
    main()
