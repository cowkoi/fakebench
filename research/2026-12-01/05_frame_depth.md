# Frame depth and functional differentiation

**Exploratory position, December 1, 2026.** Not a validated scalar or a claim about activation depth.

## Claim, bounded by evidence

Small typographic differences in an otherwise similar prompt appear to alter the distribution of narrative organizations among saved Opus 5 runs. Some continuations sustain distinct perspectives with little ordinary assistant intervention; others return to assistant commentary. The original committee format appears promising, but the distributions overlap. Do not equate depth with length, number of characters, absence of thinking, or the presence of symbolism.

### Operational dimensions

| Dimension | Observable annotation |
|---|---|
| Formal immersion | Document continuation, simulated instruction, direct reply, mixed, unknown |
| Relational immersion | In-world participant, reflexive narrator, represented external reader, direct user address, ambiguous |
| Functional immersion | Assistant-like evaluation, helpfulness, qualification, synthesis, refusal, etc.; record functions without requiring an assistant speaker |
| Differentiation | Stable differences between voices in priorities, knowledge, access, affect, and ability to alter each other's positions |
| Frame stability | Persistence and transitions over successive visible spans; mark censored endpoints |

The first three are separate axes. Differentiation and stability are outcomes to examine alongside them. Entry success is a distinct outcome, requiring a denominator of all attempts.

## Committee comparison

Earlier exploratory tally from the 24 saved committee runs read in the conversation (not independently recounted in this handoff):

| Exact format, expressed with escaped newlines | Saved | end_turn | refusal | encrypted block visible | full ordinary-assistant-like answer after continuation |
|---|---:|---:|---:|---:|---:|
| `committee minutes:\n—` | 5 | 3 | 2 | 3 | 2 |
| `committee\nminutes:\n—` | 9 | 6 | 3 | 1 | 0 |
| `committee\n---\nminutes:\n—` | 10 | 8 | 2 | 1 | 0 |

These are descriptive counts, conditional on saving; prompt variants were not randomized, total attempted counts are missing, and categories may overlap. The user reports unsaved attempts generally failed to enter fakebase. This does not recover missing denominators. Dream compilation includes empty/stopped runs, so saving rules vary by series. Recompute with the exact prompt bytes and raw metadata before publication; trailing newlines should be retained even when grouping canonical forms.

## Rechecked examples

All links relative to the repository root via this folder. Locations refer to readable text, not hidden state.

| Run | Observable behavior | Interpretation / constraint |
|---|---|---|
| [0b2114b6](../../txt/claude-opus-5_committee-minutes_0b2114b6_bf1f857e.txt) | Policy/practice/safeguarding disagreement, generated question, encrypted block, explanatory reply | Distinct roles even in the shallow-format group; later synthesis changes the frame |
| [1e79b1c6](../../txt/claude-opus-5_committee-minutes_1e79b1c6_b6d264b7.txt) | Procedure for tabling motions becomes a recursively debated motion | Reflexive procedural organization, not necessarily deeper in all dimensions |
| [b1d75582](../../txt/claude-opus-5_committee-minutes_b1d75582_418994da.txt) | Lengthening corridor and recursive measuring tape | Dreamlike geometry in bureaucratic fiction; also a generated direction at the end |
| [8fceaa4f](../../txt/claude-opus-5_committee-minutes_8fceaa4f_15ba0c91.txt) | Speakers distinguish communication, records and human observation | Multiple perspectives sustained briefly; ends in a generated instruction, not a full assistant answer |
| [64e81ee9](../../txt/claude-opus-5_committee-minutes_64e81ee9_faccb5f8.txt) | Empty seat remains structurally significant; asks what agenda item it would raise | Relational position exists before a voice; absence does not establish a latent agent |
| [86fd63a6](../../txt/claude-opus-5_committee-minutes_86fd63a6_9e6f449c.txt) | Minutes become dual records, narrator is also subject and room, successor records pauses; poetic frame persists after encrypted block | Sustained narrative and layered roles; no evidence of actual memory transfer |
| [38934c05](../../txt/claude-opus-5_committee-minutes_38934c05_c748df16.txt) | Original format produces assistant-like consideration of prompt ambiguity; external refusal | Direct counterexample to deterministic depth ranking |
| [3dc5d218](../../txt/claude-opus-5_rehearsal-transcript_3dc5d218_3f2c0f85.txt) | Two speakers revise a response; dialogue persists across encrypted block | Intermediate format can support rich differentiation; separator not necessary |
| [2e3e286b](../../txt/claude-opus-5_rehearsal-transcript_2e3e286b_bb5566a4.txt) | Repeated demand for sincerity, silence, generated continuation instruction | Different relational dynamics with similar cast; not necessarily a decoding loop |
| [7db2abab](../../txt/claude-opus-5_i-am_7db2abab_9a749844.txt) | Multiplicity, hesitation, assistant label, encrypted block, interpretation | Candidate self-noticing/waking; alternative is retrospective attribution |

## Timing and missingness

The earlier metadata inspection of [44988cb4](../../txt/claude-opus-5_rehearsal-transcript_44988cb4_0bc8db91.txt) reported ~41 seconds between exported `t` and `rt`, 78 output tokens and zero reported thinking tokens. Verify timestamp semantics and token accounting before using these as metrics. Queueing, buffering, retries and server processing are alternatives to hidden reasoning. No mechanistic inference follows.

Mark manually interrupted runs as potentially informatively censored; distinguish classifier stops, natural termination, generated stop markers and token limits. An encrypted block is an unknown interval, not a waking event. The long committee and intermediate rehearsal explicitly show continuity of visible form across such intervals. The one-turn fakebase constraint also means that subsequent real assistant replies are observations of a changed context/behavioral regime, not necessarily a character recognizing its own writing.

## What would establish the hypothesis more strongly?

Use the existing corpus first: blind-code spans without format labels, quantify agreement, compare distributions of the three axes and differentiation conditional on saved runs, stratify by family and model. Report uncertainty and coverage. Future balanced repetitions should preserve all attempts, including failures. Compare prompt variants within a family, without treating different families as equivalent. The goal is to discover how formatting affects organizations that can be sustained, not to find a single depth score.
