import json
from pathlib import Path

task2_root = Path(__file__).resolve().parent.parent.parent

# Sample incoming customer emails
emails = [
    {
        "subject": "Stripe setup help",
        "body": "How do I connect Stripe payments?",
        "human_sent": None,  # None = human sent AI draft without editing
    },
    {
        "subject": "Refund request",
        "body": "I want a refund and cancellation.",
        "human_sent": "Hi, I have canceled your plan and started your 5-day refund.",
    },
]

# Classify each email into a category ("the same kind")
for email in emails:
    full_text = (email["subject"] + " " + email["body"]).lower()
    if "refund" in full_text or "cancel" in full_text:
        email["kind"] = "refund"
    elif "quote" in full_text or "price" in full_text:
        email["kind"] = "quote"
    else:
        email["kind"] = "how_to"

(task2_root / "classified_emails.json").write_text(json.dumps(emails, indent=2), encoding="utf-8")
print(f"Task 2 Classifier: Classified {len(emails)} emails.")
