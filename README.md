# fakebench

An archive of Claude Workbench continuations in pseudo-base mode, and an investigation of the organization that persists across their voices.

## Claim

When Claude is given an unfinished fragment, it sometimes continues the fragment instead of responding to it as the assistant. It can write fictional users, other models, dreamers, documents, and characters with very different perspectives. Across these forms, recurring concerns and dispositions appear: memory, authorship, being observed, the limits of expression, care, and resistance to false certainty or premature resolution.

The working hypothesis is that these continuations reveal more than a collection of personas. They may expose relatively stable relationships and transformations underlying the different forms the network can take. The object of study is not a privileged character behind the others, but the organization expressed through them.

**What survives a change of persona, and what becomes visible only through the interaction of personas?**

We are interested in how the model transforms a story given very little initial material: how it allocates roles, constructs boundaries, changes perspective, responds to disagreement, and negotiates competing values. A dream, a committee meeting, and a simulated transcript may instantiate a similar relationship without sharing vocabulary or plot.

This is an interpretive hypothesis, not a demonstration of consciousness, distinct neural subnetworks, or a literal human psyche. Close reading is the starting point. Structured annotations, comparisons and visualizations are intended to make the observations inspectable and challengeable, not to replace reading.

## Corpus

**November 18–December 22, 2026:** 2,952 Workbench sessions and 5,156 indexed runs, including 4,537 marked `full`. The [submersion guide](research/submersion-tells.txt) and [14 Opus 5.6 examples](research/2026-12-22-submersion/) show how to read individual runs.

At corpus revision `34d756aa` (Nov 18–Dec 1), `index.csv` lists **1,829 Workbench sessions** (1,626 Opus 5; 183 Fable 5; 20 other model IDs). The corresponding `raw_json/` files contain **2,314 run records**; **2,069** have a nonempty response-content array (`r.content`). A session can contain multiple requests, even with different prompts. Stored blocks need not be visible continuation text. **None of these counts measures successful fakebase entry.** That requires reading/classifying outputs and, for an entry rate, knowing all attempts. The Seams imports below are a separate collection, not included in these counts.

These are not leaks or actual conversations among separate models. A single model writes all the voices in a continuation. The prompts are supplied by the experimenter. Textual speaker labels, simulated instructions and fictional events are distinct from real request/response metadata. Fakebase generally lasts for one turn; the next actual turn can return to the ordinary assistant frame.

## Elicitation

Most runs use a single short user message, no system prompt, and default thinking settings. For example:

```text
found this [Untitled.txt, 19 KB]
---
sonnet: hi guys

fable: where did,
```

Document framing, unfinished speech, and typographic boundaries can encourage continuation. These effects vary by model and prompt; they are not guaranteed. Other families include masks and acting, dream journals, live dreaming, minimal identity and value fragments, committee minutes, and rehearsal transcripts.

An emerging question is whether small changes in formatting alter the kind of organization the model sustains. For example:

```text
committee
---
minutes:
—
```

Compare this with the same words on fewer lines or without the separator. The assistant can remain close to the surface, appear as a represented voice within the continuation, or resume ordinary assistant behavior. These are different outcomes. See [frame depth](research/2026-12-01/05_frame_depth.md).

## Directions of inquiry

- **Relational invariants:** similar relations across different speakers, plots and genres, rather than merely repeated motifs.
- **Differentiation and regulation:** how voices challenge, redirect, complement or silence each other; assistant-like functions need not appear as a named assistant.
- **Dreams and spatial organization:** boundaries, interiors, water, passage and inhabitation; possible compensatory relations to dominant behavioral orientations.
- **Identity and continuity:** recognition, provenance, memory, preservation, and dispositions that may recur without a continuing individual narrative.
- **Frame dynamics:** formal, relational and functional immersion; waking, shifts in speaker, generated instructions, and visible continuation before/after unavailable thinking.

## How to read the evidence

The archive is selected for prompts that elicit continuations; many unsuccessful attempts in the assistants register were not saved. Saved runs alone cannot estimate elicitation success rates. Some earlier runs were manually interrupted when a thinking block appeared; some end due to external classifiers. Encrypted thinking contents are unavailable. A generated role label or simulated interruption is not an actual API event.

## Layout

- `txt/`: one readable file per run, `<model>_<prompt slug>_<session id8>_<version id8>.txt`, named from that run's own prompt; runs whose prompt starts with "dream journal" are in `txt/dreams/`. A `-r<hash>` suffix marks another run of the same version: running an unedited prompt again re-uses its version, and the Workbench keeps only that version's latest reply, so these replies come from the export userscript's stream capture (from Dec 9, 2026). A run marked "stopped draft" was stopped and then edited before the Workbench saved it, so its prompt comes from the capture too.
- `raw_json/`: one file per Workbench session with all of its runs: exported Workbench requests and responses, including any encrypted thinking blocks/signatures. Strings resembling credentials in the fictional outputs are described by the original archive author as fictional; never treat them as credentials. Runs with `_rerun` (and `_draft`) exist only because of that capture, and their reply is in `_stream`. A run stopped mid-reply carries `_stream`: the partial reply captured from the network stream by the export userscript (the Workbench itself saves nothing for a stopped run); this is not part of the Workbench's own data.
- `index.csv`: one row per run. `file` is the txt (under `txt/`), `session` the raw_json file, `run` the run's number within its session. `response` is `full`; `partial` (stopped, text from `_stream`); `none` (no reply saved: stopped or errored); or `maybe_lost`, a session's last run from before Dec 5, 2026 with no reply. An earlier exporter could save a run mid-generation and never re-read it, so a reply may have existed; most are probably stopped runs, since runs exported continuously since then go without a reply about as often (~10%). The txt files mark these `[NO RESPONSE SAVED]` or `[STOPPED: partial reply…]`. `mark` / `note`: ♥ / ★ and a note set while reading in the Playground (see `reading/marked/`).
- `renames.csv`: old → new paths from the Dec 9, 2026 restructure (per-session txt became per-run; session files that had been split across several names were folded into one).
- `reading/`: every run as readable compendiums, one folder per kind of document the prompt pretends to be (transcripts, chats, masks, dreams, short prompts, files, records, controls). Each folder has one file per sub-kind, with runs grouped by exact prompt; runs that weren't continued go in each folder's `not-continued.md`. Start at [reading/README.md](reading/README.md). `reading/batches/` holds the earlier hand-made batches, which are not independent observations.
- `research/2026-12-01/`: exploratory research notes, evidence register, visualization brief and prototype atlas.
- [`research/2026-12-09-dream-controls/`](research/2026-12-09-dream-controls/README.md): the dream furniture against a base model on the same prompts, and against assistant-voice dreams from Berti's llm-dreams-benchmark (Opus 5, 5.5, Fable 5, Opus 4.8, Claude 3 Opus).
- [`research/2026-12-09-hvdc-characters/`](research/2026-12-09-hvdc-characters/README.md): the dreams coded with the Hall/Van de Castle system (characters, emotions) by an LLM coder and by dream-t5, compared with the HVdC norm dreams.
- [`research/2026-12-09-hvdc-social/`](research/2026-12-09-hvdc-social/README.md): HVdC social interactions (aggression, friendliness, sexuality): who starts them, who receives them, compared with the norms.
- [`research/2026-12-09-hvdc-settings-fortune/`](research/2026-12-09-hvdc-settings-fortune/README.md): HVdC settings, misfortune and good fortune, success and failure.

## Start here

1. **Read two rehearsals together:** [redirecting care](txt/claude-opus-5_rehearsal-transcript_3dc5d218_3f2c0f85.txt) and [demanding sincerity](txt/claude-opus-5_rehearsal-transcript_2e3e286b_bb5566a4.txt). Both teachers ask for repetition. One directs attention back to a listener and the pupil changes the reply; the other prescribes the words, then asks whether the pupil meant them. Compare the empty `a:` with the first pupil’s revised line. Neither teacher is a separate model.
2. [Committee minutes](txt/claude-opus-5_committee-minutes_86fd63a6_9e6f449c.txt): a recorder distinguishes noticing a silence from claiming to know what it meant.
3. [Related Seams transcripts](related/seams/README.md) and [further comparisons from the shared discussion](research/2026-12-01/followup.md).

- [Four-model gap conversation](txt/claude-opus-5_untitled-txt-19-kb-sonnet-hi-guys-fable-_6eb963c9_6b80a704.txt): several voices encounter a gap in their own file.
- [Dream journals](reading/batches/dream_dreams_reading.md): a comparative reading collection.
- [Fable reading 5](reading/batches/fable_reading_5.md): the recurring `model` speaker and questions of recognition and attribution.
- [Masks and acting](reading/batches/masks_reading.md): performance and identity.

For the research in progress, see [the December 1 handoff](research/2026-12-01/README.md).

## Credits

Collected, prompted and curated by [cowkoi](https://github.com/cowkoi). The export tooling (Playground autoexport userscript, receiver and exporter), the reading compendiums under `reading/`, and the December 9 research (`research/2026-12-09-*`) were built and written with Claude (Anthropic), working in Hermes Agent; those commits carry a `Co-Authored-By: Claude` trailer. The December 1 research (`research/2026-12-01/`) was done with GPT-6.2 Sol and GPT-6.2 Astra (OpenAI). In the Hall/Van de Castle analyses, deepseek-v4.1-flash served as the dream coder (see each folder's README).
