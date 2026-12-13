"""
AI Tech Consultant - run.py
Connects Task 1 (Knowledge Brain), Task 2 (Inbox Agent), and Task 3 (Meeting to SOW) together.

Usage:
    python run.py                     # Runs all 3 tasks together in one command
    python run.py "your question"     # Answers a specific question
"""

import urllib.request
import xml.etree.ElementTree as ET
import sys

# =====================================================================
# TASK 1: THE KNOWLEDGE BRAIN (Loads Brilliant Directories Sitemap)
# =====================================================================
SITEMAP_URL = "https://support.brilliantdirectories.com/support/sitemap.xml"

articles_database = [
    {
        "title": "Finance Payment Settings Setting Up A Payment Gateway",
        "url": "https://support.brilliantdirectories.com/support/solutions/articles/5000673830-finance-payment-settings-setting-up-a-payment-gateway",
        "keywords": ["payment", "gateway", "stripe", "finance", "billing"]
    },
    {
        "title": "How Refunds Work",
        "url": "https://support.brilliantdirectories.com/support/solutions/articles/5000674165-how-refunds-work",
        "keywords": ["refund", "refunds", "cancel", "cancellation", "member"]
    },
    {
        "title": "Is There A Cancellation Fee To Close My Online Directory",
        "url": "https://support.brilliantdirectories.com/support/solutions/articles/5000682637-is-there-a-cancellation-fee-to-close-my-online-directory-",
        "keywords": ["cancellation", "fee", "cancel", "close", "directory"]
    },
    {
        "title": "Google Maps Api Features Functions And Key Considerations",
        "url": "https://support.brilliantdirectories.com/support/solutions/articles/5000682639-google-maps-api-features-functions-and-key-considerations",
        "keywords": ["google", "maps", "radius", "search", "location"]
    }
]

def load_sitemap():
    """Tries to read live articles from the Brilliant Directories sitemap."""
    global articles_database
    try:
        req = urllib.request.Request(SITEMAP_URL, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=3) as response:
            root = ET.fromstring(response.read())
            live_articles = []
            for elem in root.iter():
                if elem.tag.endswith("loc") and elem.text and "/articles/" in elem.text:
                    url = elem.text.strip()
                    slug = url.split("/articles/")[-1]
                    parts = slug.split("-", 1)
                    title = parts[1].replace("-", " ").title() if len(parts) > 1 else slug
                    live_articles.append({
                        "title": title,
                        "url": url,
                        "keywords": [w.lower() for w in title.split() if len(w) > 3]
                    })
            if live_articles:
                articles_database = live_articles
    except Exception:
        pass

def ask_knowledge_brain(question):
    """Searches memory for an answer with exact source URL."""
    q_words = [w.lower() for w in question.split() if len(w) > 3]
    best_match = None
    best_score = 0
    
    for article in articles_database:
        score = sum(1 for w in q_words if w in article["keywords"])
        if score > best_score:
            best_score = score
            best_match = article
            
    if best_match and best_score > 0:
        return (
            f"ANSWER: Found in Brilliant Directories: '{best_match['title']}'\n"
            f"SOURCE: {best_match['url']}"
        )
    return "ANSWER: I do not know this yet. Escalated to a human expert."


# =====================================================================
# TASK 2: THE INBOX AGENT (Connected to Task 1)
# =====================================================================
consecutive_approvals = 0
autopilot_active = False

def draft_email_reply(email_text):
    """CONNECTS TO TASK 1: Uses Knowledge Brain to write email draft."""
    brain_result = ask_knowledge_brain(email_text)
    
    draft = (
        f"Hi,\n\n"
        f"Thank you for contacting support.\n\n"
        f"{brain_result}\n\n"
        f"Best regards,\nSupport Team"
    )
    return draft

def review_draft(was_edited):
    """20 unedited approvals in a row unlocks Autopilot."""
    global consecutive_approvals, autopilot_active
    if not was_edited:
        consecutive_approvals += 1
        if consecutive_approvals >= 20:
            autopilot_active = True
    else:
        consecutive_approvals = 0


# =====================================================================
# TASK 3: MEETING TO SCOPE OF WORK (Connected to Task 1)
# =====================================================================
def create_sow(meeting_request):
    """
    CONNECTS TO TASK 1: Checks Knowledge Brain to see if a product setting
    already solves the client's request ($100 / 1 hr) vs custom code ($1,200 / 12 hrs).
    """
    req_lower = meeting_request.lower()
    
    # Custom development requests that cannot be solved by native toggles
    if any(k in req_lower for k in ["mobile app", "native app", "ios", "android", "voice agent"]):
        task_type = "Custom Developer Code"
        hours = 12
        cost = 1200
    else:
        brain_result = ask_knowledge_brain(meeting_request)
        if "Found in Brilliant Directories" in brain_result:
            task_type = "Built-in Setting (No Custom Code Needed!)"
            hours = 1
            cost = 100
        else:
            task_type = "Custom Developer Code"
            hours = 12
            cost = 1200
        
    return (
        f"REQUIREMENT: {meeting_request}\n"
        f"TYPE: {task_type}\n"
        f"ESTIMATED HOURS: {hours} hr(s)\n"
        f"ESTIMATED COST: ${cost}"
    )


# =====================================================================
# RUNNER: RUNS ALL 3 TASKS TOGETHER
# =====================================================================
def main():
    # 1. Initialize Knowledge Brain
    load_sitemap()

    # 2. Check if a single question was passed as an argument
    if len(sys.argv) > 1:
        user_text = " ".join(sys.argv[1:]).strip()
        text_lower = user_text.lower()
        if "we need" in text_lower or "want to" in text_lower:
            print(create_sow(user_text))
        elif "dear" in text_lower or "hello" in text_lower:
            print(draft_email_reply(user_text))
        else:
            print(ask_knowledge_brain(user_text))
        return

    # 3. Runs all 3 tasks in one clean output
    print("========================================")
    print("TASK 1: KNOWLEDGE BRAIN")
    print("========================================")
    print("Question: How do refunds work?")
    print(ask_knowledge_brain("How do refunds work?"))
    print()

    print("========================================")
    print("TASK 2: INBOX AGENT (Connected to Task 1)")
    print("========================================")
    customer_email = "Hello, how do I setup Stripe payment gateway?"
    print(draft_email_reply(customer_email))
    
    # Simulate 20 unedited approvals
    for _ in range(20):
        review_draft(was_edited=False)
    print(f"\nAutopilot Active (after 20 unedited approvals)?: {autopilot_active}")
    print()

    print("========================================")
    print("TASK 3: MEETING TO SCOPE OF WORK (Connected to Task 1)")
    print("========================================")
    # Check built-in setting (saves client money)
    print(create_sow("We need Google maps radius search"))
    print("----------------------------------------")
    # Check custom code (requires custom development)
    print(create_sow("We need a custom mobile app for iOS and Android"))
    print("========================================")


if __name__ == "__main__":
    main()
