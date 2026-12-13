import json
from pathlib import Path

# Path to save our Knowledge Brain JSON file
brain_file = Path(__file__).resolve().parent.parent / "brain_data.json"

# Sample Help Center articles (simulates crawling sitemap.xml politely)
articles = [
    {
        "url": "https://support.brilliantdirectories.com/support/stripe-setup",
        "title": "How to Connect Stripe Payments",
        "text": "Go to Finance > Payment Settings, select Stripe, and paste your API keys.",
        "image_info": "",
    },
    {
        "url": "https://support.brilliantdirectories.com/support/zip-search",
        "title": "Enable Zip Code Radius Search",
        "text": "Go to Settings > General Settings > Search Settings and enable zip code radius.",
        "image_info": "",
    },
    {
        "url": "https://support.brilliantdirectories.com/support/refund-policy",
        "title": "Refund and Cancellation Policy",
        "text": "Refunds are processed within 5 business days after subscription cancellation.",
        "image_info": "",
    },
]

brain_file.write_text(json.dumps(articles, indent=2), encoding="utf-8")
print(f"Task 1 Ingestion: Saved {len(articles)} articles to {brain_file.name}")
