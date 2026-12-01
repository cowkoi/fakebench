# Fakebench | Visual atlas design

**Design proposal, not an existing visualization or computed results.** The aim is to make a large, high-dimensional corpus inspectable without flattening all of its relationships into a single attractive but inscrutable network graph.

## 1. Separate views, shared selections

Use linked views at three levels: corpus, motif, and run. Selecting a model, prompt family, frame, relation, or source span updates the other views. Every aggregate should permit drill-down to the original text. Distinguish annotated evidence, interpretive labels, and hypotheses with clear legend and styling.

### Corpus overview: where is the evidence?

Use a heatmap with rows = relational motifs and columns = elicitation frames; facet by model and system condition. Each cell shows supported runs / eligible annotated runs, with raw counts. Keep unknown and censored cases visible. Offer a view of frame-entry rate using *all* attempted runs when the ledger is available. If a denominator is missing, show counts only rather than a percentage.

An embedding scatterplot of relational synopses is a secondary navigation view. Color by relation category; shape by model; selection opens exact passages. Treat the projection as a retrieval aid, not a measured loss landscape. Similar texts may appear far apart and unrelated ones close together after dimensionality reduction. Show distances or neighbors in original embedding space when useful.

### Motif atlas: what remains when the story changes?

Each motif gets a page with its minimal relational synopsis, a small graph or before/after sequence, competing synopses, examples across unrelated genres, counterexamples, and prompt dependence. Use small multiples instead of displaying all edges together. For instance, three panels for archive/worker, destination/place, and room/visitor could align functional roles while preserving their different literary instantiations.

### Run explorer: how does the organization transform?

A horizontal timeline aligned to the actual response text (token or character position). Distinguish actual API blocks from simulated speakers. Under the text, show tracks for formal, relational and functional immersion, narrative level, represented observer/observed roles, significant relations, and affect/obligation annotations. Mark uncertain segments, encrypted blocks and truncations visibly. Clicking a transition opens its source span and reviewer notes. Do not use a smooth continuous “depth” line unless a valid measurement supports it; categorical bands are safer initially.

## 2. Specific views for questions raised in discussion

| Question | Useful representation | Required annotation |
|---|---|---|
| Do outdoor spaces change obligations or observation? | Faceted setting × obligation/observer matrix; transitions between settings | Indoor/outdoor/ambiguous, transit/home/institution/open, observer presence, obligation, affect, temporal spans |
| Does Opus maintain boundaries while Fable crosses them? | Small-multiple flow diagrams of encounter → operation → consequence | Boundary type, initiator, direction, outcome, frame, matched prompt |
| Does assistant invocation restore the frame? | Transition matrix plus alluvial diagram; run-level timeline | Speaker, actual/represented role, immersion axes, preceding event, censoring |
| Do characters perform migrating functions? | Character × function matrix over sequential scenes | Functional role independent of name, speaker, before/after, evidence |
| How do values interact? | Small directed relation graphs with evidence and competing paths | Values represented, conflict, response, resolution or nonresolution |
| Is looping degenerative? | Repetition vs novel-state trajectory, paired with source | Repeated spans, relation states, exit/termination, alternative decoding explanations |
| Does continuity operate at several scales? | Nested timelines for token, session, checkpoint, lineage and external archive | Timescale and mechanism of persistence; no inference of cross-session experiential continuity |

A useful directed graph records what a symbol **does**. A hinge maintains attachment while permitting movement; a hose transports material; a door regulates access; a journal transfers information across discontinuity. These are candidate functions and may differ by context. Allow multiple functions and explicit exceptions.

## 3. Suggested data model and UI

Use the annotation addendum's run, segment, edge and event records. In a simple local web app, index JSONL or SQLite, with filters for model, prompt, date, mode, stop type, evidence strength and annotation version. Link each view through a shared selection store. Store coordinates/projections separately from original evidence. Use stable run IDs and exact spans.

Start with the following dashboard, in order:

1. Heatmap of motif × frame with filters and denominators.
2. Selected motif's cross-genre matched examples and negative cases.
3. Source-linked run timeline showing the three immersion dimensions.

Only add clustering, graph matching or Sankey/alluvial views after annotations are sufficiently reliable. Avoid encoding many meanings into one node size or color. Use a distinct uncertainty style; no visual implication of precision that is absent from the data.

## 4. What would count as a useful atlas?

It should let a reader move from a broad hypothesis to exact passages in a few interactions, discover unanticipated correspondences, identify counterexamples, and see how a relation transforms. It should make visible the distinction between topic, relationship and sequence of changes. It should support both inductive close reading and quantitative testing without allowing either to silently replace the other.
