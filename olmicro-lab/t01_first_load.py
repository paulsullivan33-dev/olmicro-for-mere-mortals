"""t01 - first load and raw completions, Olmicro 275M on CPU."""
import time
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

REPO = "models/olmicro-275m-base"  # allenai/olmicro-275m-base, downloaded with curl

t0 = time.time()
tok = AutoTokenizer.from_pretrained(REPO, trust_remote_code=True)
model = AutoModelForCausalLM.from_pretrained(
    REPO, trust_remote_code=True, dtype=torch.bfloat16
)
model.eval()
print(f"loaded {REPO} in {time.time() - t0:.1f}s on CPU, dtype=bfloat16")
print(f"parameters: {sum(p.numel() for p in model.parameters()) / 1e6:.1f}M")

PROMPTS = [
    "The capital of France is",
    "Water is made of hydrogen and",
    "To make a cup of tea, first boil the",
]

for prompt in PROMPTS:
    inputs = tok(prompt, return_tensors="pt")
    t1 = time.time()
    with torch.no_grad():
        out = model.generate(
            **inputs, max_new_tokens=25, do_sample=False,
            pad_token_id=tok.pad_token_id,
        )
    dt = time.time() - t1
    text = tok.decode(out[0], skip_special_tokens=True)
    print(f"\n--- prompt: {prompt!r}  ({dt:.1f}s for 25 tokens)")
    print(text)
