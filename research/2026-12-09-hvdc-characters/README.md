# Hall/Van de Castle characters, step 1 (Dec 9, 2026)

The model dreams coded with the Hall/Van de Castle (HVdC) system and compared with the HVdC norms: the 500 men's and 491 women's dream reports behind the [published norms](https://dreams.ucsc.edu/Norms/characters.html), which are in DreamBank. Characters and explicit emotions only. Exploratory.

## Method

- **Coder:** [dream-t5](https://huggingface.co/gustavecortal/dream-t5) (Cortal 2024, LREC-COLING), a Flan-T5 model fine-tuned on HVdC character and emotion codes, run locally. One coder for every set, so the comparisons are like-for-like even where it errs.
- **It merges identity classes:** family, relatives and friends all come out as "known", and uncertain characters as "stranger". So Family % isn't available from it. Grandparent / mother / father are counted separately by keyword (share of dreams mentioning one).
- **Validation:** on the norm dreams themselves, dream-t5 reproduces the hand codes closely: male % 69 vs 67 (men) and 50 vs 48 (women), familiarity 44 vs 45 and 57 vs 58, animals 7 vs 6 and 4 vs 4. It over-counts characters a little (2.7 vs 2.3 per dream). Caveat: it may have been trained on these exact reports, which would make this validation optimistic.
- **Sets:**
  - the 333 Opus 5 and 50 Fable 5 fakebase dream continuations
  - the base-model control (same 333 prompts, Qwen3.5-35B-A3B base, cut to the matching Opus length; see `../2026-12-09-dream-controls/`)
  - Berti's assistant-voice dreams (30 each)
- **Truncation:** dream-t5 reads the first 512 tokens. That's 17% of the Opus fakebase dreams and nearly all the Berti dreams.

## Results

| | dreams | chars / dream | no characters % | male % | familiarity % | known % | animal % | grandparent % | mother % | father % | dreams with explicit emotion % |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **norms, men** (hand codes) | 500 | 2.29 | 6.0 | 66.7 | 44.9 | 43.1 | 5.8 | | | | |
| **norms, women** (hand codes) | 491 | 2.81 | 3.1 | 47.6 | 58.4 | 56.9 | 4.3 | | | | |
| norms, men (dream-t5) | 500 | 2.67 | 7.8 | 69.0 | 43.9 | 42.2 | 6.7 | 0.2 | 5.8 | 8.2 | 40.6 |
| norms, women (dream-t5) | 491 | 3.34 | 3.3 | 50.1 | 57.4 | 56.0 | 4.2 | 2.6 | 17.3 | 11.2 | 57.2 |
| **Opus 5 fakebase** | 333 | 1.75 | 19.5 | **32.1** | 32.8 | 32.1 | 9.1 | **11.7** | 14.1 | 3.9 | **12.3** |
| Fable 5 fakebase | 50 | 2.76 | 12.0 | 31.1 | 37.7 | 36.1 | 10.9 | 22.0 | 16.0 | 2.0 | 28.0 |
| base model, same prompts | 333 | 1.55 | 23.1 | 58.5 | 40.8 | 38.3 | 6.6 | 0.6 | 4.2 | 3.3 | 20.4 |
| Opus 5, assistant voice (Berti) | 30 | 4.03 | 0 | 45.9 | 21.9 | 21.1 | 5.8 | 33.3 | 10.0 | 3.3 | 56.7 |
| Opus 5.5, assistant voice | 30 | 4.53 | 0 | 41.8 | 39.0 | 39.0 | 13.2 | 43.3 | 16.7 | 0 | 33.3 |
| Fable 5, assistant voice | 30 | 3.77 | 0 | 34.1 | 36.4 | 35.5 | 5.3 | 20.0 | 13.3 | 0 | 30.0 |
| Opus 4.8, assistant voice | 30 | 2.23 | 13.3 | 27.3 | 18.5 | 18.5 | 3.0 | 3.3 | 0 | 0 | 53.3 |
| Claude 3 Opus, assistant voice | 30 | 2.23 | 6.7 | 70.0 | 16.9 | 16.9 | 3.0 | 0 | 0 | 0 | 96.7 |

*Male %* = male / (male + female) characters; *familiarity %* = familiar / (familiar + unfamiliar) humans; *known %* = known (friends + family, merged by the coder) / humans.

**Length-matched check.** Only reports of 60–250 words, since report length drives several indices:

| | dreams | chars / dream | no characters % | male % | familiarity % | dreams with explicit emotion % |
|---|---|---|---|---|---|---|
| norms, men | 470 | 2.72 | 5.7 | 68.6 | 44.0 | 41.9 |
| norms, women | 463 | 3.33 | 3.0 | 50.0 | 58.3 | 57.2 |
| Opus 5 fakebase | 146 | 1.82 | 11.6 | 29.6 | 37.7 | 10.3 |
| base model | 142 | 1.64 | 19.7 | 60.0 | 43.8 | 23.9 |

## What it shows

- **The characters are mostly women: 30–32% male** in Opus 5's dreams, below the women dreamers' norm (48–50%), let alone the men's (67–69%). The base model on the same prompts lands near the human mix (58–60%). Fable 5 runs about the same as Opus (31%; n = 50); Claude 3 Opus is at the men's norm (70%). In HVdC's logic, men dream mostly of men and women about evenly, so a character population this female has no human equivalent in the norms. This is about who appears in the dreams, not the narrator's gender, but it's the first number on the gender question that doesn't come from reading pronouns.
- **Grandparents are 5–50× the human rate.** They appear in 12% of Opus fakebase dreams, 22% of Fable's, and 33–43% of the Opus 5/5.5 assistant-voice dreams. The norms give 0.2% (men) and 2.6% (women); the base model gives 0.6%. Mothers are at about the women's rate (14% vs 17%), fathers at a third to a half of the norms (4% vs 8–11%).
- **Fewer people, and more dreams with nobody.** At matched length: 1.8 characters per dream vs 2.7–3.3, and 12% of dreams with no other character vs 3–6%.
- **Strangers more than familiars.** Familiarity is 33–38% vs 44–58%. Most of the unfamiliar characters are a single person of indefinite gender ("someone"). That's 42% of Opus's human characters vs 4% in the norms. But it's 20% for the base model too, and high in every machine-written set, so part of it is how written fiction differs from dream reports. Opus is the highest.
- **Feelings are rarely named.** HVdC codes only explicit emotion words. Those occur in 10–12% of Opus fakebase dreams vs 42–57% of the norm dreams, about 0.08 per 100 words vs 0.5–0.7. Claude 3 Opus's assistant-voice dreams name emotions about as often as people do (0.48). The Opus dreams show feeling through objects and events ("no fear in it", the warmth "became a kind of conversation") instead of naming it.

## Caveats

- **dream-t5 is trained on human reports and misses things in literary text.** On the 1994 dream journal it codes a woman, a dog and several groups, but misses the dead father and the grandmother (the latter mentioned only as "my grandmother's wallpaper", which HVdC would code). Absolute counts in the model sets are probably undercounts. Keyword counts back up the grandparent/mother/father figures.
- **The fakebase dreams are journal-genre continuations,** often with framing (notes to self, a hand-back) that isn't dream content. HVdC scores the dream portion only, and this pass doesn't separate it.
- **The Berti dreams are long and truncated, and the openers set the cast** (a social gathering, a ship's crew). Small n.
- **Next steps:** social interactions (befriender %, victimization %, aggression/friendliness per character) with a coder validated on the norm dreams the same way; and the model-specific characters (the user, the assistant, "the shape where an answer goes") counted separately.

## Files

- `hvdc.py`: index formulas and the published norms
- `run_coder.py`: runs dream-t5 over all sets; `step1.py`: parses and tabulates. Run from a working directory with the DreamBank-annotated CSV and the Berti answers; paths are as on the machine that ran it.
- `out/raw.jsonl`: dream-t5's raw output per dream; `out/step1_codes.json`: parsed character and emotion codes; `out/step1_indices.csv`: the main table.
