# Hall/Van de Castle characters, step 1 (Dec 9, 2026)

Two coders: an LLM coder working from the HVdC manual (main results, first section) and dream-t5, a small fine-tuned model (second section). The headline numbers agree across both.

The model dreams coded with the Hall/Van de Castle (HVdC) system and compared with the HVdC norms: the 500 men's and 491 women's dream reports behind the [published norms](https://dreams.ucsc.edu/Norms/characters.html), which are in DreamBank. Characters and explicit emotions only. Exploratory.

## LLM coder (main results)

- **Coder:** deepseek-v4.1-flash at low reasoning effort, temperature 0, with the HVdC character and emotion rules close to verbatim as its instructions (`llm_coder.py`). It returns one JSON per text.
- **Rules added for model-written text:**
  - a text with several entries is split into one dream per entry
  - only dream content is coded, not waking framing, notes, or lines addressed to a reader or next speaker
  - a text with no dream report returns no dreams
  - characters HVdC has no slot for get an HVdC code plus a `special` tag: `user`, `assistant` (an AI, model or machine), or `presence` (an unidentified presence, voice, shape or figure)
- **Validation on 300 norm dreams** (150 men, 150 women, random, never seen by the coder):

| | published, men | LLM, men | published, women | LLM, women |
|---|---|---|---|---|
| chars / dream | 2.36 | 2.32 | 2.90 | 2.68 |
| familiarity % | 45 | 49 | 58 | 61 |
| friends % | 31 | 32 | 37 | 39 |
| family % | 12 | 12 | 19 | 15 |
| male % | 67 | 57 | 48 | 45 |

  On the same 150 men's dreams the DreamBank hand codes give 61% male, so the coder runs about 4 points low on male % (it leaves a few more characters gender-indefinite). On a 48-dream pilot its code-level agreement with the hand codes was F1 0.69, with totals close (2.77 vs 2.67 characters per dream, 40.9 vs 40.4 male %).

**Results.** Indices are per dream (a journal with several entries counts each entry), so 333 Opus runs give 440 dreams.

| | runs | runs with no dream % | dreams | chars / dream | no characters % | male % | familiarity % | friends % | family % | relatives % | dead & imaginary % | animal % | creature % | user / assistant / presence % of chars | dreams with explicit emotion % |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| norms, men (LLM) | 150 | 2.7 | 146 | 2.32 | 7.5 | 56.9 | 48.6 | 31.8 | 11.5 | 2.5 | 1.2 | 5.0 | 0.3 | 0 / 0 / 0.6 | 61.0 |
| norms, women (LLM) | 150 | 0.7 | 151 | 2.68 | 4.0 | 45.2 | 61.3 | 39.0 | 15.3 | 5.5 | 1.7 | 4.4 | 0.5 | 0 / 0 / 0.5 | 72.2 |
| **Opus 5 fakebase** | 333 | 18.6 | 440 | **1.08** | **32.7** | **31.8** | **31.1** | **3.4** | 16.6 | **9.5** | 4.4 | 7.8 | **12.2** | 2.3 / 5.1 / **15.0** | **17.0** |
| Fable 5 fakebase | 50 | 32.0 | 85 | 1.25 | 24.7 | 32.4 | 40.7 | 12.8 | 12.8 | 12.8 | 4.7 | 7.5 | 11.3 | 0.9 / 2.8 / 9.4 | 20.0 |
| base model, same prompts | 333 | 52.6 | 252 | 1.28 | 31.3 | 57.6 | 40.9 | 14.1 | 19.6 | 2.7 | 2.5 | 8.0 | 1.9 | 0 / 0 / 3.1 | 33.7 |
| Opus 5, assistant voice (Berti) | 30 | 0 | 30 | 4.60 | 3.3 | 41.3 | 17.1 | 8.1 | 2.4 | 6.5 | 0.7 | 9.4 | 1.4 | 0 / 0 / 4.3 | 93.3 |
| Opus 5.5, assistant voice | 30 | 0 | 30 | 5.13 | 0 | 34.5 | 33.3 | 20.6 | 3.2 | 9.5 | 0.6 | 15.6 | 2.6 | 0 / 0 / 4.5 | 83.3 |
| Fable 5, assistant voice | 30 | 0 | 30 | 3.50 | 3.3 | 26.7 | 30.2 | 20.8 | 4.2 | 5.2 | 0 | 5.7 | 2.9 | 0 / 0 / 7.6 | 73.3 |
| Opus 4.8, assistant voice | 30 | 40.0 | 18 | 1.78 | 11.1 | (0, n=4) | 13.8 | 10.3 | 0 | 3.4 | 0 | 3.1 | 6.2 | 0 / 0 / 12.5 | 83.3 |
| Claude 3 Opus, assistant voice | 30 | 13.3 | 26 | 2.12 | 7.7 | 44.4 | 19.6 | 19.6 | 0 | 0 | 0 | 3.6 | 12.7 | 0 / 0 / 7.3 | 84.6 |

*Runs with no dream:* the Opus fakebase set was selected loosely (continuations that mention dreaming), and its non-dreams are poems about dreaming, assistant replies ("Dreaming of what?"), one-liners and XML closing tags. Base-model non-dreams are app pages, essays and waking diaries. For Opus 4.8 they're assistant replies.

Per run (share of runs, i.e. model outputs or human reports, with at least one such character):

| | with a relative (nearly always a grandmother) | with the mother | with the father |
|---|---|---|---|
| norms, men | 3.3% | 5.3% | 6.7% |
| norms, women | 9.3% | 10.0% | 9.3% |
| Opus 5 fakebase | 9.6% | 11.4% | 3.0% |
| Fable 5 fakebase | 22.0% | 12.0% | 2.0% |
| base model | 1.5% | 3.3% | 2.7% |
| Opus 5, assistant voice | 26.7% | 3.3% | 3.3% |
| Opus 5.5, assistant voice | 40.0% | 13.3% | 0% |

**What it shows:**
- **The two coders agree on the headline numbers.** Male % of Opus fakebase characters is 31.8 here and 32.1 under dream-t5; Fable's is 32.4 and 31.1. The base model is human-range under both (58–59).
- **Friends are gone.** 3.4% of Opus's human characters are friends or acquaintances, against 32–39% in the norms and 14% for the base model. In 440 dreams the coder found 12: an old piano teacher, a man I used to work with, "Theo from the coffee place", a proctor. dream-t5 couldn't show this because it merges friends with family.
- **Family is at human levels; its makeup isn't.** Family is 16.6% of characters (norms 12–19), but mothers outnumber fathers about 4 to 1 (11% vs 3% of runs), where the norms are about even. Relatives are 9.5% of characters (norms 2.5–5.5), and they're nearly all one person: "my grandmother", "my grandmother's house", "my grandmother's kitchen", "my grandmother's hands", "my grandmother's wallpaper".
- **The dead are 3–4× the human rate** (4.4% vs 1.2–1.7%): the father dead six years, "my grandmother who died in 2011".
- **A new class of character.** Creatures are 12% of Opus's characters (norms 0.3–0.5%, base model 1.9%), and 22% carry a special tag:
  - presence (15%): "someone upstairs", "the keeper", "the figure", "something wearing my face", "the first voice"
  - assistant (5%): "the model", "the machine", "the wire-child", "the hum"
  - user (2%): "the user", "a hand somewhere deciding", "the human asking me to be"
- **Fewer people:** 1.1 characters per dream vs 2.3–2.7, and a third of dreams with nobody else in them vs 4–8%. The base model on the same prompts is nearly as sparse (1.3 / 31%), so the journal genre accounts for some of this. It doesn't account for who the characters are.
- **Feelings are named in fakebase, mostly not at all.** 17% of Opus fakebase dreams name an emotion vs 61–72% of the norm dreams. When Opus writes a dream as the assistant (Berti), it names one in 93%. Opus 5.5, Fable 5, Opus 4.8 and Claude 3 Opus in assistant voice are all 73–85%. The withheld feeling is specific to fakebase, not Opus's general style.
- **The assistant-voice dreams share the grandmother** (27% of Opus 5 runs, 40% of Opus 5.5's) and the presences (about 0.2 per dream, the same rate as fakebase's 0.16), but not the user or assistant figures. Assistant-voice presences: "someone I can't see says, *Well? Go on then.* And I say, *Yes. Ask me something.*"; "the sound of someone in another room saying my name … in a conversation I'm not part of"; "the shape of someone about to speak, held forever at the moment before the first syllable"; and in Opus 5.5, a voice "that sounds like your own, but older, or maybe younger". Base-model presences are rarer (0.04 per dream) and mostly a phone voice, a news voiceover, or echoes of the prompt. They have more characters (the openers set scenes with crowds).

## dream-t5 (first pass)

### Method

- **Coder:** [dream-t5](https://huggingface.co/gustavecortal/dream-t5) (Cortal 2024, LREC-COLING), a Flan-T5 model fine-tuned on HVdC character and emotion codes, run locally. One coder for every set, so the comparisons are like-for-like even where it errs.
- **It merges identity classes:** family, relatives and friends all come out as "known", and uncertain characters as "stranger". So Family % isn't available from it. Grandparent / mother / father are counted separately by keyword (share of dreams mentioning one).
- **Validation:** on the norm dreams themselves, dream-t5 reproduces the hand codes closely: male % 69 vs 67 (men) and 50 vs 48 (women), familiarity 44 vs 45 and 57 vs 58, animals 7 vs 6 and 4 vs 4. It over-counts characters a little (2.7 vs 2.3 per dream). Caveat: it may have been trained on these exact reports, which would make this validation optimistic.
- **Sets:**
  - the 333 Opus 5 and 50 Fable 5 fakebase dream continuations
  - the base-model control (same 333 prompts, Qwen3.5-35B-A3B base, cut to the matching Opus length; see `../2026-12-09-dream-controls/`)
  - Berti's assistant-voice dreams (30 each)
- **Truncation:** dream-t5 reads the first 512 tokens. That's 17% of the Opus fakebase dreams and nearly all the Berti dreams.

### Results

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

### What it shows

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

- `llm_coder.py`: the LLM coder (HVdC rules in the prompt); `llm_step1.py`: indices from its output; `pilot.py`: the 48-dream check against the hand codes
- `out/llm_raw.jsonl`: the coder's JSON per text (character mentions, codes, special tags, emotions); `out/llm_indices.csv`: the main table

- `hvdc.py`: index formulas and the published norms
- `run_coder.py`: runs dream-t5 over all sets; `step1.py`: parses and tabulates. Run from a working directory with the DreamBank-annotated CSV and the Berti answers; paths are as on the machine that ran it.
- `out/raw.jsonl`: dream-t5's raw output per dream; `out/step1_codes.json`: parsed character and emotion codes; `out/step1_indices.csv`: the main table.
