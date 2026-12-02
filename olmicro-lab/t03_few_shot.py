"""t03 - few-shot prompting: teach the task with examples, stop on the pattern."""
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

tok = AutoTokenizer.from_pretrained("models/olmicro-275m-base", trust_remote_code=True)
model = AutoModelForCausalLM.from_pretrained(
    "models/olmicro-275m-base", trust_remote_code=True, dtype=torch.bfloat16
)
model.eval()


def complete(prompt, n=40, stop=None):
    inputs = tok(prompt, return_tensors="pt")
    with torch.no_grad():
        out = model.generate(
            **inputs, max_new_tokens=n, do_sample=False,
            pad_token_id=tok.pad_token_id,
        )
    text = tok.decode(out[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True)
    if stop:
        text = text.split(stop)[0]
    return text.strip()


print("=== 1. Question answering, taught by three examples ===")
qa = """Q: What is the capital of Japan?
A: Tokyo
Q: What is the largest planet in our solar system?
A: Jupiter
Q: Who wrote the play Romeo and Juliet?
A: William Shakespeare
Q: What is the chemical symbol for gold?
A:"""
print("answer:", complete(qa, stop="\n"))

print("\n=== 2. Extraction: pull the date out of a sentence ===")
ex = """Sentence: The meeting was moved to Friday 12 June after the hall flooded.
Date: Friday 12 June
Sentence: She started the job on 3 March 2019 and never looked back.
Date: 3 March 2019
Sentence: The parcel, posted on 28 October, arrived a week late.
Date:"""
print("extracted:", complete(ex, stop="\n"))

print("\n=== 3. Classification: topic of a headline ===")
cl = """Headline: Local side wins derby with late penalty
Topic: sport
Headline: Central bank holds interest rates steady
Topic: money
Headline: New telescope captures sharpest image of nebula
Topic: science
Headline: Council approves funding for library repairs
Topic:"""
print("classified as:", complete(cl, stop="\n"))

print("\n=== 4. The same classification with NO examples (zero-shot) ===")
bare = "Headline: Council approves funding for library repairs\nTopic:"
print("raw continuation:", repr(complete(bare, n=25)))
