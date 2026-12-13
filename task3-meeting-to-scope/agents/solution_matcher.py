"""
Task 3: Solution Matcher Agent
Queries Task 1 Knowledge Brain to determine if client requirements can be solved
via built-in Brilliant Directories settings rather than expensive custom code.
"""

import sys
import os

TASK1_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "task1-knowledge-brain"))
if TASK1_DIR not in sys.path:
    sys.path.insert(0, TASK1_DIR)

from retrieval.search_engine import engine

def extract_core_concept(requirement_str):
    req_lower = requirement_str.lower()
    if "radius" in req_lower or "zip" in req_lower:
        return "radius search Google maps"
    elif "members-only" in req_lower or "members only" in req_lower or "locked" in req_lower:
        return "members only content"
    elif "stripe" in req_lower or "payment" in req_lower:
        return "stripe payment gateway"
    elif "newsletter" in req_lower or "mass email" in req_lower:
        return "mass email campaign newsletter"
    elif "domain" in req_lower:
        return "domain manager"
    return requirement_str

def match_requirement_to_product_settings(requirement_str):
    """
    Checks if a requirement maps to existing settings in the product.
    Returns:
    - is_built_in: bool
    - setting_source: URL of documentation
    - solution_notes: explanation
    """
    concept_query = extract_core_concept(requirement_str)
    search_res = engine.search(concept_query, min_confidence=0.35)
    
    # Check if a verified help article was found
    if not search_res["escalated_to_human"] and search_res["sources"]:
        source_url = search_res["sources"][0]
        caption = search_res["screenshot"]["caption"] if search_res.get("screenshot") else "Settings menu"
        return {
            "is_built_in": True,
            "solution_type": "Native Setting Configuration",
            "documentation_url": source_url,
            "screenshot_reference": caption,
            "solution_note": f"Solved by platform setting: {search_res['answer'][:120]}...",
            "cost_saving": "High - eliminates need for custom code"
        }
    else:
        return {
            "is_built_in": False,
            "solution_type": "Custom Developer Development",
            "documentation_url": None,
            "screenshot_reference": None,
            "solution_note": "No native platform toggle exists. Requires custom software architecture & development.",
            "cost_saving": "None - requires developer engineering hours"
        }
