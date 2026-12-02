"""t04 - the checkpoint ladder probe.

Scores 12 multiple-choice questions against several checkpoints of
Olmicro 275M by log-likelihood: for each option, how probable does the
model find the answer, given the question? The option it rates most
probable is its answer. Four options per question, so guessing
scores 25%.
"""
import sys
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

QUESTIONS = [
    ("What is the capital of France?", ["London", "Paris", "Berlin", "Madrid"], 1),
    ("What is the capital of Japan?", ["Seoul", "Beijing", "Tokyo", "Bangkok"], 2),
    ("Which planet is known as the Red Planet?", ["Venus", "Mars", "Jupiter", "Saturn"], 1),
    ("What is the chemical symbol for water?", ["CO2", "O2", "H2O", "NaCl"], 2),
    ("How many legs does a spider have?", ["six", "eight", "ten", "four"], 1),
    ("Which animal is a mammal?", ["shark", "dolphin", "octopus", "penguin"], 1),
    ("What is 7 + 8?", ["13", "14", "15", "16"], 2),
    ("What is 6 x 3?", ["16", "18", "21", "24"], 1),
    ("Which of these is a fruit?", ["carrot", "potato", "apple", "onion"], 2),
    ("What colour do you get by mixing blue and yellow paint?", ["purple", "green", "orange", "brown"], 1),
    ("In which continent is Egypt?", ["Asia", "Europe", "Africa", "South America"], 2),
    ("How many minutes are there in two hours?", ["60", "90", "120", "240"], 2),
]


def score(model, tok, question, option):
    prompt = f"Question: {question}\nAnswer:"
    full = f"{prompt} {option}"
    p_ids = tok(prompt, return_tensors="pt")["input_ids"]
    f_ids = tok(full, return_tensors="pt")["input_ids"]
    with torch.no_grad():
        logits = model(f_ids).logits
    logp = torch.log_softmax(logits[0, :-1], dim=-1)
    targets = f_ids[0, 1:]
    token_logp = logp.gather(1, targets.unsqueeze(1)).squeeze(1)
    return token_logp[p_ids.shape[1] - 1:].sum().item()


def probe(path, label):
    tok = AutoTokenizer.from_pretrained(path, trust_remote_code=True)
    model = AutoModelForCausalLM.from_pretrained(
        path, trust_remote_code=True, dtype=torch.bfloat16
    )
    model.eval()
    right = 0
    for q, opts, want in QUESTIONS:
        scores = [score(model, tok, q, o) for o in opts]
        if max(range(4), key=lambda i: scores[i]) == want:
            right += 1
    inputs = tok("The capital of France is", return_tensors="pt")
    with torch.no_grad():
        out = model.generate(**inputs, max_new_tokens=15, do_sample=False,
                             pad_token_id=tok.pad_token_id)
    sample = tok.decode(out[0], skip_special_tokens=True).replace("\n", " ")
    print(f"{label}: {right}/{len(QUESTIONS)} correct "
          f"({100 * right / len(QUESTIONS):.0f}%, chance is 25%)")
    print(f"   sample completion: {sample!r}")
    del model


if __name__ == "__main__":
    probe(sys.argv[1], sys.argv[2])
