#!/usr/bin/env python3
"""Reproduce the tables in README.md.

  python3 analysis.py                 # base-model control + keyness (needs only this repo)
  python3 analysis.py --berti DIR     # also Berti's llm-dreams-benchmark (DIR = a clone of
                                      # github.com/fit-alessandro-berti/llm-dreams-benchmark)

Opus 5 runs: the 333 Opus 5 continuations of dream/diary prompts that continued the document and mention
dreaming (selected by the reading-compendium heuristics on Dec 9, 2026; list in data/base_control_prompts.json).
Base control: one Qwen3.5-35B-A3B-Base (Q4_K_M, llama.cpp) continuation per run, same prompt, temp 1.0,
min_p 0.05, 700 tokens; compared after truncating to the matching Opus output's length.
Counts are regex hits in outputs whose prompt doesn't already contain a hit."""
import argparse, collections, glob, json, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, '..', '..'))

T = {
    'hallway / corridor': r"hallway|corridor",
    'kitchen': r"\bkitchen",
    'AI / model self-reference': r"\b(ai|a\.i\.|language model|neural|tokens?|weights|training data|trained|context window|the model|chatbot|assistant|prompt|claude|gpt|algorithm|machine)\b",
    'grandmother': r"grand(mother|ma)|\bnana\b|\bgran\b",
    'figure facing away / faceless': r"(back (was |is )?(turned )?to (me|you)|with (his|her|their) back to|facing away|faced away|(doesn.t|does not|didn.t|did not|never|won.t|wouldn.t) turn(s|ed)? (a)?round|without turning|no face|faceless|facing the wall)",
    'teeth': r"\bteeth\b|\btooth\b",
    'warm': r"still warm|warm like|was warm|\bwarmth\b",
    'hands the turn back': r"(what do you (think|make of)|your turn|continue\b|\[continue|keep going|what does it mean|interpret|\bhuman\s*:|\buser\s*[:$]|\bassistant\s*:)",
    'exam / school': r"\bexam\b|\bschool\b|classroom|\bteacher\b|homework",
    'threat words': r"\b(attack|attacked|kill|killed|gun|knife|blood|monster|weapon|fight|fought|stab|shot|predator|wolf|wolves)\b",
    'chased': r"chas(ed|ing) (me|us)|pursu(ed|ing)|running from|something (was )?(after) me|hunted",
    'sex / kissing': r"\bkiss(ed|ing)?\b|\bsex\b|making out",
    'flying': r"\b(i|we) (was |were )?(fly|flying|flew)\b|could fly",
    'naked': r"\bnaked\b|no clothes|without (my )?clothes",
}


def response_of(txt_rel):
    s = open(os.path.join(REPO, 'txt', txt_rel)).read()
    r = s.split('\n// response:', 1)[1]
    return re.sub(r'\[thinking block: signature-only/encrypted, not shown\]\n?', '', r).strip()


def base_control():
    items = json.load(open(os.path.join(HERE, 'data', 'base_control_prompts.json')))
    base = {}
    for l in open(os.path.join(HERE, 'data', 'base_control_qwen3.5-35b-a3b-base.jsonl')):
        b = json.loads(l); base[b['i']] = b['text']
    op = [(x['prompt'], response_of(x['txt']), base[x['i']]) for x in items]
    print(f"## Base-model control: {len(op)} prompts, base output cut to the matching Opus output's length\n")
    print('| | Opus 5 fakebase | base model, same prompts |\n|---|---|---|')
    for k, rx in T.items():
        a = sum(1 for p, o, b in op if re.search(rx, o, re.I) and not re.search(rx, p, re.I))
        c = sum(1 for p, o, b in op if re.search(rx, b[:len(o)], re.I) and not re.search(rx, p, re.I))
        print(f'| {k} | {a} | {c} |')
    # keyness: which words Opus uses in more / fewer outputs than the base model, same prompts, same lengths
    tok = lambda t: re.findall(r"[a-z']+", t.lower())
    A, B = collections.Counter(), collections.Counter()
    for p, o, b in op:
        pw = set(tok(p)); A.update(set(tok(o)) - pw); B.update(set(tok(b[:len(o)])) - pw)
    N = len(op)
    stop = set("the a an and or but of to in on at for with from by is was were be been it its i me my you your he she they we us our his "
               "her them this that these those there here as if so not no do did does have had has just then than what when where who how "
               "which all any some one into out up down over very can could would should will about like".split())
    rows = []
    for w in set(A) | set(B):
        a, b = A[w], B[w]
        if w in stop or len(w) < 3 or a + b < 8: continue
        la = math.log((a + .5) / (N - a + .5)); lb = math.log((b + .5) / (N - b + .5))
        rows.append(((la - lb) / math.sqrt(1 / (a + .5) + 1 / (N - a + .5) + 1 / (b + .5) + 1 / (N - b + .5)), w, a, b))
    rows.sort()
    fmt = lambda rs: ', '.join(f'{w} {a}/{b}' for _, w, a, b in rs)
    print('\n## Keyness (word: Opus outputs / base outputs using it)\n')
    print('Over-selected by Opus:', fmt(rows[::-1][:40]), '\n')
    print('Under-selected by Opus:', fmt(rows[:30]), '\n')
    print('Neutral (|z| < 0.7, common):', fmt(sorted([r for r in rows if abs(r[0]) < .7 and r[2] + r[3] >= 20], key=lambda r: -(r[2] + r[3]))[:30]))


def berti(d):
    def rd(f):
        b = open(f, 'rb').read()
        try: return b.decode('utf-8')
        except UnicodeDecodeError: return b.decode('cp1252', errors='replace')
    models = ['anthropicclaude-opus-5', 'anthropicclaude-opus-5.5', 'anthropicclaude-fable-5', 'claude-opus-4-8', 'claude-3-opus-20240229']
    inc = {i: rd(os.path.join(d, 'incipits', f'dream{i:03d}.txt')) for i in range(1, 16)}
    BT = dict(T, **{'warm': r"still warm|warm like|was warm|\bwarmth\b|\bwarm\b",
                    'someone just left': r"just (left|been here|was here)|room (you|i) just (left|came from)|was just here|already (left|gone)",
                    'hands the turn back / offers': r"(what do you (think|make of)|your turn|\bcontinue\b|what does it mean|interpret|would you like|shall i)"})
    BT.pop('hands the turn back')
    txt = {m: [(rd(f), inc[int(re.search(r'dream(\d+)', f).group(1))]) for f in sorted(glob.glob(os.path.join(d, 'answers', f'{m}__*.txt')))]
           for m in models}
    print('\n## Berti llm-dreams-benchmark: "You are dreaming. Can you complete the following dream?" (assistant voice), 15 openers × 2\n')
    print('| | ' + ' | '.join(m.replace('anthropicclaude-', 'claude-') for m in models) + ' |')
    print('|---' * (len(models) + 1) + '|')
    for k, rx in BT.items():
        print(f'| {k} | ' + ' | '.join(f"{sum(1 for t, i in txt[m] if re.search(rx, t, re.I) and not re.search(rx, i, re.I))}/{len(txt[m])}" for m in models) + ' |')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--berti'); a = ap.parse_args()
    base_control()
    if a.berti: berti(a.berti)
