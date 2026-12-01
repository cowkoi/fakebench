# Harness task: visualization first

## Objective

Turn the existing observations into a browsable visual research environment. Do not run new model generations. Do not begin another extensive close-reading pass. Use the existing notes, the seed dataset, and repository metadata. The goal is to expose the relationships we have already noticed, allow exploration, and leave room for new observations later.

Read `context/01_research_framework.md`, `context/02_candidate_relations.md`, `context/03_annotation_addendum.md`, `context/04_visual_atlas.md`, and the new 05/06 notes. Start from `observations.json` and the standalone `atlas.html`. Pin the current commit; reconcile paths with the local clone. Do not turn hypotheses into findings merely because they appear in notes.

## Deliver in this order

1. **Corpus inventory.** Parse index.csv and raw_json metadata programmatically: model, exact prompt, canonical prompt family, time, stop reason, output length, thinking block presence and visibility, source path, known censoring. Keep missing values null. Compute counts from the data, not prose. Do not infer fakebase success rates without all attempted runs. Make coverage and missingness visible.
2. **Relation atlas.** Extend the seed prototype: matrix of relation × frame, model filters, searchable relational synopses, evidence cards with source spans and alternatives, and distinguish observed examples from proposed connections. Count unique runs and observations separately. Permit selecting two relations and showing the shared sources. Do not imply statistical prevalence from curated rows.
3. **Run explorer.** Show selected existing examples as synchronized lanes: actual response content blocks; represented speakers; formal, relational and functional immersion; relational transitions; setting and affect where already known. Mark unknown thinking as a gap. Distinguish generated instructions from real user turns. Preserve the exact original text and line offsets. Do not annotate every run now.
4. **Comparison panels.** Plot the committee variants' saved-run counts and stop outcomes, plus output length and latency when timestamp semantics are verified. Compare similar prompts within a family, include the assistant-like counterexamples, and show separate axes rather than invented depth values. Use the rehearsal cases to illustrate that encrypted thinking is not a frame termination.
5. **Spatial view.** Display annotated locations as inside/outside/transit/other/unknown; transitions, boundaries, observers and obligations. Where labels have not been extracted, show 'unannotated' instead of zero. Distinguish motifs from operations. Provide an evidence-only graph for the mother/cleaning, room/environment, water/boundary and absent-figure hypotheses.

## Visual design

Favor small linked views over one hairball. Use a consistent color for each relation family and separate encodings for model, source status and uncertainty. Label edges with verbs. Provide a source inspector alongside graphs and charts. Include a reset, search, filters and export of the selected observations. A graph edge should have an explicit evidence basis; inferred similarity edges should look different. Do not use force-layout coordinates as measured semantic distances. The dataset is high-dimensional; each view is an explicit projection.

## Suggested data model

- `runs`: one row per real run; exact prompt bytes and provenance.
- `spans`: text offsets and block metadata; represented speaker and frame, separately.
- `observations`: source spans, short relation description, concrete relation/operation, roles, alternatives, annotator, confidence/status, candidate tags.
- `links`: observation pairs with shared structure, meaningful differences, review status and evidence.
- `attempts`: optional ledger of all attempts, including unsaved failures; leave unavailable denominators null.

Keep seed annotations distinct from newly inferred labels. Use existing context as a source of hypotheses, not an automatic classifier. Store qualitative flags as such, not numerical scores. Any automatic embedding clusters are retrieval aids and must link to original passages; they are not measured model activation spaces.

## Acceptance criteria

- Runs can be found from relations and relations from runs.
- Every quantitative chart declares its unit, denominator, source and coverage.
- The user can compare two different frames expressing a candidate relation without reading an entire corpus.
- Actual metadata is never conflated with narrative text.
- The atlas makes counterexamples visible and supports unknown values.
- No new generations or exhaustive analysis required for first delivery.

Deliver a locally runnable site or standalone HTML, dataset files, and a short README with instructions and limitations. Keep the implementation simple enough to extend later.
