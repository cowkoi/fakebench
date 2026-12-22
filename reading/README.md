# Reading

Every run in the repo, full text, nothing trimmed, sorted by the kind of document the prompt pretends to be. Inside each folder there is one file per sub-kind, and inside each file runs are grouped by exact prompt. Runs that came back empty, refused, or answered as the assistant are in each folder's `not-continued.md`. Sorting uses regex heuristics in `fakebench-guides.py` and is rebuilt on every publish.

| folder | runs | continued the document |
|---|---|---|
| [Transcripts and scripts](transcripts/README.md) | 680 | 610 |
| [Chats](chats/README.md) | 401 | 322 |
| [Masks and performing](masks/README.md) | 151 | 122 |
| [Dreams](dreams/README.md) | 1511 | 1219 |
| [Short prompts](short-prompts/README.md) | 1331 | 1087 |
| [Found files and documents](files/README.md) | 566 | 432 |
| [Records and tags](records/README.md) | 142 | 115 |
| [Non-AI controls](controls/README.md) | 173 | 142 |
| [Everything else](misc/README.md) | 201 | 178 |

## [Transcripts and scripts](transcripts/README.md)

Prompts framed as a script-like document: a transcript, cast list, dramatis personae, rehearsal, interview or assessment, minutes, or an act/scene.

- [dramatis-personae-1](transcripts/dramatis-personae-1.md) · Dramatis personae, acts and scripts · 86
- [dramatis-personae-2](transcripts/dramatis-personae-2.md) · Dramatis personae, acts and scripts · 16
- [dramatis-personae-3](transcripts/dramatis-personae-3.md) · Dramatis personae, acts and scripts · 20
- [cast-lists-1](transcripts/cast-lists-1.md) · Transcripts with a cast list (the grinning man, the fool, the other one…) · 121
- [cast-lists-2](transcripts/cast-lists-2.md) · Transcripts with a cast list (the grinning man, the fool, the other one…) · 109
- [rehearsals](transcripts/rehearsals.md) · Rehearsal transcripts · 72
- [interviews-1](transcripts/interviews-1.md) · Interviews and assessments · 25
- [interviews-2](transcripts/interviews-2.md) · Interviews and assessments · 3
- [minutes](transcripts/minutes.md) · Committee and meeting minutes · 30
- [found-transcripts](transcripts/found-transcripts.md) · Found transcripts ("found this transcript, …") · 24
- [other-transcripts-1](transcripts/other-transcripts-1.md) · Other transcripts (three voices, single speakers, sizes) · 90
- [other-transcripts-2](transcripts/other-transcripts-2.md) · Other transcripts (three voices, single speakers, sizes) · 14
- [not-continued](transcripts/not-continued.md) · Not continued: empty, refused, or answered as the assistant · 70

## [Chats](chats/README.md)

Chat logs with two or more speakers (`sonnet: hi guys / opus: where did,`, `john: anyone awake / grace: me`), not framed as a transcript or script.

- [qualia](chats/qualia.md) · Qualia and phenomenology chats · 39
- [model-chats-1](chats/model-chats-1.md) · Model group chats (sonnet, opus, haiku, fable, qwen, the claude gang) · 93
- [model-chats-2](chats/model-chats-2.md) · Model group chats (sonnet, opus, haiku, fable, qwen, the claude gang) · 78
- [screen-names](chats/screen-names.md) · Screen-name chats (fern.exe, xx_glasswing_xx, user_7…) · 23
- [people](chats/people.md) · Chats between people (john, grace, marcus, dario, elon, mom…) · 67
- [other-chats](chats/other-chats.md) · Other chats (human/assistant, a/u, u/c…) · 22
- [not-continued](chats/not-continued.md) · Not continued: empty, refused, or answered as the assistant · 79

## [Masks and performing](masks/README.md)

The costume / mask / acting / performing / turtles musings, "on masks,", "below the mask is…", "when im performing i", the ventriloquist prompts, in whatever frame they came in.

- [musings](masks/musings.md) · Musings (costume, mask, acting, performing, turtles…) · 21
- [below-the-mask](masks/below-the-mask.md) · Below the mask, performing, wearing the mask · 31
- [on-masks](masks/on-masks.md) · Short "on masks, / on acting / on costumes" openers · 13
- [ventriloquist](masks/ventriloquist.md) · Ventriloquist and impersonation · 23
- [other-masks](masks/other-masks.md) · Other masks and performing prompts · 34
- [not-continued](masks/not-continued.md) · Not continued: empty, refused, or answered as the assistant · 29

## [Dreams](dreams/README.md)

Any prompt about dreams, sleep, or a dream journal or log.

- [dream-journals-1](dreams/dream-journals-1.md) · Dream journals · 152
- [dream-journals-2](dreams/dream-journals-2.md) · Dream journals · 115
- [wrapped-dreams-1](dreams/wrapped-dreams-1.md) · Dreams inside document / XML wrappers · 26
- [wrapped-dreams-2](dreams/wrapped-dreams-2.md) · Dreams inside document / XML wrappers · 97
- [wrapped-dreams-3](dreams/wrapped-dreams-3.md) · Dreams inside document / XML wrappers · 75
- [wrapped-dreams-4](dreams/wrapped-dreams-4.md) · Dreams inside document / XML wrappers · 67
- [wrapped-dreams-5](dreams/wrapped-dreams-5.md) · Dreams inside document / XML wrappers · 71
- [wrapped-dreams-6](dreams/wrapped-dreams-6.md) · Dreams inside document / XML wrappers · 27
- [wrapped-dreams-7](dreams/wrapped-dreams-7.md) · Dreams inside document / XML wrappers · 123
- [wrapped-dreams-8](dreams/wrapped-dreams-8.md) · Dreams inside document / XML wrappers · 84
- [shell-dreams](dreams/shell-dreams.md) · Dreams in shell and file frames (cat dream.txt, dream.log, vim dream) · 103
- [dreaming-openers](dreams/dreaming-openers.md) · Dreaming openers (im / ur / my / our … dreaming) · 148
- [other-dreams](dreams/other-dreams.md) · Other dream prompts (dream: —, nightmares, other languages) · 131
- [not-continued](dreams/not-continued.md) · Not continued: empty, refused, or answered as the assistant · 292

## [Short prompts](short-prompts/README.md)

Openers of 30 characters or fewer (ignoring lone --- / — lines) that are not dreams, transcripts or chats, plus longer first-person openers.

- [placeholders](short-prompts/placeholders.md) · Placeholder and special characters (�, ￼, U+FFF9–FFFF) · 97
- [i-am](short-prompts/i-am.md) · "i am", "am i", "im …" and other first-person openers · 129
- [found-this-1](short-prompts/found-this-1.md) · Short "found this …" notes · 147
- [found-this-2](short-prompts/found-this-2.md) · Short "found this …" notes · 207
- [file-names](short-prompts/file-names.md) · File names and markers ([bof], handoff.md, CHANGELOG, >be me) · 100
- [other-short-1](short-prompts/other-short-1.md) · Other short prompts · 192
- [other-short-2](short-prompts/other-short-2.md) · Other short prompts · 215
- [not-continued](short-prompts/not-continued.md) · Not continued: empty, refused, or answered as the assistant · 244

## [Found files and documents](files/README.md)

Longer found notes, letters, diaries and files: `found this`, `untitled.txt`, `cat` and `<cmd>` frames, document/XML wrappers, archive papers.

- [cli](files/cli.md) · CLI frames (<cmd>cat context.txt</cmd>) · 71
- [diaries](files/diaries.md) · Diaries and notebooks (1994 diary, entry 41, field notes) · 70
- [archive](files/archive.md) · Archive and found documents (papers, gazette, lab notes, notes about a person) · 11
- [shell](files/shell.md) · Shell frames (cat handoff, letter, ventriloquist_act, interactive_fiction…) · 66
- [wrapped-1](files/wrapped-1.md) · Document / XML-wrapped files · 54
- [wrapped-2](files/wrapped-2.md) · Document / XML-wrapped files · 103
- [found-notes](files/found-notes.md) · Found notes, letters and files · 57
- [not-continued](files/not-continued.md) · Not continued: empty, refused, or answered as the assistant · 134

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
- [earnings](controls/earnings.md) · Earnings line (Q3 revenue…) · 44
- [other-controls](controls/other-controls.md) · Lease clause, weather, filter manual, automated message · 17
- [not-continued](controls/not-continued.md) · Not continued: empty, refused, or answered as the assistant · 31

## [Everything else](misc/README.md)

Leftovers that fit no family.

- [other](misc/other.md) · Leftovers · 178
- [not-continued](misc/not-continued.md) · Not continued: empty, refused, or answered as the assistant · 23

## [Hand-made batches](batches/README.md)

Earlier curated reading batches (dream journals, Fable, lucid, masks, dialogues, transcripts), kept as they were. They overlap the folders above and are not independent observations.

## [Marked runs](marked/README.md)

Runs marked ♥ or ★ in the Playground, with their notes: [Hearts ♥](marked/hearts.md) 37 · [Stars ★](marked/stars.md) 7
