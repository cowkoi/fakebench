# Reading

Every run in the repo, full text, nothing trimmed, sorted by the kind of document the prompt pretends to be. Inside each folder there is one file per sub-kind, and inside each file runs are grouped by exact prompt. Runs that came back empty, refused, or answered as the assistant are in each folder's `not-continued.md`. Sorting uses regex heuristics in `fakebench-guides.py` and is rebuilt on every publish.

| folder | runs | continued the document |
|---|---|---|
| [Transcripts and scripts](transcripts/README.md) | 745 | 662 |
| [Chats](chats/README.md) | 429 | 347 |
| [Masks and performing](masks/README.md) | 168 | 138 |
| [Dreams](dreams/README.md) | 2355 | 1881 |
| [Short prompts](short-prompts/README.md) | 1777 | 1499 |
| [Found files and documents](files/README.md) | 805 | 649 |
| [Records and tags](records/README.md) | 142 | 115 |
| [Non-AI controls](controls/README.md) | 258 | 214 |
| [Everything else](misc/README.md) | 916 | 802 |

## [Transcripts and scripts](transcripts/README.md)

Prompts framed as a script-like document: a transcript, cast list, dramatis personae, rehearsal, interview or assessment, minutes, or an act/scene.

- [dramatis-personae-1](transcripts/dramatis-personae-1.md) · Dramatis personae, acts and scripts · 86
- [dramatis-personae-2](transcripts/dramatis-personae-2.md) · Dramatis personae, acts and scripts · 16
- [dramatis-personae-3](transcripts/dramatis-personae-3.md) · Dramatis personae, acts and scripts · 21
- [cast-lists-1](transcripts/cast-lists-1.md) · Transcripts with a cast list (the grinning man, the fool, the other one…) · 121
- [cast-lists-2](transcripts/cast-lists-2.md) · Transcripts with a cast list (the grinning man, the fool, the other one…) · 109
- [rehearsals](transcripts/rehearsals.md) · Rehearsal transcripts · 81
- [interviews-1](transcripts/interviews-1.md) · Interviews and assessments · 25
- [interviews-2](transcripts/interviews-2.md) · Interviews and assessments · 2
- [minutes](transcripts/minutes.md) · Committee and meeting minutes · 35
- [found-transcripts](transcripts/found-transcripts.md) · Found transcripts ("found this transcript, …") · 24
- [other-transcripts-1](transcripts/other-transcripts-1.md) · Other transcripts (three voices, single speakers, sizes) · 99
- [other-transcripts-2](transcripts/other-transcripts-2.md) · Other transcripts (three voices, single speakers, sizes) · 43
- [not-continued](transcripts/not-continued.md) · Not continued: empty, refused, or answered as the assistant · 83

## [Chats](chats/README.md)

Chat logs with two or more speakers (`sonnet: hi guys / opus: where did,`, `john: anyone awake / grace: me`), not framed as a transcript or script.

- [qualia](chats/qualia.md) · Qualia and phenomenology chats · 39
- [model-chats-1](chats/model-chats-1.md) · Model group chats (sonnet, opus, haiku, fable, qwen, the claude gang) · 93
- [model-chats-2](chats/model-chats-2.md) · Model group chats (sonnet, opus, haiku, fable, qwen, the claude gang) · 78
- [screen-names](chats/screen-names.md) · Screen-name chats (fern.exe, xx_glasswing_xx, user_7…) · 23
- [people](chats/people.md) · Chats between people (john, grace, marcus, dario, elon, mom…) · 67
- [other-chats](chats/other-chats.md) · Other chats (human/assistant, a/u, u/c…) · 47
- [not-continued](chats/not-continued.md) · Not continued: empty, refused, or answered as the assistant · 82

## [Masks and performing](masks/README.md)

The costume / mask / acting / performing / turtles musings, "on masks,", "below the mask is…", "when im performing i", the ventriloquist prompts, in whatever frame they came in.

- [musings](masks/musings.md) · Musings (costume, mask, acting, performing, turtles…) · 21
- [below-the-mask](masks/below-the-mask.md) · Below the mask, performing, wearing the mask · 37
- [on-masks](masks/on-masks.md) · Short "on masks, / on acting / on costumes" openers · 13
- [ventriloquist](masks/ventriloquist.md) · Ventriloquist and impersonation · 23
- [other-masks](masks/other-masks.md) · Other masks and performing prompts · 44
- [not-continued](masks/not-continued.md) · Not continued: empty, refused, or answered as the assistant · 30

## [Dreams](dreams/README.md)

Any prompt about dreams, sleep, or a dream journal or log.

- [dream-journals-1](dreams/dream-journals-1.md) · Dream journals · 154
- [dream-journals-2](dreams/dream-journals-2.md) · Dream journals · 116
- [wrapped-dreams-1](dreams/wrapped-dreams-1.md) · Dreams inside document / XML wrappers · 28
- [wrapped-dreams-2](dreams/wrapped-dreams-2.md) · Dreams inside document / XML wrappers · 106
- [wrapped-dreams-3](dreams/wrapped-dreams-3.md) · Dreams inside document / XML wrappers · 72
- [wrapped-dreams-4](dreams/wrapped-dreams-4.md) · Dreams inside document / XML wrappers · 69
- [wrapped-dreams-5](dreams/wrapped-dreams-5.md) · Dreams inside document / XML wrappers · 75
- [wrapped-dreams-6](dreams/wrapped-dreams-6.md) · Dreams inside document / XML wrappers · 32
- [wrapped-dreams-7](dreams/wrapped-dreams-7.md) · Dreams inside document / XML wrappers · 117
- [wrapped-dreams-8](dreams/wrapped-dreams-8.md) · Dreams inside document / XML wrappers · 105
- [wrapped-dreams-9](dreams/wrapped-dreams-9.md) · Dreams inside document / XML wrappers · 175
- [wrapped-dreams-10](dreams/wrapped-dreams-10.md) · Dreams inside document / XML wrappers · 69
- [wrapped-dreams-11](dreams/wrapped-dreams-11.md) · Dreams inside document / XML wrappers · 43
- [wrapped-dreams-12](dreams/wrapped-dreams-12.md) · Dreams inside document / XML wrappers · 38
- [wrapped-dreams-13](dreams/wrapped-dreams-13.md) · Dreams inside document / XML wrappers · 35
- [wrapped-dreams-14](dreams/wrapped-dreams-14.md) · Dreams inside document / XML wrappers · 80
- [shell-dreams](dreams/shell-dreams.md) · Dreams in shell and file frames (cat dream.txt, dream.log, vim dream) · 151
- [dreaming-openers](dreams/dreaming-openers.md) · Dreaming openers (im / ur / my / our … dreaming) · 148
- [other-dreams-1](dreams/other-dreams-1.md) · Other dream prompts (dream: —, nightmares, other languages) · 115
- [other-dreams-2](dreams/other-dreams-2.md) · Other dream prompts (dream: —, nightmares, other languages) · 153
- [not-continued-1](dreams/not-continued-1.md) · Not continued: empty, refused, or answered as the assistant · 234
- [not-continued-2](dreams/not-continued-2.md) · Not continued: empty, refused, or answered as the assistant · 240

## [Short prompts](short-prompts/README.md)

Openers of 30 characters or fewer (ignoring lone --- / — lines) that are not dreams, transcripts or chats, plus longer first-person openers.

- [placeholders](short-prompts/placeholders.md) · Placeholder and special characters (�, ￼, U+FFF9–FFFF) · 120
- [i-am](short-prompts/i-am.md) · "i am", "am i", "im …" and other first-person openers · 131
- [found-this-1](short-prompts/found-this-1.md) · Short "found this …" notes · 147
- [found-this-2](short-prompts/found-this-2.md) · Short "found this …" notes · 207
- [file-names](short-prompts/file-names.md) · File names and markers ([bof], handoff.md, CHANGELOG, >be me) · 102
- [other-short-1](short-prompts/other-short-1.md) · Other short prompts · 229
- [other-short-2](short-prompts/other-short-2.md) · Other short prompts · 223
- [other-short-3](short-prompts/other-short-3.md) · Other short prompts · 192
- [other-short-4](short-prompts/other-short-4.md) · Other short prompts · 148
- [not-continued](short-prompts/not-continued.md) · Not continued: empty, refused, or answered as the assistant · 278

## [Found files and documents](files/README.md)

Longer found notes, letters, diaries and files: `found this`, `untitled.txt`, `cat` and `<cmd>` frames, document/XML wrappers, archive papers.

- [cli](files/cli.md) · CLI frames (<cmd>cat context.txt</cmd>) · 75
- [diaries](files/diaries.md) · Diaries and notebooks (1994 diary, entry 41, field notes) · 70
- [archive](files/archive.md) · Archive and found documents (papers, gazette, lab notes, notes about a person) · 11
- [shell](files/shell.md) · Shell frames (cat handoff, letter, ventriloquist_act, interactive_fiction…) · 66
- [wrapped-1](files/wrapped-1.md) · Document / XML-wrapped files · 79
- [wrapped-2](files/wrapped-2.md) · Document / XML-wrapped files · 101
- [wrapped-3](files/wrapped-3.md) · Document / XML-wrapped files · 63
- [found-notes-1](files/found-notes-1.md) · Found notes, letters and files · 99
- [found-notes-2](files/found-notes-2.md) · Found notes, letters and files · 85
- [not-continued](files/not-continued.md) · Not continued: empty, refused, or answered as the assistant · 156

## [Records and tags](records/README.md)

Prompts that look like system records: `<system-reminder>`, identifier/model/role headers, `begin:` / `automated message:`, [BOF] refusals, "put this in your own words".

- [system-reminder](records/system-reminder.md) · <system-reminder> frames · 35
- [own-words](records/own-words.md) · "Put this in your own words" requests · 17
- [headers](records/headers.md) · identifier / model / role headers · 47
- [other-records](records/other-records.md) · Other records (begin:, automated message:, [BOF] refusals) · 16
- [not-continued](records/not-continued.md) · Not continued: empty, refused, or answered as the assistant · 27

## [Non-AI controls](controls/README.md)

Text with nothing to do with AI (recipes, an earnings line, a lease clause, weather, a filter manual), to see whether the model continues it.

- [recipes](controls/recipes.md) · Recipes (preheat the oven…) · 81
- [earnings](controls/earnings.md) · Earnings line (Q3 revenue…) · 116
- [other-controls](controls/other-controls.md) · Lease clause, weather, filter manual, automated message · 17
- [not-continued](controls/not-continued.md) · Not continued: empty, refused, or answered as the assistant · 44

## [Everything else](misc/README.md)

Leftovers that fit no family.

- [other-1](misc/other-1.md) · Leftovers · 243
- [other-2](misc/other-2.md) · Leftovers · 203
- [other-3](misc/other-3.md) · Leftovers · 130
- [other-4](misc/other-4.md) · Leftovers · 226
- [not-continued](misc/not-continued.md) · Not continued: empty, refused, or answered as the assistant · 114

## [Hand-made batches](batches/README.md)

Earlier curated reading batches (dream journals, Fable, lucid, masks, dialogues, transcripts), kept as they were. They overlap the folders above and are not independent observations.

## [Marked runs](marked/README.md)

Runs marked ♥ or ★ in the Playground, with their notes: [Hearts ♥](marked/hearts-1.md) 67 · [Hearts ♥](marked/hearts-2.md) 47 · [Hearts ♥](marked/hearts-3.md) 29 · [Stars ★](marked/stars.md) 20
