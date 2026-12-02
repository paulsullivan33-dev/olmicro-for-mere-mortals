"""t02 - what happens when you 'chat' with a base model."""
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

tok = AutoTokenizer.from_pretrained("models/olmicro-275m-base", trust_remote_code=True)
model = AutoModelForCausalLM.from_pretrained(
    "models/olmicro-275m-base", trust_remote_code=True, dtype=torch.bfloat16
)
model.eval()


def complete(prompt, n=60):
    inputs = tok(prompt, return_tensors="pt")
    with torch.no_grad():
        out = model.generate(
            **inputs, max_new_tokens=n, do_sample=False,
            pad_token_id=tok.pad_token_id,
        )
    return tok.decode(out[0], skip_special_tokens=True)


print("=== 1. A bare question, no framing ===")
print(complete("What is the capital of France?"))

print("\n=== 2. A chat transcript, the way chat apps format it ===")
chat = """User: What is the capital of France?
Assistant:"""
print(complete(chat))

print("\n=== 3. The same, left running longer ===")
print(complete(chat, n=120))
