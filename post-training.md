# Making It Yours: Post-Training

Every other chapter treats the base
model as a fixed object: prompt it,
script around it, measure it. This one
is about changing it. **Post-training**
is the extra teaching that happens
after pretraining — and Olmicro is
unusually honest raw material for it,
because Ai2 published not just the
finished models but the checkpoints,
the data and the code, and then showed
their working on what post-training
these particular models can do.

This chapter is **pointers, not a
course**. Training is a book of its
own; what follows is what Ai2
demonstrated, what a hobbyist-scale
version of it looks like, and what it
honestly costs. The lab did not train
anything for this guide — the lab
machine has no graphics card — so
everything here is documented from
Ai2's release, and labelled as such.

## What Ai2 demonstrated

Two experiments, both on mathematical
reasoning, both starting from the raw
base models.

**Reinforcement learning (RL),
directly from base.** The models were
rewarded for correct answers to maths
problems — no instruction tuning first,
nothing but the reward signal. In 400
training steps, MATH-500 accuracy **at
least doubled at every size**:

| Model | MATH-500 before | MATH-500 after RL |
|---|---:|---:|
| Olmicro 2.7B | 37.4% | 77.3% |

The 2.7B's score on AIME 2026 —
competition problems, the hard end —
rose from 1.5% to 14.5%. And the detail
that matters for this guide's readers:
for models up to 1.4B, these runs
finished in **under seven hours on a
single GPU node**. That is a research
lab's node, not a laptop — but it is
one machine, overnight, not a cluster
for a month.

**Supervised fine-tuning (SFT).** All
five models were fine-tuned on the
reasoning examples of **Dolci 3 Think
SFT** — the same public dataset behind
Ai2's Olmo 3 reasoning models. The
2.7B reached **35% on AIME 2026**,
approaching the larger Qwen3.5 4B's
38.9%. One wrinkle worth quoting
because it is so typical of small-model
work: the 810M beat the 1.4B on several
maths benchmarks after SFT. Bigger is
usually better; it is not a law.

## What the hobbyist version looks like

You will not reproduce Ai2's RL runs
on a home machine this weekend, and
this guide will not pretend otherwise.
What *is* in reach, in ascending order
of ambition:

1. **SFT on a small model, on a rented
   or owned single GPU.** Fine-tuning
   the 275M–1.4B on a few thousand
   examples of the behaviour you want —
   a format, a domain's vocabulary, a
   narrow task — is the standard first
   training project, and Olmicro's
   published data and code make it an
   unusually well-lit one: the Dolci
   datasets Ai2 used are public, so
   your starting point can be *their*
   recipe, shrunk.
2. **Training from a checkpoint, not
   from scratch.** Because every
   intermediate checkpoint is published
   — including full optimiser state in
   Ai2's checkpoint buckets — you can
   resume or branch from a model partway
   through its education and ask what
   your change does from there.
   Researchers do this to isolate
   effects; hobbyists can do it to save
   electricity.
3. **Watching someone else's
   post-training, closely.** The
   cheapest education in this chapter
   costs no compute at all: Ai2
   published the before-and-after
   numbers, the data and the code. Read
   the RL experiment the way chapter 6
   reads checkpoints — as an instrument
   for understanding what the reward
   signal actually bought.

## Honest compute expectations

- **Inference is cheap; training is
  not.** Everything in chapters 3–7 ran
  on a CPU. Training even the 275M
  wants a GPU with real memory, and
  the 1.4B-and-up SFT runs want a
  modern one. Cloud GPU rental by the
  hour is the usual hobbyist answer;
  price it before you start, and set a
  budget alarm — a training run's
  natural unit is the overnight
  session, and it bills like one.
- **Your first run will fail on
  plumbing, not ideas.** Wrong data
  format, a learning rate that
  dissolves the model, an evaluation
  that measures the wrong thing. This
  is normal, and it is why the small
  sizes exist: fail at 275M, where an
  epoch is minutes, not at 2.7B.
- **A fine-tune is a new model, with
  new failure modes.** Evaluate it on
  inputs it did not train on, including
  the chapter 5 exercises, before you
  believe the improvement. Ai2's
  published evaluations are the model
  for this habit, not just the source
  of this chapter's numbers.

Check: the claims in this chapter are
Ai2's, from the release post and model
cards — the RL table, the seven-hour
figure, the Dolci 3 Think SFT result,
and the 810M-over-1.4B wrinkle are all
stated there in as many words. If you
read one primary source after this
guide, read those two documents and
the training section of the code
repository.
