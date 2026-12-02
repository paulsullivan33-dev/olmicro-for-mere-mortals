# Glossary

The terms this guide uses, collected in
one place. Each is explained at first
use in its chapter; this is the quick
reference.

**Attention** — the mechanism in most
language models that lets every word
look back at every earlier word in the
prompt. Powerful, and the reason the KV
cache grows.

**Base model** — a language model
straight out of pretraining. It predicts
and continues text; it has not been
taught to follow instructions or hold a
conversation. All Olmicro models are
base models. (Chapter 2.)

**Checkpoint** — a snapshot of a model
partway through training: its weights
at a particular step. Olmicro publishes
1,707 of them. (Chapter 6.)

**Context** — the text the model is
working with right now: your prompt
plus everything generated so far,
measured in tokens. Olmicro's maximum
is 65,536 tokens.

**Few-shot prompting** — teaching a
model a task by showing it a handful of
worked examples in the prompt, then
giving it a real input in the same
format. (Chapter 5.)

**Gated DeltaNet** — the recurrent
layer type that makes up four fifths of
Olmicro. Instead of a growing cache, it
keeps a fixed-size summary of what it
has read.

**GGUF** — the model file format used
by llama.cpp, Ollama and LM Studio.
Olmicro has no GGUF builds yet.
(Chapter 3.)

**Greedy decoding** — always choosing
the model's most likely next token.
Predictable and reproducible; prone to
repetition loops.

**Hybrid architecture** — a model built
from more than one layer type. Olmicro
mixes recurrent Gated DeltaNet layers
with full attention layers, four to
one.

**Instruct model** — a base model that
has been post-trained to follow
instructions and act as an assistant.
Also called a chat model.

**KV cache** — the notebook an
attention layer keeps of what it has
already read, so it does not recompute
it for every new token. It grows with
context length — much more slowly in
Olmicro than in all-attention models.

**Log-likelihood** — how probable the
model finds a piece of text. Chapter 6
scores multiple-choice answers by
comparing the log-likelihood of each
option.

**Parameters** — the numbers that make
up a model; its size, roughly its
capacity. Olmicro's run from 275
million to 2.7 billion.

**Positional encoding** — an explicit
signal telling a model where each word
sits in the sequence. Olmicro uses
none; its recurrent layers process
words in order.

**Post-training** — teaching done after
pretraining: supervised fine-tuning,
reinforcement learning, safety tuning.
(Chapter 8.)

**Pretraining** — the long first phase
of training, in which a model learns
language and knowledge by predicting
text from a vast corpus.

**Recurrent layer** — a layer that
processes text in sequence, carrying a
state forward, rather than looking back
over the whole prompt at once.

**Reinforcement learning (RL)** — in
this guide, post-training that rewards
a model for outputs that score well
(correct maths answers, in Ai2's
experiment) and adjusts it toward
producing more of them.

**Supervised fine-tuning (SFT)** —
post-training on examples of desired
input→output behaviour, so the model
learns to produce outputs like the
examples.

**Temperature** — a sampling setting:
higher values make the model's choices
more random and varied, lower values
more conservative.

**Token** — the unit models read and
write: a word, part of a word, or a
piece of punctuation. Roughly, 1,000
tokens ≈ 750 words of English.

**trust_remote_code** — a Transformers
setting that lets a model repository's
own Python code run on your machine.
Olmicro requires it today; read the
code first. (Chapter 3.)

**Zero-shot** — asking for a task with
no examples in the prompt. Base models
are at their least reliable here.
(Chapter 5.)
