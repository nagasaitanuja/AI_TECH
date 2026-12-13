"""
Shared schema dictionaries and helper types for AI Tech Consultant.
Uses standard Python dicts to remain simple and interoperable without complex OOP.
"""

def create_article_dict(id, title, url, category, folder, content, screenshots=None, keywords=None):
    return {
        "id": id,
        "title": title,
        "url": url,
        "category": category,
        "folder": folder,
        "content": content,
        "screenshots": screenshots or [],
        "keywords": keywords or []
    }

def create_query_response(answer, sources, confidence, escalated_to_human=False, screenshots=None):
    return {
        "answer": answer,
        "sources": sources,
        "confidence": confidence,
        "escalated_to_human": escalated_to_human,
        "screenshots": screenshots or []
    }

def create_email_draft(to_address, category, subject, body, sources=None, can_auto_send=False):
    return {
        "to": to_address,
        "category": category,
        "subject": subject,
        "body": body,
        "sources": sources or [],
        "can_auto_send": can_auto_send
    }

def create_sow_task(name, task_type, hours, cost_per_hour=100, is_built_in=False, setting_ref=None):
    return {
        "name": name,
        "type": task_type,
        "estimated_hours": hours,
        "cost": hours * cost_per_hour,
        "is_built_in": is_built_in,
        "setting_reference": setting_ref
    }
