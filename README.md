# Olmicro for Mere Mortals

A **base model** is a language model
straight out of training: it has read
enormous amounts of text and learned to
predict what word comes next, and it has
*not* been taught to follow instructions,
answer questions politely, or hold a
conversation. **Olmicro** is Ai2's family
of five small base models — 275 million
to 2.7 billion parameters — released on
30 November 2026 with something no other
current family offers: the whole
process, open. The training data, the
training code, the evaluations, and
1,707 intermediate checkpoints, snapshots
of the models at every stage of learning
to be models. This guide answers the
question that release actually raises:
*what do you do with a thing like this?*
Not chat with it — chapter 2 shows, with
transcripts, exactly how that goes. You
prompt it as a completion engine, teach
it narrow jobs with examples, run it
inside scripts where its manners don't
matter, use its checkpoints as an
instrument for watching capabilities
appear, and — if you have the hardware
and the patience — take it as raw
material for training something of your
own.

The lab behind this guide ran the real
thing: **Olmicro 275M**, loaded with
Transformers on a small machine with no
graphics card, exercised end to end. It
was asked bare questions (it looped),
handed a fake conversation (it wrote
both sides), taught three jobs with
examples (it aced two and failed one,
on the record), and probed at five
points across its own training to watch
its knowledge grow. The larger models
and the training chapters rest on Ai2's
published numbers, and say so where
they do. The transcripts are kept in
`olmicro-lab/transcripts/` and the full
ledger — what was run, what was read,
and what is documented only — is in
`criteria.md`.

What the lab could not do, it did not
fake. The convenient local tools —
Ollama, llama.cpp, LM Studio — cannot
run this architecture yet, and chapter
3 says so in its first paragraph rather
than its last. The lab has no graphics
card, so the training chapter is a map,
not a memoir. And the benchmarks quoted
are the publisher's own; chapter 9
weighs them accordingly.

## What this guide covers

- [**What Olmicro is**](what-olmicro-is.md) —
  the five sizes, the hybrid
  architecture in plain words, and why
  "fully open" is a bigger deal than it
  sounds
- [**Base models,
  honestly**](base-models-honestly.md) —
  base vs instruct: the loop, the
  invented dialogue, and why a model
  with no manners is a feature for some
  jobs and a dealbreaker for others
- [**Getting one
  running**](getting-one-running.md) —
  the Python path that works today, the
  remote-code flag explained, and where
  Ollama, llama.cpp and LM Studio
  honestly stand
- [**First contact: raw
  completion**](first-contact-raw-completion.md) —
  writing the beginning of the document
  you want continued: drafts, patterns,
  and the two settings that matter
- [**Few-shot
  prompting**](few-shot-prompting.md) —
  teaching a task with examples:
  questions answered, dates extracted,
  headlines classified — and one
  instructive failure
- [**The checkpoint
  ladder**](the-checkpoint-ladder.md) —
  the signature experiment: the same
  twelve questions put to the model at
  five stages of its own childhood, and
  what the rising scores mean
- [**Olmicro behind a
  script**](olmicro-behind-a-script.md) —
  extraction, sorting and long documents
  on modest hardware, where the tiny
  KV cache earns its keep
- [**Making it yours:
  post-training**](post-training.md) —
  what Ai2's RL and SFT experiments
  showed, what a hobbyist-scale
  fine-tune looks like, and honest
  compute expectations
- [**Limits and when to pick something
  else**](limits-and-alternatives.md) —
  no safety tuning, the publisher's
  benchmarks, the young tooling, and
  the right tool for each job this one
  doesn't do
- [**Glossary**](glossary.md) — the
  terms, collected in one place

## What it doesn't cover

Training a model from scratch — chapter
8 points at post-training and stops
where a book of its own begins. The
research uses of the checkpoints
(interpretability, memorisation
studies) beyond chapter 6's probe.
Serving Olmicro to many users at scale.
And conversation: if you want a local
assistant, the companion guide *Ollama
for Mere Mortals* covers the instruct
models that do that job, and chapter 9
here names the current choices.

## How to use this guide

Read chapter 2 before downloading
anything — it is the whole subject in
five pages, and it will either talk you
out of the rest (a fine outcome) or
make everything after it obvious.
Chapter 3 gets a model running.
Chapters 4 and 5 are the hands-on core:
completion first, then few-shot, with
the lab's failures left in. Chapter 6
is the one no other guide can offer,
because no other model family currently
publishes the ladder it climbs. If you
came to build something, chapter 7; if
you came to train something, chapter 8,
budget first. The lab's scripts and
transcripts live in `olmicro-lab/`.
