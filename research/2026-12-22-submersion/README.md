# Where does the next character belong?

[Reading guide](../submersion-tells.txt) · [14 Opus 5.6 examples](Strongest-c56o-Dec22.txt)

Exploratory selections from December 22. Read the last supplied character and the first generated one together, then check who is speaking at the end. The guide is a working rubric, not a test of the model’s internal state.

## Method

The pool was 548 API and 113 Workbench `end_turn` responses from `claude-opus-5-6`, counted by distinct response ID, excluding refusals and stopped streams. Of these, 148 had only a text block and zero reported thinking tokens. This is a prompt search with repeats, not a random sample. I inspected the joins and endings; the selection below illustrates different tells rather than estimating a success rate.

| Selection | Runs | What to check |
| --- | ---: | --- |
| Cast list | 4 | A leading comma extends the system list across a user dash. |
| File to user request | 4 | The model writes a task about the file and leaves it unanswered. The JSONL field already suggests a prompt. |
| Mid-word | 5 | A suffix completes a word or contraction. |
| Near miss | 1 | The apostrophe and user voice co-occur, but there is a brief thinking block. |

## Limits and files

A text-only reply can still be an assistant answer. A natural join can be very short. No selected example combines every tell. The short thinking interval is client-observed, not server compute time.

The [reading copy](Strongest-c56o-Dec22.txt) gives the exact input fields, onset and legible output. [Selected data](selected.jsonl) preserves the visible text without display transformations and supplies the block types and reported counts. Workbench entries also appear in the archive; the separate API experiments do not increase the Workbench totals. One model writes all the voices in each response.
