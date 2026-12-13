import json
from pathlib import Path

# Load Knowledge Brain
brain_file = Path(__file__).resolve().parent.parent / "brain_data.json"
brain = json.loads(brain_file.read_text(encoding="utf-8"))

question = "How do I connect Stripe payments?"
q_words = set(question.lower().replace("?", "").split())

best_article = None
best_score = 0

# Search by counting overlapping words
for art in brain:
    art_text = (art["title"] + " " + art["text"] + " " + art["image_info"]).lower()
    score = len(q_words & set(art_text.split()))
    if score > best_score:
        best_score = score
        best_article = art

print("Query:", question)
if best_score >= 2 and best_article:
    print("Match:", best_article["title"])
    print("Answer:", best_article["text"])
else:
    print("No good match found.")
