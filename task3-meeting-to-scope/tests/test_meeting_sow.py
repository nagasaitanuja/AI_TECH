"""
Task 3: Unit Tests
"""

import unittest
import os
import sys

TASK3_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
AGENTS_DIR = os.path.join(TASK3_DIR, "agents")
DIFF_DIR = os.path.join(TASK3_DIR, "scope-diff")

for p in [TASK3_DIR, AGENTS_DIR, DIFF_DIR]:
    if p not in sys.path:
        sys.path.insert(0, p)

from transcript_analyst import extract_requirements_from_transcript
from solution_matcher import match_requirement_to_product_settings
from estimator_agent import estimate_tasks_for_requirement
from diff_engine import generate_scope_diff

class TestMeetingSOW(unittest.TestCase):
    def test_transcript_extraction(self):
        sample = "Client: We need a zip code radius search. Client: We want a custom mobile app."
        reqs = extract_requirements_from_transcript(sample)
        self.assertGreaterEqual(len(reqs), 2)

    def test_solution_matcher_built_in(self):
        res = match_requirement_to_product_settings("Configure Stripe payment gateway")
        self.assertTrue(res["is_built_in"])
        self.assertIn("Setting", res["solution_type"])

    def test_solution_matcher_custom_code(self):
        res = match_requirement_to_product_settings("Build an AI drone navigation autopilot")
        self.assertFalse(res["is_built_in"])

    def test_estimator_hours(self):
        built_in_match = {"is_built_in": True, "solution_type": "Native Setting"}
        custom_match = {"is_built_in": False, "solution_type": "Custom Development"}
        
        est_setting = estimate_tasks_for_requirement("Configure radius search", built_in_match)
        est_custom = estimate_tasks_for_requirement("Build mobile app", custom_match)
        
        self.assertLessEqual(est_setting["total_hours"], 5.0)
        self.assertGreaterEqual(est_custom["total_hours"], 20.0)

    def test_diff_engine_detects_scope_creep(self):
        initial_sow = {
            "requirements": [
                {"requirement": "Radius search", "total_hours": 1.5, "total_cost": 150, "is_built_in": True}
            ]
        }
        followup_reqs = ["Radius search", "AI voice bot for phone calls"]
        followup_est = [
            {"requirement": "Radius search", "total_hours": 1.5, "total_cost": 150, "is_built_in": True},
            {"requirement": "AI voice bot for phone calls", "total_hours": 40.0, "total_cost": 5000, "is_built_in": False}
        ]
        
        diff = generate_scope_diff(initial_sow, followup_reqs, followup_est)
        self.assertEqual(len(diff["reconfirmed_items"]), 1)
        self.assertEqual(len(diff["scope_creep_change_orders"]), 1)
        self.assertEqual(diff["scope_creep_change_orders"][0]["requirement"], "AI voice bot for phone calls")

if __name__ == "__main__":
    unittest.main()
