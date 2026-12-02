# Writing Criteria

Every guide in this repo is written to the same
standard. If you're adding or editing a guide —
human or AI — hold it to these.

1. **Plain words, real ideas.** Simple language,
   never dumbed-down concepts. Explain jargon on
   first use; collect terms in the glossary.
2. **No hype.** No marketing adjectives, no
   "revolutionary," no promises about what
   something will do for the reader.
3. **Honest about limits.** Say what the thing
   *can't* do. State uncertainty instead of
   smoothing it over. Validation notes include
   what remains unverified.
4. **No invented numbers.** Benchmarks, defaults,
   and specs are either measured or qualified with
   "depends on your setup." If it wasn't tested,
   say so.
5. **Checkable.** Commands are meant to be run,
   with "Check:" blocks showing what success looks
   like. Sources are linked, not asserted.
6. **Respect the reader's setup.** Call out
   Windows/Mac/Linux differences. Don't assume a
   GPU, a budget, or prior experience.
7. **Safety isn't skipped.** Real risks get
   stated plainly, not buried.
8. **Scoped.** Each guide says what it covers and
   points elsewhere for the rest. No guide
   pretends to be the whole subject.
9. **Structure over prose.** Tables, before/after
   examples, symptom → fix. Scannable beats essay.

## Verification notes for this guide

Built and verified 2026-11-30 / 2026-12-01 —
release day and the day after — against
**Olmicro 275M** (`allenai/olmicro-275m-base`)
running under **torch 2.11.0 (CPU build)** and
**transformers 5.15.1**, the versions Ai2's
model card specifies, on a shared 4-CPU,
7 GiB sandbox machine running Ubuntu 24.04
with no GPU. Every inference number in this
guide is CPU inference on a contended box,
and the chapters say so where the numbers
appear.

**Primary sources read, not remembered:**
Ai2's release post "Introducing Olmicro"
(Hugging Face blog, 2026-11-30); the
`allenai/olmicro-1.4b-base` model card in
full (architecture and size tables, the
usage snippet and its pinned versions, the
checkpoint-branch scheme, the safety
section and its wording, quoted in chapter
9); the `allenai/olmicro-275m-base`
repository file list and branch list via
the Hugging Face API (213 branches: 163
stage 1, 39 stage 2, 10 stage 3, plus
`main`); the 1.4B `config.json`
(`model_type: olmicro`, custom code via
`auto_map`, 64K context); llama.cpp's
source tree on the verification date (its
`src/models/` and `conversion/` listings
contain no Olmicro entry, though the
GATED_DELTA_NET operator and other hybrid
models — Qwen3-Next, Falcon-H1 — are
present); and Ollama's library (no
`olmicro` page; HTTP 404).

**The sandbox, declared.** The lab
machine's egress proxy breaks the
`httpx` downloader inside Transformers
(an invalid-port error parsing the proxy
configuration), so all model files were
downloaded with `curl` from the
repositories' `resolve` URLs and loaded
from local folders — chapter 3 teaches
that fallback as a general technique.
Four parallel checkpoint downloads
through the proxy throttled to a crawl
and were replaced by sequential resumed
downloads; every file's size was checked
byte-for-byte against the finished
model's (551,009,096 bytes) before use.
The downloaded model files (about
2.8 GB) were deleted after the lab ran;
the scripts in `olmicro-lab/` re-fetch
everything they need.

**Ran for real** (transcripts in
`olmicro-lab/transcripts/`):

- t01 — first load of the 275M from its
  local folder: loaded in about 2.5 s,
  275.5M parameters confirmed; three raw
  completions at greedy decoding, 25
  tokens each in 5–8 s (about 3–5
  tokens/s under contention). One
  completion drifted into a
  fill-in-the-blank quiz format — kept,
  and used as chapter 4's central
  example.
- t02 — the "chat" experiments of
  chapter 2: a bare question (correct
  answer, then a repetition loop), and
  a two-line User/Assistant prompt that
  the model continued into a full
  invented dialogue, writing both
  sides, all capitals correct.
- t03 — few-shot exercises of chapter
  5: Q&A (answered "Au" — correct),
  date extraction (correct), headline
  classification (followed the format,
  answered wrongly — kept and analysed,
  not fixed up), and the zero-shot
  control (drifted into an invented
  news-record format).
- t04 — the checkpoint ladder of
  chapter 6: a 12-question
  log-likelihood probe scored against
  stage-1 steps 1,000 / 8,000 / 32,000
  / 128,000 and the finished model:
  6, 7, 8, 6 and 11 of 12. The
  non-monotonic middle is reported as
  measured and discussed as a
  measurement-resolution lesson, not
  smoothed into a rising line.

**Documented only, and labelled as
such in the chapters:** everything
about the 450M, 810M, 1.4B and 2.7B
beyond their published specifications
(the lab ran the 275M only, to keep
downloads modest); the 64K-context
memory figures (Ai2's published
estimates, cross-checked against the
model card's per-token KV cache
numbers, which agree — not measured on
the lab machine); vLLM serving via
Ai2's plugin (chapter 3; the lab has
no GPU); GPU inference and the
flash-linear-attention fast path (the
lab ran the PyTorch fallback
throughout, and the model's notice
saying so appears in its logs);
Windows and macOS specifics of the
Python install; and the whole of
chapter 8 — Ai2's RL and SFT results,
their compute figures and the Dolci 3
Think SFT outcome are quoted from the
release post and model cards, and no
training was run for this guide.

**Errors and oddities hit for real:**
the `httpx` proxy failure above; the
throttled parallel downloads above;
and, in the first ladder attempt, a
probe run against a truncated
checkpoint file, which failed with a
safetensors "incomplete metadata"
error — the reason every download in
this lab was size-verified before the
rerun.

**Fixtures:** every prompt, question
and example in the lab is small and
generic — capital cities, tea-making,
a council library headline, a village
fête that does not exist — written for
any reader to reproduce. Nothing in
the lab is modelled on any real
person, organisation or event.
