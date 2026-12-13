import json
from pathlib import Path

task2_root = Path(__file__).resolve().parent.parent.parent
emails = json.loads((task2_root / "emails_with_facts.json").read_text(encoding="utf-8"))

# Draft a reply in the company's voice using facts from Task 1
for email in emails:
    if email["kb_found"]:
        email["ai_draft"] = f"Hi,\n{email['kb_answer']}\nSource: {email['kb_source']}\nBest, Support"
    else:
        email["ai_draft"] = "I am not sure yet. Passing this to a human expert."

(task2_root / "drafted_emails.json").write_text(json.dumps(emails, indent=2), encoding="utf-8")
print("Task 2 Drafting: Created AI drafts for all emails.")
