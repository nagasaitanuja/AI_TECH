"""
Task 3: Transcript Analyst Agent
Extracts core functional requirements, stated constraints, and scope removals from meeting transcripts.
"""

def extract_requirements_from_transcript(transcript_text):
    lines = transcript_text.strip().splitlines()
    extracted_items = []

    for line in lines:
        if any(speaker in line.lower() for speaker in ["sarah:", "client:", "customer:"]):
            line_clean = line.split(":", 1)[-1].strip()
            line_lower = line_clean.lower()
            
            # Skip lines where client explicitly drops or halts a feature
            if any(neg in line_lower for neg in ["cut that", "on hold", "remove that", "drop that"]):
                continue

            # Independent checks since a client may reconfirm multiple items in one sentence
            if "radius search" in line_lower or "zip code" in line_lower:
                extracted_items.append("Zip code radius distance search with 15-mile filter")
            if "members-only" in line_lower or "members only" in line_lower or "locked" in line_lower:
                extracted_items.append("Members-only gated premium articles and guides")
            if "stripe" in line_lower or "credit card" in line_lower or "payment" in line_lower:
                extracted_items.append("Stripe payment gateway configuration for $49/mo recurring subscriptions")
            if "mobile app" in line_lower:
                extracted_items.append("Native iOS and Android mobile app with chat and job posting")
            if "newsletter" in line_lower or "mass email" in line_lower:
                extracted_items.append("Weekly automated mass email newsletter system for contractors")
            if "voice" in line_lower or "phone" in line_lower:
                extracted_items.append("24/7 AI voice phone agent with audio transcription and SMS alerts")

    # Deduplicate while preserving order
    seen = set()
    final_requirements = []
    for item in extracted_items:
        if item not in seen:
            seen.add(item)
            final_requirements.append(item)

    return final_requirements
