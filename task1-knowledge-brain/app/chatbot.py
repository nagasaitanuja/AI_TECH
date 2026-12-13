import json
from pathlib import Path

# Run ingestion and multimodal steps first so brain_data.json is ready
root_dir = Path(__file__).resolve().parent.parent
exec((root_dir / "ingestion" / "load_articles.py").read_text(encoding="utf-8"))
exec((root_dir / "multimodal" / "image_notes.py").read_text(encoding="utf-8"))

brain_file = root_dir / "brain_data.json"
brain = json.loads(brain_file.read_text(encoding="utf-8"))

test_questions = [
    "How do I connect Stripe payments?",
    "Can you build a rocket to Mars?",
]

for q in test_questions:
    q_words = set(q.lower().replace("?", "").split())
    best_article = None
    best_score = 0

    for art in brain:
        art_text = (art["title"] + " " + art["text"] + " " + art["image_info"]).lower()
        score = len(q_words & set(art_text.split()))
        if score > best_score:
            best_score = score
            best_article = art

    print(f"\nQuestion: {q}")
    if best_score < 2:
        print("Bot: I don't know this yet. Creating a task for a human expert...")
        brain.append({
            "url": "internal://expert-answer",
            "title": q,
            "text": "Expert Answer: We only provide directory software, not Mars rockets.",
            "image_info": "",
        })
        brain_file.write_text(json.dumps(brain, indent=2), encoding="utf-8")
        print("Expert answer saved into Knowledge Brain!")
    else:
        print(f"Bot: {best_article['text']}")
        print(f"Image Info: {best_article['image_info']}")
        print(f"Source: {best_article['url']}")
