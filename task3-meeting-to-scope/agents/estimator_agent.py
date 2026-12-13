"""
Task 3: Estimator Agent
Breaks functional requirements into technical tasks, assigns developer roles, and estimates realistic hours.
"""

def estimate_tasks_for_requirement(requirement_str, solution_match):
    """
    Assigns task breakdown and hours based on whether it is a built-in setting or custom code.
    """
    is_built_in = solution_match["is_built_in"]
    req_lower = requirement_str.lower()

    if is_built_in:
        # Configuration tasks take 1-2 hours of a Solution Specialist's time ($100/hr)
        subtasks = [
            {"name": f"Configure setting: {requirement_str[:40]}", "role": "Solution Specialist", "hours": 1.0, "rate": 100},
            {"name": "QA testing and client demonstration", "role": "QA Analyst", "hours": 0.5, "rate": 100}
        ]
        total_hours = 1.5
    else:
        # Custom development tasks require full-stack engineering
        if "mobile app" in req_lower:
            subtasks = [
                {"name": "Architecture, state management & Flutter project setup", "role": "Lead Architect", "hours": 20.0, "rate": 150},
                {"name": "UI/UX screen implementation & styling", "role": "Frontend Mobile Dev", "hours": 40.0, "rate": 125},
                {"name": "Directory REST API integration & auth tokens", "role": "Backend Engineer", "hours": 30.0, "rate": 125},
                {"name": "In-app chat & push notification service setup", "role": "Cloud Engineer", "hours": 20.0, "rate": 125},
                {"name": "Cross-platform QA, iOS TestFlight & Android APK build", "role": "QA Engineer", "hours": 10.0, "rate": 100}
            ]
            total_hours = 120.0
        elif "voice" in req_lower or "phone" in req_lower:
            subtasks = [
                {"name": "Twilio Voice webhook architecture & SIP routing", "role": "Senior Backend Dev", "hours": 12.0, "rate": 150},
                {"name": "Speech-to-text pipeline & LLM prompt orchestration", "role": "AI Engineer", "hours": 16.0, "rate": 150},
                {"name": "SMS dispatch worker & contractor routing logic", "role": "Backend Engineer", "hours": 8.0, "rate": 125},
                {"name": "End-to-end telephony integration testing", "role": "QA Engineer", "hours": 4.0, "rate": 100}
            ]
            total_hours = 40.0
        else:
            subtasks = [
                {"name": "Custom database schema and logic design", "role": "Full-Stack Dev", "hours": 8.0, "rate": 125},
                {"name": "Frontend layout and backend endpoint build", "role": "Full-Stack Dev", "hours": 8.0, "rate": 125},
                {"name": "Integration testing and QA", "role": "QA Analyst", "hours": 4.0, "rate": 100}
            ]
            total_hours = 20.0

    total_cost = sum(t["hours"] * t["rate"] for t in subtasks)

    return {
        "requirement": requirement_str,
        "solution_type": solution_match["solution_type"],
        "is_built_in": is_built_in,
        "documentation_url": solution_match.get("documentation_url"),
        "subtasks": subtasks,
        "total_hours": total_hours,
        "total_cost": total_cost
    }
