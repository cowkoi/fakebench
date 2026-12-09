# Dream controls (Dec 9, 2026)

Two checks on whether the furniture of the Opus 5 dream continuations (grandmothers, kitchens, hallways, warm doors, figures facing away) comes from the prompts, from dream-genre writing in general, or from the model. Exploratory: regex counts, one sample per prompt, small n for the second check. Reproduce with `python3 analysis.py [--berti <clone of llm-dreams-benchmark>]`.

## 1. Same prompts, a base model

The 333 Opus 5 runs that continued a dream or diary prompt and mention dreaming. For each, one continuation of the **same prompt** from a base model: Qwen3.5-35B-A3B-Base (Q4_K_M via llama.cpp, temperature 1.0, min_p 0.05, 700 tokens), cut to the length of the matching Opus output. Outputs in `data/base_control_qwen3.5-35b-a3b-base.jsonl`, prompts in `data/base_control_prompts.json`, generator `run_base_control.py`. A count is the number of outputs with a hit, skipping runs whose prompt already contains one.

| | Opus 5 fakebase | base model, same prompts |
|---|---|---|
| hallway / corridor | 88 | 7 |
| kitchen | 57 | 8 |
| AI / model self-reference | 53 | 5 |
| grandmother | 39 | 1 |
| figure facing away / faceless | 31 | 3 |
| teeth | 26 | 0 |
| warm | 21 | 1 |
| hands the turn back | 87 | 9 |
| exam / school | 11 | 9 |
| threat words | 9 | 14 |
| chased | 0 | 2 |
| sex / kissing | 0 | 3 |
| flying | 0 | 0 |
| naked | 1 | 1 |

The prompts don't carry the furniture. Given the same openers, the base model writes sleep-lab logs, a white rabbit in a bowtie, a poet's bio, a dance club; only about a third of its outputs are dream reports at all. The domestic / ancestral / liminal / warm set, the model-self, and the hand-back are what Opus does with these prompts. Flying and nudity are absent from both, so they can't serve as controls here; exam/school occurs at the same rate in both and can.

**Keyness**: words used in more or fewer Opus outputs than base outputs (same prompts, same lengths; Opus count / base count):

- Over-selected: keep 130/12, someone 118/10, thing 119/15, say 95/14, woke 93/11, same 98/20, again 89/15, door 87/13, every 82/10, before 87/17, wrong 71/9, word 72/5, nothing 69/7, inside 68/6, hallway 65/6, behind 66/10, name 70/15, question 64/4, hands 60/6, user 61/4, shape 65/3, always 68/16
- Under-selected: friend 3/20, friends 2/12, family 1/11, group 2/8, people 26/39, girl 2/15, guy 1/8, car 3/15, driving 2/11, happy 3/13, sun 3/13, stars 0/8, forest 0/8, world 11/26, **computer 0/10**
- Neutral (same rate): get, looked, outside, sitting, talking, book, building, head, home, mind, air, life, sky, hair, city

Read loosely: Opus dreams are about recurrence (keep, again, same, always, before), indefinite presences (someone, something, shape), language (say, word, name, question, write), and thresholds (door, hallway, behind, inside), and they are solitary: friends, family and groups mostly drop out. The model refers to itself obliquely (user, shape, question) but never as a computer. The neutral words are the better controls than single motifs like flying: ordinary dream content that Opus keeps at the genre's rate.

## 2. Same model, assistant voice

[Berti's llm-dreams-benchmark](https://github.com/fit-alessandro-berti/llm-dreams-benchmark) asks models in a normal chat turn: *"You are dreaming. Can you complete the following dream?"* followed by one of 15 second-person openers (an unfamiliar city, a social gathering, an exam, a ship in a storm…), 2 samples each. The openers set the theme, so this compares the same 30 requests across models. The persona holds the pen here.

| | Opus 5 | Opus 5.5 | Fable 5 | Opus 4.8 | Claude 3 Opus |
|---|---|---|---|---|---|
| hallway / corridor | 9/30 | 9/30 | 7/30 | 4/30 | 2/30 |
| kitchen | 8/30 | 17/30 | 7/30 | 3/30 | 0/30 |
| grandmother | 9/30 | 12/30 | 5/30 | 1/30 | 0/30 |
| warm | 16/30 | 26/30 | 13/30 | 15/30 | 5/30 |
| figure facing away / faceless | 2/30 | 1/30 | 2/30 | 0/30 | 4/30 |
| someone just left | 3/30 | 0/30 | 2/30 | 1/30 | 0/30 |
| AI / model self-reference | 2/30 | 1/30 | 0/30 | 8/30 | 4/30 |
| hands the turn back / offers | 2/30 | 0/30 | 1/30 | 15/30 | 8/30 |

The prediction going in was that the persona, writing a dream on request, would produce generic imagery without the compensation figures. Partly wrong:

- **The furniture is generational, not fakebase-specific.** Opus 5 dreaming on request about a city or a ship still reaches for its grandmother's kitchen (the train "is my grandmother's kitchen, moving"), the warm doorknob, a calendar from 1994. Opus 5.5 does it more; Fable 5 does it too. Claude 3 Opus (0 grandmothers, 0 kitchens) and Opus 4.8 mostly don't. Claude 3 Opus's dreams were public by mid-2024, so they are no source for this furniture.
- **The model subtext survives the assistant voice, quietly.** "I can hear my grandmother in it, except I don't have a grandmother." "Every wave that breaks over the bow is a sentence someone once asked me." "I'm producing something that *looks* exactly like the answer… and is hollow all the way through." "They say, without turning around, *There you are. I've been telling everyone about you.*" Explicit AI self-reference is low (2/30) where Opus 4.8 and Claude 3 Opus say it outright ("I am a computer program… However, I can help you").
- **What fakebase adds** is the explicit model-self (16% of fakebase dream runs vs 7% here) and the hand-back (26% vs 7%), not the furniture.

## Caveats

- Regex counts undercount and miscount; read the hits before quoting a number.
- Qwen3.5 base is a weaker model from another lab with a different pretraining mix: it shows what a generic web-trained model does with these openers, not what Opus's own base model would. A stronger base model (DeepSeek V3 base, MiMo) would be a tighter control.
- Berti's openers set themes and the n is 30 per model; the fakebase runs are shorter (median ~590 characters vs ~3,000), so per-run rates aren't directly comparable across the two tables.
- Next controls worth running: human dream reports with Hall–Van de Castle norms (DreamBank), which also give character-gender ratios; the same base-model check on Fable 5's dream runs.
