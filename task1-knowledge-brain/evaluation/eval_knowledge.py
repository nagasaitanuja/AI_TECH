import json
from pathlib import Path

brain_file = Path(__file__).resolve().parent.parent / "brain_data.json"
brain = json.loads(brain_file.read_text(encoding="utf-8"))

# Evaluate known question
q = "How do I connect Stripe payments?"
q_words = set(q.lower().replace("?", "").split())
best_score = 0
for art in brain:
    score = len(q_words & set((art["title"] + " " + art["text"]).lower().split()))
    if score > best_score:
        best_score = score

print(f"Eval Known Question Score: {best_score} (Pass={best_score >= 2})")
