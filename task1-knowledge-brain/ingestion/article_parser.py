"""
Task 1: Article Parser
Extracts metadata, titles, categories, folders, content, and screenshot references from Brilliant Directories articles.
"""

import re

def parse_slug_metadata(url):
    """
    Extracts article ID and human-readable title from Brilliant Directories URLs.
    Example: .../solutions/articles/5000673830-finance-payment-settings-setting-up-a-payment-gateway
    """
    slug = url.split("/articles/")[-1].rstrip("/")
    if "-" in slug:
        article_id, title_slug = slug.split("-", 1)
        clean_title = title_slug.replace("-", " ").strip().title()
    else:
        article_id = slug
        clean_title = slug.replace("-", " ").strip().title()
    
    # Infer category from title keywords
    category = "General"
    title_lower = clean_title.lower()
    if any(k in title_lower for k in ["payment", "stripe", "paypal", "invoice", "finance"]):
        category = "Finance"
    elif any(k in title_lower for k in ["member", "cancellation", "refund", "subscription"]):
        category = "Members & Billing"
    elif any(k in title_lower for k in ["seo", "domain", "settings", "google", "maps"]):
        category = "Settings"
    elif any(k in title_lower for k in ["email", "newsletter"]):
        category = "Email Marketing"

    return {
        "id": f"art-{article_id}",
        "title": clean_title,
        "category": category,
        "url": url
    }

def clean_html_content(raw_html):
    """Simple regex HTML stripper to extract clean text without external dependencies."""
    if not raw_html:
        return ""
    text = re.sub(r"<script.*?</script>", "", raw_html, flags=re.DOTALL)
    text = re.sub(r"<style.*?</style>", "", text, flags=re.DOTALL)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def extract_images_from_html(raw_html, article_url):
    """Finds image tags and alt text from article HTML."""
    if not raw_html:
        return []
    
    images = []
    matches = re.findall(r'<img[^>]+src=["\']([^"\']+)["\'][^>]*alt=["\']([^"\']*)["\']', raw_html, flags=re.IGNORECASE)
    for src, alt in matches:
        images.append({
            "image_url": src,
            "caption": alt if alt else f"Screenshot for article {article_url}",
            "article_url": article_url
        })
    return images
