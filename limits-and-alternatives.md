# Limits and When to Pick Something Else

A plain list of what Olmicro does not
do, and — for each item — the tool that
does it instead. Most readers should
finish this chapter and go and download
an instruct model for most of their
purposes. That is the intended outcome.

## It is not an assistant

No Olmicro model follows instructions,
holds a conversation, remembers a
thread, or stops when it is done
(chapter 2, with transcripts). Few-shot
prompting (chapter 5) buys you a
pattern, not a colleague.

**Pick instead:** any current instruct
model in the same size class — the
"-Instruct" or "-it" releases from the
Qwen, Llama, Gemma or SmolLM families,
or Ai2's own Olmo 3 instruct models if
you want the same house. If you have
been reading the companion guides,
*Ollama for Mere Mortals* is the
getting-started path for exactly those.

## It has no safety tuning

Ai2 publishes safety evaluations of the
final models on a subset of the Olmo 3
safety suite, and says in the model
card, in as many words: "These are base
models with no safety tuning, so the
scores are a baseline for later safety
work rather than a sign that the models
are safe to deploy." The numbers bear
them out — on refusal-of-harmful-request
tests the suite scores between roughly
23 and 95 out of 100 depending on the
test and size, where a tuned assistant
is expected to sit near the top. A base
model will continue a harmful prompt as
happily as a harmless one, because
continuing is all it does.

**Pick instead:** for anything another
person will use — a family member, a
club, a customer — use a tuned instruct
model behind a real interface, and do
not put a raw base model in front of
the public. For your own scripting
(chapter 7), keep the model's inputs
and outputs inside your own files,
where its lack of judgement is your
problem and nobody else's.

## The benchmarks are the publisher's

The headline comparisons in chapter 1
were measured on OlmoBaseEval — Ai2's
own suite, run by Ai2, against models
Ai2 chose. Nothing about that is
improper, and Ai2 publishes the suite
and the results. But it is a home
fixture. Independent suites will rank
these models somewhat differently, and
the honest way to hold the numbers is
"competitive with its size class on
its maker's tests, strongest at reading
and question answering". Any claim
stronger than that — including any in
a headline you read elsewhere — is
running ahead of the evidence.

**Pick instead:** for a buying decision
between small models, run the chapter 6
probe habit on your own tasks: a dozen
questions you actually care about,
scored the same way against each
candidate, beats any leaderboard.

## The tooling is young

As of this guide's writing (release
week), the convenient local tools —
Ollama, llama.cpp, LM Studio — cannot
run Olmicro at all (chapter 3). You
are in Python, with remote code, on
the reference implementation. That will
likely change; check before you rely
on this chapter. If your project needs
a model served to other programs
today, in the GGUF ecosystem, with a
chat interface — that is a different
model's job description.

**Pick instead:** for GGUF-and-Ollama
workflows, any established instruct
family. Olmicro's niche — open
checkpoints, scriptable base behaviour,
long context per gigabyte — is real
but specific.

## Small is small

The largest Olmicro is 2.7 billion
parameters. It will write fluent text,
answer common questions well, and fail
— confidently, fluently — at hard
reasoning, rare facts, and anything
requiring knowledge after its training
data ends. The 275M fails at much more,
much sooner; this guide's transcripts
show it looping, drifting and
misclassifying, on the record. Nothing
in the suite's openness changes the
arithmetic of size.

**Pick instead:** for knowledge-heavy
or reasoning-heavy work, a larger
instruct model, locally if your
hardware allows, or a hosted service if
the question is worth money. Olmicro
is the right tool for learning how
models work, for narrow scripted jobs,
and for training experiments. It is
not a cheap substitute for a big
assistant, and pretending otherwise
wastes the one thing it is genuinely
best at: being examined.

Check: every claim in this chapter is
traceable — the safety wording is
quoted from the `allenai/olmicro-1.4b-base`
model card, the tooling state was
verified in chapter 3, and the
transcripts behind the capability
claims are in `olmicro-lab/transcripts/`.
