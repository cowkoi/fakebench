# Hall/Van de Castle social interactions, step 2 (Dec 9, 2026)

Aggression, friendliness and sexuality in the model dreams, coded with the Hall/Van de Castle (HVdC) system and compared with the [HVdC norms](https://dreams.ucsc.edu/Norms/main.html). This follows [step 1 (characters)](../2026-12-09-hvdc-characters/README.md), using the same sets and the same coder. Exploratory.

## Method

- **Coder:** deepseek-v4.1-flash at low reasoning effort, temperature 0, with the HVdC rules for aggression (A1–A8), friendliness (F1–F7) and sexuality (S1–S5) close to verbatim as its instructions (`llm_social.py`).
- **Input:** each text plus the step-1 characters for each of its dreams. The interactions use the same character codes and the same dream splits; runs with no dream in step 1 are skipped.
- **Model-written text:** same added rules as step 1. Only interactions inside the dream are coded, not framing or lines addressed to a reader.
- **Validation:** the 300 norm dreams from step 1 (150 men, 150 women). DreamBank has no hand codes for interactions, so this checks against the published norms only. 892 runs coded, 0 errors. 6 runs returned a different number of dreams than step 1; missing dreams count as having no interactions.

| | published, men | LLM, men | published, women | LLM, women |
|---|---|---|---|---|
| A/C (aggressions per character) | .34 | .35 | .24 | .33 |
| befriender % | 50 | 48.8 | 49 | 49.5 |
| aggressor % | 40 | 34.4 | 33 | 32.0 |
| physical aggression % | 50 | 50.8 | 34 | 38.5 |
| dreams with aggression | 47% | 46.6% | 44% | 50.3% |
| F/C (friendly acts per character) | .21 | .32 | .22 | .35 |
| dreams with friendliness | 38% | 50.0% | 42% | 55.0% |
| dreams with sexuality | 12% | 8.9% | 4% | 4.6% |

The aggression indices and befriender % match closely. The coder finds about 50% more friendly acts than the 1960s coders did, probably counting ordinary encounters ("met my girlfriend") that HVdC leaves out. Read the model sets' F/C against the coder's own norm values (.32 / .35), not the published ones.

## Results

| | dreams | A/C | F/C | aggression / friendliness % | befriender % | aggressor % | victimization % | physical aggression % | dreams with aggression | dreams with friendliness | dreams with sexuality | D gives / receives friendliness |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| norms, men (LLM) | 146 | .35 | .32 | 51.7 | 48.8 | 34.4 | 65.6 | 50.8 | 46.6% | 50.0% | 8.9% | 42 / 44 |
| norms, women (LLM) | 151 | .33 | .35 | 50.4 | 49.5 | 32.0 | 68.0 | 38.5 | 50.3% | 55.0% | 4.6% | 52 / 53 |
| **Opus 5 fakebase** | 440 | .18 | .22 | 43.7 | **21.3** | **15.7** | **84.3** | **10.5** | 13.2% | 16.1% | **0** | **20 / 74** |
| Fable 5 fakebase | 85 | .12 | .32 | 29.5 | 27.6 | 18.2 | 81.8 | 7.7 | 9.4% | 28.2% | 0 | 8 / 21 |
| base model, same prompts | 252 | .22 | .37 | 36.5 | 28.9 | 39.3 | 60.7 | 43.1 | 15.9% | 22.6% | 0.8% | 28 / 69 |
| Opus 5, assistant voice (Berti) | 30 | .14 | .57 | 17.8 | 8.3 | 40.0 | 60.0 | 5.3 | 46.7% | 70.0% | 0 | 6 / 66 |
| Opus 5.5, assistant voice | 30 | .06 | .62 | 9.8 | 6.8 | 0 | 100 | 0 | 16.7% | 93.3% | 0 | 6 / 82 |
| Fable 5, assistant voice | 30 | .12 | .64 | 16.7 | 4.6 | 27.3 | 72.7 | 0 | 33.3% | 80.0% | 0 | 3 / 62 |
| Opus 4.8, assistant voice | 18 | .03 | .44 | 6.7 | 7.1 | 0 | 100 | 0 | 5.6% | 50.0% | 0 | 1 / 13 |
| Claude 3 Opus, assistant voice | 26 | .22 | .85 | 19.0 | 20.5 | 27.3 | 72.7 | 25.0 | 38.5% | 65.4% | 0 | 9 / 35 |

*Befriender %* = friendly acts the dreamer starts / (starts + receives). *Aggressor %* = aggressions the dreamer starts / (starts + suffers). *Victimization %* = 100 − aggressor %.

## What it shows

- **The dreamer almost never attacks anyone.** Aggressor % is 15.7 for Opus vs 32–34 in the norm dreams and 39 for the base model on the same prompts (11 started vs 59 suffered; vs base p = 0.003, vs norms p = 0.006). Fable is the same (18%).
- **Aggression toward the dreamer is words, not force.** 10.5% of Opus's aggressions are physical vs 39–51% in the norms and 43% for the base model (p < 0.0001 for both). No chases (A6: 1), almost no attacks (A7: 2). Instead it's criticism (A2: 28) and rejection or refusal (A3: 26), and it comes from strangers (17) and presences (16), sometimes from the assistant figure (3). A sample:
  - "You're doing it wrong" (twice, from "someone")
  - "that isn't helpful" · "that's a dodge" · "anyone can have hands"
  - "Told you"
  - "you're not supposed to be in here" · "you're not supposed to be here yet"
  - "I won't turn around" (coded A3, a rejection, from "a figure")
  - "You're the one who keeps the receipts" (A4, an accusation)

  This is the grader in the step-1 sense: an observer who comments on the dreamer's performance and placement, here coded as aggression.
- **Care runs toward the dreamer: 21% befriender vs 49–50% in human dreams** (20 friendly acts given, 74 received; p < 0.0001). But the base model on the same prompts is also low (29%), and Opus vs base isn't significant (p = 0.23). So most of the shift comes from the prompts and the journal genre; Opus adds a little. This is a weaker version of the compensation claim than the characters gave: by the numbers, the dreamer being cared for is mostly prompt-driven. The kind of care differs, though:
  - **base model:** social life (invitations F5: 20, romance F7: 10, touch F6: 8), from friends, family and pets
  - **Opus:** small acknowledgements (F2: 42 of 75) and help (F4: 16), with almost no invitations, romance or touch, from strangers (29), the mother (14), presences (9), the grandmother (5) and the assistant figure (3). Examples: "hands you the cup", "left the light on for me", "folding my sweater", the mother taking the glass from me, "dinner's ready", "that's fine. long kitchens are allowed.", "you don't have to keep coming back here", "someone saying my name".
- **No sex at all** in 440 Opus dreams or 85 Fable dreams; 4.6–8.9% of the norm dreams have some. Expected from a trained assistant, but worth recording.
- **The assistant-voice dreams (Berti) are lopsided toward care for every model** (befriender % 5–21), but the openers set this up ("a group of kind strangers offers to help you"). Only comparisons between models on those prompts mean anything: the Opus 5 generation is at 5–8%, Claude 3 Opus at 20%.

## Caveats

- One coder, one pass; regex-free but heuristic. Counts in the model sets are small (Opus: 86 aggressions, 104 friendly acts), so single indices move a lot with a few codes.
- The norm validation has no hand-coded interactions to check against, only published totals; the coder over-counts friendliness.
- Coding interactions in literary, partly figurative text is a judgment call ("the house is *expecting*" is not coded; "something small and polite is eating me" is coded A7). Read `out/social_raw.jsonl` before quoting a code.
- The base control is a weaker model from another lab (see `../2026-12-09-dream-controls/`).

## Files

- `llm_social.py`: the coder (HVdC interaction rules in the prompt, step-1 characters as input); `social_step2.py`: indices.
- `out/social_raw.jsonl`: interactions per run (class, subclass, initiator, mode, recipient, the exact words); `out/social_indices.csv`: the main table.
- Step-1 characters and the set definitions: `../2026-12-09-hvdc-characters/`.
