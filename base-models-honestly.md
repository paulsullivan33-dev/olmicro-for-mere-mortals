# Base Models, Honestly

Everything in this guide follows from
one distinction, so it gets a chapter of
its own.

A **base model** is a language model
straight out of pretraining: it has read
enormous amounts of text and learned to
predict what comes next. An **instruct
model** (or "chat model") is a base
model that has been through
**post-training** — extra teaching that
shows it thousands of examples of
questions being answered, instructions
being followed, and requests being
politely refused. Nearly every model you
have ever talked to is an instruct
model. Every Olmicro model is a base
model. The difference is not capability.
It is manners.

## What a base model actually does

A base model has exactly one skill: given
some text, continue it plausibly. It has
no idea it is in a conversation. It has
no concept of "your turn" and "my turn".
It does not know it should stop when the
answer is finished. It is a very
well-read autocomplete.

This is not a metaphor the lab invented.
Here is the lab's Olmicro 275M, given a
bare question with no framing at all
(transcript t02):

```
What is the capital of France? The capital of France is Paris.
Paris is the capital of France and the largest city in France.
Paris is the capital of France and the largest city in France.
Paris is the capital of France and the largest city in France.
```

The knowledge is there — the answer is
correct in the first sentence. Then,
having no reason to stop and no idea a
question was even asked, it keeps
predicting plausible next sentences
until it runs out of road, and falls
into repeating itself. That looping is
typical of small base models left
running.

Now the same model, handed a conversation
in the format chat programs use
(transcript t02 again):

```
User: What is the capital of France?
Assistant: The capital of France is Paris.
User: What is the capital of Germany?
Assistant: The capital of Germany is Berlin.
User: What is the capital of Italy?
Assistant: The capital of Italy is Rome.
User: What is the capital of Spain?
Assistant: The capital of Spain is Madrid.
User: What is the capital of Canada?
Assistant: The capital of Canada is Ottawa.
```

Read it carefully: **the lab only wrote
the first two lines.** The model wrote
the rest — both sides of it. It
recognised the pattern of a Q&A
transcript (it read millions of them in
training), answered correctly, and then,
because a transcript is text and text
continues, it invented the user's next
question and answered that too. Every
answer is right. There is no point at
which it would hand control back to
you, because "handing back" is not a
thing text does.

## Why this is sometimes a feature

Strip away the chat framing and the
base model's single skill — *continue
this text plausibly* — is exactly what
several useful jobs need:

- **Drafting.** Give it the first
  paragraph of something in the style
  you want, and it continues in that
  style. It is imitating the document,
  which is what you asked for.
- **Transformation.** Show it examples
  of text being rewritten, summarised
  or reformatted, and it continues the
  pattern on your new input (chapter 5).
- **Working inside a program.** A
  script does not need conversation
  manners. It needs predictable
  continuation of a pattern it controls,
  with a stop condition it enforces
  itself (chapter 7).
- **Being studied.** A base model is
  the raw material of the field: what
  pretraining alone produces, before
  anyone teaches it to perform. If you
  want to understand what post-training
  adds, you start here (chapters 6
  and 8).

## Why it is sometimes a dealbreaker

- **You cannot just ask it things.**
  There is no instruction following to
  rely on — only pattern matching you
  set up yourself (chapter 5 shows how
  far that goes, and where it breaks).
- **It will not refuse, warn or
  hesitate.** Nothing in pretraining
  taught it to. Ai2's own model card
  says it plainly: these are "base
  models with no safety tuning", and
  their published safety scores are "a
  baseline for later safety work rather
  than a sign that the models are safe
  to deploy". Chapter 9 quotes the
  numbers.
- **It does not know when to stop.**
  Every tool in this guide either sets
  a token limit or watches for a stop
  pattern. An instruct model that ends
  its turn is performing a trained
  behaviour a base model never learned.
- **It makes things up in the same
  voice as facts.** So do instruct
  models — but instruct models were at
  least trained on examples of
  well-formed answers. A base model is
  continuing *some* document, and if the
  document it is imitating is a forum
  thread or a work of fiction, the
  answer will fit that instead.

## The one-sentence version

An instruct model is a base model that
has been taught to act like an
assistant. Olmicro is the part before
the acting lessons — which makes it
worse at conversation and better at
being examined, scripted and taught
yourself.

Check: run the two prompts in this
chapter against any base model —
Pythia, an older Llama base release, or
Olmicro itself (chapter 4 shows how) —
and you will see the same two
behaviours: the loop, and the invented
dialogue. They are not bugs in Olmicro.
They are what "base model" means.
