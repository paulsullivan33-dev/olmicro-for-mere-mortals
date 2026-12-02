# The Checkpoint Ladder

Every other model family hands you a
finished model. Olmicro hands you the
finished model plus 1,707 snapshots of
it *becoming* one — **checkpoints**,
saved every 1,000 training steps across
all five sizes. This chapter does the
thing those snapshots exist for: it
puts the same questions to the same
model at five stages of its own
childhood, and watches what grows.

Nothing else in this guide — arguably
nothing else in the current model
landscape, at this size — lets a
hobbyist run this experiment on a
kitchen-table machine. It is also an
experiment with honest rough edges,
and the rough edges are reported with
the results.

## How the checkpoints are published

Each model's Hugging Face repository
holds its checkpoints as **branches**.
The finished model is `main`. The
branches are named by stage and step:

```
stage1-step0001000    stage1-step0032000    stage2-step0011000
stage1-step0008000    stage1-step0128000    stage3-step0005000
```

Stage 1 is pretraining, stage 2
mid-training, stage 3 long-context
extension. To load one instead of the
finished model, pass its name as the
`revision` when you load — or download
the branch's files, as the lab did
(chapter 3 explains why). The 275M has
213 branches; the 1.4B has 327
checkpoints. Across the suite: 1,707.

## The probe

Asking a base model questions by
generating answers is a poor instrument
at small sizes — chapter 2 showed it
looping and chapter 4 showed it
drifting into quiz formats. So the
probe does not ask the model to speak.
It uses **log-likelihood** scoring:

1. Take a multiple-choice question
   with four options.
2. For each option, measure how
   probable the model finds the text
   `Question: ... Answer: <option>`.
3. The option it finds most probable
   is its answer. Score it right or
   wrong.

Four options means guessing scores
25%. The probe is twelve questions —
capitals, simple science, two pieces
of primary-school arithmetic, colours,
animals — all things an educated adult
finds trivial and a newborn model
finds impossible. The full script is
`olmicro-lab/t04_probe.py`; the design
is deliberately small enough to read
in one sitting and cheap enough to run
on a CPU (the whole ladder took the
lab about three minutes of scoring,
plus downloads).

The ladder the lab climbed, on the
275M: stage 1 at steps 1,000, 8,000,
32,000 and 128,000 (of 161,186), then
the finished model — `main`, after all
three stages.

## The results

Transcript t04, greedy, exactly as run:

| Checkpoint | Score | Sample completion of "The capital of France is" |
|---|---|---|
| step 1,000 | 6/12 (50%) | "…the capital of the French Republic, and the capital of the French Republic is…" |
| step 8,000 | 7/12 (58%) | "…the capital of France. The capital of France is the capital of France." |
| step 32,000 | 8/12 (67%) | "…the capital of the United Kingdom. The capital of the United Kingdom is the…" |
| step 128,000 | 6/12 (50%) | "…the city of Paris, which is the largest city in the world." |
| final (all 3 stages) | 11/12 (92%) | "…the city of ___, which is located in the ___ region of France. A. Paris…" |

Read it in two passes.

**First pass: the large shape is
real.** A model 1,000 steps into
training — hours old, in its own
terms — already scores double the
guessing rate, and the finished model
scores 92%. Basic factual association
arrives *early*: the toddler knows
things. And the completions show the
other half of growing up. At step
1,000 the model has grammar before
facts — a perfectly formed sentence
that refers only to itself. At 32,000
it is fluent and confidently wrong.
At 128,000 it has the right fact and
decorates it with a wrong flourish
(Paris is not the largest city in the
world). The finished model knows the
answer and hides it inside a quiz
worksheet (chapter 4's lesson again:
it imitates documents). Knowledge and
presentation grow on different clocks.

**Second pass: the middle wobbles,
and that is the honest part.** Step
128,000 scores *below* step 32,000 —
6 against 8. Did the model unlearn
capitals between those steps? Almost
certainly not in any way this probe
can prove. Twelve questions is a tiny
sample: one question is worth eight
percentage points, and a wobble of two
questions is well inside what chance
does to a measurement this small. The
probe resolves the journey's start and
end clearly; it cannot resolve the
middle, and a chapter that pretended
otherwise would be teaching you to
over-read instruments — the exact
habit this experiment is supposed to
cure.

## How to read a ladder of your own

- **Size the probe to the claim.** A
  dozen questions can show "it learned
  a lot". To claim "this capability
  arrived between step 40,000 and
  60,000", you need ten times the
  questions, ideally a published test
  set — Ai2's own evaluations of these
  checkpoints exist, in their
  evaluations bucket, for exactly this
  reason.
- **Climb in log steps.** Training
  progress is fast early and slow
  late. Steps 1k, 8k, 32k, 128k told
  the lab more than 100k, 110k, 120k,
  130k would have, for the same
  downloads.
- **Read completions alongside
  scores.** The number said "50%" at
  step 128,000; the sentence said "it
  knows Paris now". Both were true,
  and the second was the more
  informative.
- **Expect emergence to look like a
  staircase in aggregate and a
  scribble up close.** Ai2's scaling
  result makes the same point at
  suite level: a trend fitted to the
  four smaller models predicted the
  2.7B's score within 0.3 points —
  smooth in the large, noisy in the
  small. Your ladder will look like
  theirs if you measure coarsely, and
  like the lab's if you measure
  finely. Both pictures are the same
  process.

Check: `olmicro-lab/t04_probe.py`
reproduces the table — run it against
any branch name in the 275M repository.
Change the question set to twelve
questions *you* care about, and you
have the beginnings of the personal
benchmark chapter 9 recommends over
any leaderboard.
