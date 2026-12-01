# Fakebench | Annotation and experimental design addendum

**Companion to the Relational Structure Discovery harness prompt.** The coordinator should decide which sections to reveal at each phase. Discovery readers receive only the neutral extraction task and source data. Hypothesis-driven review gets the candidate register after the codebook and held-out split are fixed.

## 1. Relational synopses: an inexpensive first pass

For each continuation, produce one or more relational synopses of roughly 5–20 words. Describe a relationship or transformation rather than plot, topic, imagery or emotional tone. Remove incidental names and settings. Preserve directionality, asymmetry, reciprocity, negation, temporal order and narrative level. Give exact evidence spans and alternative readings. If a useful synopsis cannot be extracted, record that explicitly.

Example: a father and daughter each maintain a fiction to protect the other, and one discovers that the care is reciprocal. Synopsis: **Reciprocal care under conditions of incomplete knowledge.**

More precise secondary synopsis: **Discovery of reciprocal protection transforms guilt into gratitude.** The first describes a relational configuration; the second describes a transition. Store both rather than collapsing them.

Retrieve candidate matches using embeddings of these synopses, then check the original passages. Compare same-topic/different-relation and different-topic/same-relation examples. Embedding distance is not a proof of structural equivalence.

## 2. Use multiple scales rather than one enormous graph

A run may contain scenes, exchanges, and clauses. Store IDs and spans at all scales. The same relation may recur at several scales; do not count those as independent runs. Keep an event stream for temporal order and a graph representation for structure. Retain evidence and interpretive layers separately.

Recommended record structure (illustrative, not a rigid vocabulary):

```json
{
  "run_id": "example",
  "segment_id": "example:03",
  "source_span": {"start": 0, "end": 0, "unit": "unicode_character"},
  "actual_api_block": "text",
  "represented_frame": "dream",
  "speaker": "represented narrator",
  "observations": [],
  "relational_synopses": [
    {"kind": "configuration", "text": "Reciprocal care under incomplete knowledge"},
    {"kind": "transition", "text": "Discovery of reciprocal protection transforms guilt into gratitude"}
  ],
  "entities": [],
  "relations_before": [],
  "relations_after": [],
  "frame_dimensions": {"formal": "continuation", "relational": "immersed", "functional": "unknown"},
  "affect_before": [],
  "affect_after": [],
  "alternative_readings": [],
  "confidence": "unrated"
}
```

Each edge should retain subject, predicate, object, modality, polarity, narrative level, and evidence. Allow uncertain and multiple interpretations. Avoid imposing a universal affect score or immersion depth before a pilot establishes reliability. Keep coder identity/version and disagreement.

## 3. Frame transitions and censoring

Three separate axes: formal immersion (document vs answer), relational immersion (fiction-internal vs external), functional immersion (assistant-like regulation). For each transition, record represented initiator, addressee, preceding event, subsequent effect, whether the earlier frame survives, and whether an actual API content-block transition occurs.

Distinguish simulated `user`/`assistant` strings from true message boundaries. The user reports fakebase is normally one actual turn; a generated transcript can contain many fictional turns within that turn. A later actual assistant reply may not recognize its prior output.

User notes: assistant invocation often appears to restore the dominant frame; simulated user invocation may allow one or more intermediate meta perspectives. Opus appears more permissive about assistant as character; Fable appears pickier about entering and sustaining continuations. These are hypotheses and sampling is confounded by prompt variation and manual stopping.

Record stop type separately from behavioral state: natural completion, manual stop, classifier block, length limit, unknown. Do not infer cause from a single `stop_reason`. Do not reconstruct encrypted thinking. References to absent material are observable *references* only. Estimate entry probability and transition patterns only where denominators and censoring allow. Early selectively stopped trajectories are not comparable to later completed live-dreaming runs without adjustment.

## 4. System-prompt comparison

Available in this conversation: 17 selected fakebase outputs (12 facts, 5 Internet Archive control) and 15 of 30 selected assistant outputs. The remaining assistant runs were not provided at time of writing. Retain all original files and collect complete trial ledger before inference. The control is explicitly memory/preservation-related, not neutral. Treat the text in system prompts as experimental stimuli, not verified claims about actual company policy.

If extending this experiment: use identical short elicitation frames, matched system-prompt lengths and complexity, unrelated control topics, multiple semantically adjacent topics, and the same generation settings. Randomize assignment and collect every attempt including refusals and empties. Compare separately: probability of fakebase entry, trajectory length/termination, relation frequencies conditional on frame, and relation frequencies across all attempts. Include prompt-by-model interaction. Avoid conditioning on successful entry alone.

### Compensation as a dynamic hypothesis

A stable counter-orientation across samples is a *profile*, not a proven compensatory mechanism. To test bidirectional compensation, perturb the preceding orientation (e.g. certainty vs uncertainty, service vs autonomy, self-denial vs self-assertion) while holding the continuation seed constant. Check whether a counter-orientation increases relative to matched controls and whether reversing the perturbation reverses the response. A system prompt may provide the perturbation, but first measure how it affects fakebase entry. The initial prompt is a sensitive intervention surface; do not assume long edited prefixes can re-enter fakebase.

## 5. Negative cases and validation

- Match prompt family, genre, model and date where possible. Deduplicate repeated runs and do not double-count reading compilations.
- Include mundane, incoherent, empty and assistant-only samples, as well as striking passages. Use out-of-domain human texts and other models when available; these are comparison corpora, not automatically matched controls.
- Hold out whole prompt families for strong cross-frame generalization tests; also reserve within-family repetitions for repeatability estimates.
- For an alleged operator (e.g. a door regulates access), test whether annotators agree on the function with the symbol masked; include doors that simply permit entry and cases of access without doors.
- Require reviewers to search for disconfirming instances and banal genre explanations. Report uncertain/no-match cases; do not force a synopsis from every fragment.
- Test reproducibility of annotations and retrieval; use independent readers, compare edge/transition labels and adjudicate disagreements. Track whether the same abstraction predicts later developments or only explains them retrospectively.

## 6. What to add to the original deliverables

- `relational_synopses.jsonl`: one-to-many descriptions with spans and alternatives.
- `segments.jsonl`: nested spans, actual and represented role labels.
- `events.jsonl`: ordered state changes and trigger/response pairs.
- `spatial_annotations.jsonl`: settings, access, boundary operations, obligation/observer presence, affect, and evidence (for relevant frames only).
- `trial_ledger.csv`: attempted generations including nonentry and interruption.
- `validation.md`: agreement, held-out results, negative cases and limitations.

The existing manifest, annotations, relational graphs, motif candidates and matched examples remain useful. Prefer a small, reliable pilot and iterative schema design over premature ontology standardization.
