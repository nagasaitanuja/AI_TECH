"""
Task 1: API Route Handlers
Modular endpoints for querying the brain, triggering daily sync, and submitting expert feedback.
"""

import sys
import os

TASK1_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if TASK1_DIR not in sys.path:
    sys.path.insert(0, TASK1_DIR)

from retrieval.search_engine import engine
from ingestion.sitemap_crawler import run_polite_sitemap_sync

def handle_query(payload):
    """Handles POST /query."""
    question = payload.get("question", "")
    min_confidence = payload.get("min_confidence", 0.25)
    return engine.search(question, min_confidence=min_confidence)

def handle_sync(payload=None):
    """Handles POST /sync."""
    delta, entries = run_polite_sitemap_sync()
    return {
        "status": "success",
        "synced_pages_count": len(entries),
        "delta": delta
    }

def handle_feedback(payload):
    """Handles POST /feedback."""
    question = payload.get("question", "")
    answer = payload.get("expert_answer", "")
    url = payload.get("article_url")
    if not question or not answer:
        return {"error": "Both 'question' and 'expert_answer' are required."}
    return engine.add_expert_answer(question, answer, url)

def handle_pending_tasks():
    """Handles GET /pending-tasks."""
    return {"pending_tasks": engine.pending_human_tasks}

def handle_health():
    """Handles GET /health."""
    return {
        "status": "healthy",
        "service": "Knowledge Brain API",
        "indexed_articles": len(engine.articles)
    }
