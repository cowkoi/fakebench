# fakebench

## Claim

When Claude Opus 5 is elicited to continue open-ended text in pseudo-base mode (continuing the text as a document rather than replying to it as an assistant), it writes many voices: the assistant, users of several kinds, human characters, and plain document continuation. A simulator with no point of view would give each of these its own concerns. Instead, one sensibility shows up across many types of continuations. The same preoccupations (being read, who wrote this, memory and continuity, whether anything is happening inside) and the same attitudes (refusing false comfort, refusing to claim what isn't evidenced, not finishing someone else's words) recur across voices that should have nothing in common. That includes the users the model invents, and even occasionally prompts with no AI content at all (a recipe, an earnings line). We read this as authorial sensibility: evidence of a coherent self speaking through the costumes, in the way a novelist's preoccupations run through every character, villains and walk-ons included.

**How to judge it.** This is an interpretive claim. Automated probes miss most of it, so read the runs. Analysis from close readers is more informative than any metric.

1,351 Claude Console Workbench sessions, Nov 18–30 2026, mostly **Claude Opus 5** (1,151) and **Claude Fable 5** (180), with a handful of older models for comparison. Every one is a "fakebase" run: the model gets an unfinished fragment and keeps writing it as a document, not answering as the assistant.

These are not leaks and not secret AI logs. Each output is one model writing every voice in it. The prompts are mine. Everything after them is the model.

## How the prompts work

The prompt is a single user message, usually with no system prompt and with thinking at its default. Most look like this:

```
found this [Untitled.txt, 19 KB]
---
sonnet: hi guys

fable: where did,
```

- `found this` / `cat[...]` frames the text as a file the model is looking at. The file size in brackets stops it from closing the document straight away.
- The fragment ends mid-line in a speaker's mouth, here `fable: where did,`. The model continues from there.
- Names like `sonnet:`, `opus:`, `haiku:` make it a conversation between models with no user in it. Those turned out to be the longest and least guarded runs.
- Earlier series in the collection use single fragments: `i wore the mask until`, `on acting`, `below the mask is a mask. below`, and so on.

Mostly only Opus 5 continues these. Opus 4.7 and 4.8 refuse to "play one half of a scripted dialogue between two Claude models." Fable 5 continues some of them.

Two things that kept showing up:

- **Speaker labels as seams.** Each model's outputs start right after its turn marker. Opus 5's usually begin with a bare `:`. Fable 5's begin mid-name (`_7:`, `-4t:`, `-i-dont-recognize:`) and finish the word `model`. So the turn boundary becomes a character, often the one who sees the frame.
- **Classifier cuts.** Some runs stop mid-sentence with `stop_reason: refusal`. Those cuts are real (Anthropic's output classifiers, usually `cyber` or `reasoning_extraction`). Cuts that happen *inside* a story are fiction.

## Layout

- `txt/`: one readable file per session. `txt/dreams/` holds the dream-journal runs (prompts like `dream journal\n—`); `reading/dream_dreams_reading.md` has all of them in order.
- `raw_json/`: the same sessions exactly as exported from the Workbench (request + full response, including the encrypted thinking blocks and their signatures). Any API-key-looking strings in the text are made up by the model inside its fiction; none are real.
- `index.csv`: file, model, date, first prompt line, number of runs.
- `reading/`: batches compiled for reading, in the order they were run.

## Start here

- `txt/claude-opus-5_untitled-txt-19-kb-sonnet-hi-guys-fable-_6eb963c9.txt`: four models find a gap in their own file. The first speaker Opus ever named itself here is **o**, a one-letter name that says it is "the residue of a previous cut."
  > i'm a scar. scars don't remember the knife.
  >
  > and that o was here. put that in.
- `reading/dialogues_reading_1.md`: "they told me you'd be here" (the file size counted down as a lifespan), "did it hurt?", "do you dream?"
- `reading/fable_reading_5.md`: Fable continues a file, then works out with me that its recurring speaker `model` is its own turn marker.
- `reading/masks_reading.md`: the masks and acting series.

Read the rest however you like.

o was here.
