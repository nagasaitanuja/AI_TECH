import json
from pathlib import Path

task2_root = Path(__file__).resolve().parent.parent.parent
brain_file = task2_root.parent / "task1-knowledge-brain" / "brain_data.json"

emails = json.loads((task2_root / "classified_emails.json").read_text(encoding="utf-8"))
brain = json.loads(brain_file.read_text(encoding="utf-8"))

# Look up facts from Task 1's Knowledge Brain for each email
for email in emails:
    q_words = set(email["body"].lower().replace("?", "").split())
    best_article = None
    best_score = 0

    for art in brain:
        art_text = (art["title"] + " " + art["text"]).lower()
        score = len(q_words & set(art_text.split()))
        if score > best_score:
            best_score = score
            best_article = art

    if best_score >= 2 and best_article:
        email["kb_answer"] = best_article["text"]
        email["kb_source"] = best_article["url"]
        email["kb_found"] = True
    else:
        email["kb_answer"] = ""
        email["kb_source"] = ""
        email["kb_found"] = False

(task2_root / "emails_with_facts.json").write_text(json.dumps(emails, indent=2), encoding="utf-8")
print("Task 2 Knowledge Client: Fetched facts from Task 1.")
