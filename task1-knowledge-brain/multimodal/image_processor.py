"""
Task 1: Multimodal Image Understanding
Processes screenshots found in articles and extracts context for RAG answering.
"""

def process_screenshot_metadata(image_url, caption="", article_id="", context_text=""):
    """
    Creates an enriched multimodal image record.
    In production, a Vision LLM (like Gemini Vision) analyzes the screenshot.
    """
    # Extract key visual elements from caption or URL
    visual_tags = []
    desc_lower = (caption + " " + image_url).lower()
    
    if "settings" in desc_lower or "admin" in desc_lower:
        visual_tags.append("admin_ui")
    if "button" in desc_lower or "modal" in desc_lower:
        visual_tags.append("action_control")
    if "input" in desc_lower or "key" in desc_lower:
        visual_tags.append("credential_field")
    if "toggle" in desc_lower or "switch" in desc_lower:
        visual_tags.append("feature_toggle")

    return {
        "image_url": image_url,
        "article_id": article_id,
        "caption": caption or "Screenshot of product interface",
        "visual_tags": visual_tags,
        "context_snippet": context_text[:120] if context_text else ""
    }

def format_image_citation(screenshot_entry):
    """Formats screenshot information for user-facing responses."""
    if not screenshot_entry:
        return ""
    caption = screenshot_entry.get("caption", "Product screenshot")
    url = screenshot_entry.get("image_url", "")
    return f"[Referenced UI Screenshot: {caption} ({url})]"
