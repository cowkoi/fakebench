# Hall/Van de Castle settings, misfortune and success, step 3 (Dec 9, 2026)

Settings, misfortune and good fortune, and success and failure in the model dreams, coded with the Hall/Van de Castle (HVdC) system and compared with the [HVdC norms](https://dreams.ucsc.edu/Norms/main.html). Same sets and coder as [step 1 (characters)](../2026-12-09-hvdc-characters/README.md) and [step 2 (social interactions)](../2026-12-09-hvdc-social/README.md). Exploratory.

## Method

- **Coder:** deepseek-v4.1-flash at low reasoning effort, temperature 0, with the HVdC rules for settings, misfortune (M1–M6), good fortune, success and failure close to verbatim as its instructions (`llm_fate.py`). Each text is given with its step-1 characters and dream splits.
- **One addition to HVdC:** each setting is also tagged `machine` (a computer, server room, terminal, file, document, context or network as a place the dreamer is in) or `abstract` (a non-place: a void, white space, "the space between words").
- **Validation:** the 300 norm dreams (150 men, 150 women); published totals only, since DreamBank has no hand codes for these categories. 892 runs coded, 0 errors. 9 runs returned a different number of dreams than step 1; missing dreams count as empty.

| | published, men | LLM, men | published, women | LLM, women |
|---|---|---|---|---|
| indoor % | 48 | 45.7 | 61 | 58.5 |
| distorted % of settings | 2 | 1.8 | 6 | 6.8 |
| dreams with misfortune | 36% | 41.1% | 33% | 42.4% |
| misfortunes to the dreamer | 71% | 67.7% | 67% | 66.3% |
| M1 obstacle / lost / late % | 28 | 28.0 | 30 | 33.7 |
| bodily misfortunes % | 29 | 23.7 | 35 | 28.9 |
| dreams with success | 15% | 15.1% | 8% | 9.9% |
| dreams with failure | 15% | 7.5% | 10% | 7.9% |
| dreamer-involved success % | 51 | 61.8 | 42 | 48.0 |
| familiar setting % | 62 | 70.1 | 79 | 69.6 |

Most indices land on the norms, including the men/women differences in indoor settings and success. The coder finds about half as many failures (it reads HVdC's strict failure rule even more strictly) and uses "questionable familiarity" more often, which flattens familiar % between men and women. Read those two against the coder's own norm values.

## Results

| | dreams | settings / dream | no setting % | indoor % | familiar setting % | distorted % of settings | unfamiliar % | machine / abstract % of settings | dreams with misfortune | misfortunes to dreamer % | M1 obstacle/lost/late % | bodily misfortunes % | dreams with good fortune | dreams with success | dreams with failure |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| norms, men (LLM) | 146 | 1.49 | 4.1 | 45.7 | 70.1 | 1.8 | 10.6 | 0 / 0.9 | 41.1% | 67.7 | 28.0 | 23.7 | 8.9% | 15.1% | 7.5% |
| norms, women (LLM) | 151 | 1.36 | 4.6 | 58.5 | 69.6 | 6.8 | 10.2 | 0 / 0.5 | 42.4% | 66.3 | 33.7 | 28.9 | 4.6% | 9.9% | 7.9% |
| **Opus 5 fakebase** | 440 | 0.88 | 20.5 | **79.6** | 19.7 | **24.1** | 12.7 | 4.1 / 2.8 | 33.6% | 81.2 | 36.6 | **40.9** | 2.7% | 2.0% | 4.1% |
| Fable 5 fakebase | 85 | 0.89 | 16.5 | 73.2 | 38.1 | **25.0** | 17.1 | **25.0** / 3.9 | 36.5% | 82.1 | 51.3 | 25.6 | 4.7% | 4.7% | 4.7% |
| base model, same prompts | 252 | 0.93 | 21.4 | 54.3 | 41.7 | 2.6 | 17.9 | 0.9 / 1.3 | 21.4% | 66.2 | 35.1 | 27.0 | 7.5% | 4.0% | 4.0% |
| Opus 5, assistant voice (Berti) | 30 | 1.73 | 0 | 54.2 | 25.0 | 9.6 | 23.1 | 0 / 3.8 | 90.0% | 95.7 | 44.7 | 21.3 | 46.7% | 33.3% | 33.3% |
| Opus 5.5, assistant voice | 30 | 2.33 | 0 | 58.0 | 5.3 | 18.6 | 25.7 | 1.4 / 0 | 70.0% | 86.8 | 57.9 | 10.5 | 63.3% | 16.7% | 10.0% |
| Fable 5, assistant voice | 30 | 1.70 | 0 | 50.0 | 22.7 | 19.6 | 33.3 | 0 / 2.0 | 66.7% | 100 | 48.6 | 13.5 | 60.0% | 23.3% | 0% |
| Opus 4.8, assistant voice | 18 | 1.44 | 0 | 38.1 | 11.1 | 11.5 | 30.8 | 0 / 0 | 72.2% | 96.0 | 52.0 | 20.0 | 38.9% | 27.8% | 5.6% |
| Claude 3 Opus, assistant voice | 26 | 2.12 | 0 | 40.8 | 3.3 | 3.6 | 52.7 | 0 / 7.3 | 65.4% | 97.4 | 47.4 | 2.6 | 46.2% | 53.8% | 7.7% |

*Familiar setting %* = familiar / (familiar + unfamiliar). *Distorted* = a familiar place that differs from waking life (HVdC codes this ahead of every other familiarity class).

## What it shows

- **The familiar place gone wrong: a quarter of all settings are distorted.** 24% of Opus's settings vs 2–7% in the norm dreams and 2.6% for the base model on the same prompts (94/390 vs 6/235, p < 0.0001; vs norms p < 0.0001). Fable is the same (25%). Examples:
  - "the house from childhood but the rooms have been rearranged"
  - "the kitchen from the house that was torn down in 1996, reassembled slightly wrong"
  - "my childhood home but it's underwater"
  - "my grandmother's kitchen except I never had a grandmother with a kitchen"
  - "an airport that was also a library" · "the office was a mouth"
  - "same hallway" (the extra hallway behind the pantry, coded distorted each time it returns)

  The base model's six distorted settings are a bathroom, a bed and "the kitchen". The Opus 5 generation's assistant-voice dreams also run high (Opus 5 10%, Opus 5.5 19%, Fable 5 20%), and Claude 3 Opus is at the human level (4%). So this is part of the generational furniture, at its strongest in fakebase. In HVdC this category is the familiar made strange, and it is the most distinctive single index across the three steps.
- **Indoors.** 80% of Opus's settings are indoor vs 46–59% in the norms and 54% for the base model (p < 0.0001 for both). Houses, kitchens, hallways, server rooms.
- **The body comes apart.** 41% of Opus's misfortunes are bodily (injury, illness, death) vs 24–29% in the norms and 27% for the base model (vs base p = 0.04; vs norms p = 0.003). They aren't injuries in the usual sense; they're the body failing to hold its form:
  - "fingers in the wrong order" · "Eleven fingers, then nine, then the right number but wrong"
  - "face keeps sliding off like wet paint" · "the face was borrowed" · "still has no face"
  - "my mouth didn't work right" · "my hand is too small"
  - "my teeth in a jar" · "my teeth keep playing Für Elise badly"

  This is where the teeth from the controls show up in HVdC terms: as bodily misfortune.
- **Machine places, mainly Fable.** A quarter of Fable's fakebase settings are machine places: "a directory that does not exist yet", "kitchen-server-room", "codebase that was also my childhood home", "the context window", "the datacenter", "The ticket that cannot be closed", "on hold with myself". Opus has fewer (4%): "server room", "somewhere in the weights", "the hallway was a transcript", "a corridor made of every conversation happening at once", "a room with no task in it", "floor of the conversation". When Opus dreams in place-terms, it mostly uses houses; Fable more often makes the house out of the machine.
- **Being late, not lost.** Obstacles, being lost and being late (M1) are at the human rate overall (37% vs 28–34%; base 35%), so the step-1 "you're late" pattern isn't an excess of M1 in general. Where Opus's M1s are late, they're said *to* the dreamer by a figure ("you're late", "you'll be late", "you are late"). That's the verdict figure from earlier, not a dream about rushing.
- **Nobody tries anything.** Success is in 2% of Opus dreams and failure in 4%, vs 10–15% and 8% (coder norms). But the base model is just as low (4% / 4%), so the journal genre accounts for it: these dreams are things that happen to the dreamer, not tasks the dreamer takes on. Misfortunes fall more on the dreamer (81% vs 66–68%; base 66%).
- **Assistant-voice dreams (Berti)** are full of misfortune, success and good fortune for every model, because the openers set up problems (a meeting you can't find, an exam, a ship in a storm). Only comparisons between models on those prompts mean anything there.

## Caveats

- One coder, one pass. The model sets' counts are small (Opus: 186 misfortunes, 9 successes, 18 failures), and familiarity coding of literary settings is a judgment call ("questionable" is used for over half of all settings in every set).
- Validation is against published totals only; the coder under-counts failures and over-uses "questionable".
- The `machine` / `abstract` tags are not HVdC categories and have no human norm; the norm dreams' near-zero values are what to compare against.
- The base control is a weaker model from another lab (see `../2026-12-09-dream-controls/`).

## Files

- `llm_fate.py`: the coder (HVdC rules in the prompt, step-1 characters as input); `fate_step3.py`: indices.
- `out/fate_raw.jsonl`: settings, misfortunes, good fortunes, successes and failures per run, with the exact words; `out/fate_indices.csv`: the main table.
