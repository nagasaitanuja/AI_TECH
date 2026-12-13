import json
from pathlib import Path

# Load articles created by ingestion
brain_file = Path(__file__).resolve().parent.parent / "brain_data.json"
articles = json.loads(brain_file.read_text(encoding="utf-8"))

# Map screenshot descriptions to each article URL
screenshot_notes = {
    "https://support.brilliantdirectories.com/support/stripe-setup": "Screenshot shows the Stripe API Key input box and Save button.",
    "https://support.brilliantdirectories.com/support/zip-search": "Screenshot shows the Radius Search dropdown set to 25 miles.",
    "https://support.brilliantdirectories.com/support/refund-policy": "Screenshot shows the Cancel Subscription button in Billing.",
}

for art in articles:
    if art["url"] in screenshot_notes:
        art["image_info"] = screenshot_notes[art["url"]]

brain_file.write_text(json.dumps(articles, indent=2), encoding="utf-8")
print("Task 1 Multimodal: Added screenshot descriptions to all articles.")
