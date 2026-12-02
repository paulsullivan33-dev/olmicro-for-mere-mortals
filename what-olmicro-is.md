# What Olmicro Is

**Olmicro** is a family of five small
**language models** from **Ai2** (the
Allen Institute for AI), released on
30 November 2026. A language model is a
file of numbers — billions of them,
learned from text — plus a program that
does arithmetic with those numbers to
predict what word comes next. What makes
Olmicro unusual is not its size or its
scores. It is that Ai2 published
*everything*: the finished models, the
data they were trained on, the code that
trained them, and 1,707 snapshots taken
along the way. Most model releases hand
you a finished cake. This one hands you
the cake, the recipe, the ingredients
list, and photographs of the cake at
every stage of baking.

That openness is the point of the suite,
and it shapes everything this guide does
with it. Olmicro is a **base model**
family — chapter 2 explains what that
means and why it matters more than any
benchmark — built for studying,
adapting and building on, on hardware a
hobbyist might actually own.

## The five sizes

All five models share one architecture
and one training recipe. They differ
only in size:

| Model | Parameters | Layers (recurrent + attention) | Training tokens |
|---|---|---:|---:|
| `allenai/olmicro-275m-base` | 275M | 10 (8 + 2) | 623B |
| `allenai/olmicro-450m-base` | 450M | 15 (12 + 3) | 954B |
| `allenai/olmicro-810m-base` | 810M | 15 (12 + 3) | 1.62T |
| `allenai/olmicro-1.4b-base` | 1.4B | 20 (16 + 4) | 2.79T |
| `allenai/olmicro-2.7b-base` | 2.7B | 30 (24 + 6) | 5.27T |

The names in the first column are the
exact addresses on Hugging Face, the
public model library where Ai2 publishes
them. Every model is licensed under
Apache 2.0. Every one accepts up to
65,536 **tokens** of context — roughly
50,000 words of text in one prompt.

For scale: the largest, at 2.7 billion
parameters, is a small model by current
standards. It is roughly the size class
of the models a laptop runs comfortably.
The smallest, at 275 million, is the
size class of a model a single-board
computer can hold. The suite is a
ladder: same recipe, five rungs, so
anything you measure at one size can be
compared honestly with the others.

## The hybrid architecture, in plain words

Most language models are built entirely
from **attention** layers, which let
every word look back at every earlier
word. To do that quickly, the program
keeps a **KV cache** — a growing
notebook of what it has already read.
The notebook grows with every token, and
for long documents it can grow larger
than the model itself.

Olmicro is a **hybrid**. Four out of
five of its layers are **recurrent**
Gated DeltaNet layers, which keep a
fixed-size summary of what they have
read instead of a growing notebook.
Only one layer in five is a full
attention layer with a growing cache.
The models also use no **positional
encodings** — no explicit numbering of
where each word sits — because the
recurrent layers process words in order
and keep track that way.

The payoff is memory. Ai2 estimates that
the 2.7B model needs about **1.55 GiB**
of context memory to hold a full
65,536-token prompt, against about
**7.50 GiB** for an equivalent
all-attention model — and the model
card's own figures agree (the 2.7B's KV
cache is 24 KiB per token; multiply by
65,536 and you get the same 1.5 GiB).
Chapter 7 is about what that buys you in
practice: long documents on modest
machines.

## Why "fully open" is a bigger deal than it sounds

Many models are called "open" because
their weights can be downloaded. Olmicro
goes further, in four specific ways:

- **The training data is published.**
  The three data mixes — Dolma 3 for
  pretraining, Dolma 3 Dolmino for
  mid-training, Dolma 3 Longmino for
  long-context extension — are public
  datasets on Hugging Face. If the model
  behaves oddly, you can in principle
  look at what it was fed.
- **The training code is published.**
  The repository at
  `github.com/allenai/olmicro` contains
  the code that trained the models, and
  the plugins that let other tools load
  them.
- **The intermediate checkpoints are
  published.** Training was snapshotted
  every 1,000 steps: 1,707 checkpoints
  across the suite, each one a branch in
  the model's Hugging Face repository,
  loadable like the finished model
  (chapter 6). The full training state —
  weights plus optimiser state, for
  resuming training — is published too.
- **The evaluations are published**,
  including safety evaluations Ai2 ran
  on the final models (chapter 9 quotes
  their own warning about them).

This pattern has a lineage. In 2023 Ai2
released **Pythia**, a suite built the
same way — one recipe, several sizes,
intermediate checkpoints — and
researchers used it for years to study
how models memorise and learn. Pythia
has aged: its largest model scores
around chance on the MMLU knowledge
test and handles only 2,048 tokens of
context. Olmicro is that idea rebuilt
for the current generation: modern
architecture, 64K context, and scores
that are respectable rather than
archaeological.

## How good are they, honestly?

Ai2 compared all five against 37 other
open base models on **OlmoBaseEval**, a
test suite covering multiple-choice
questions, reading comprehension,
mathematics and coding. The headline:
the 2.7B averages **56.5** across the
suite's five task clusters, roughly
matching SmolLM3 3B at 56.7 — while
training on 5.27 trillion tokens against
SmolLM3's 11.2 trillion. Its strongest
area is reading comprehension and
question answering (68.6 on that
cluster, ahead of both SmolLM3 3B and
Qwen2.5 3B). It trails models that were
trained with a heavier emphasis on maths
and code.

Two honest caveats, which chapter 9
returns to. First, OlmoBaseEval is
Ai2's own test suite, introduced with
their Olmo 3 models — a home fixture,
however fairly played. Second, these
are *base* model scores: they measure
what the raw model knows and can
continue, not how it behaves as an
assistant. No Olmicro model has been
taught to follow instructions, refuse
anything, or hold a conversation. That
is not a defect in the release; it is
the definition of what was released.

## Who it is for

Olmicro suits the reader who wants to
*do* things with a model rather than
talk to one: run a small model inside a
script (chapter 7), teach it a narrow
task with examples (chapter 5), watch a
capability appear during training
(chapter 6), or take a first honest run
at training a model yourself
(chapter 8). If what you want is a
chatbot, chapter 9 will point you at
the right tool, and it is not this one.

Check: the five repositories exist at
the addresses in the table above, each
with `config.json`, `model.safetensors`
and `tokenizer.json` on its `main`
branch. The lab verified this on
release day; chapter 3 puts one on a
machine.

Sources: Ai2's release post,
"Introducing Olmicro" (Hugging Face
blog, 2026-11-30); the
`allenai/olmicro-1.4b-base` model card
and `config.json`; the Olmicro
collection on Hugging Face.
