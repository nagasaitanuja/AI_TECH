"""
Task 2: Feedback & Continuous Learning Engine
Tracks human reviews, manages the 20-in-a-row autopilot threshold per category,
and enforces safety tripwires upon customer dissatisfaction.
"""

import difflib
import json
import os

FEEDBACK_STATE_FILE = os.path.join(os.path.dirname(__file__), "feedback_state.json")

class InboxLearningEngine:
    def __init__(self, state_file=FEEDBACK_STATE_FILE):
        self.state_file = state_file
        self.consecutive_unedited = {}  # category -> int count
        self.autopilot_enabled = {}     # category -> bool
        self.human_edit_history = []    # logs of what humans changed
        self.quality_incidents = []     # logs of customer complaints
        self.load_state()

    def load_state(self):
        if os.path.exists(self.state_file):
            try:
                with open(self.state_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.consecutive_unedited = data.get("consecutive_unedited", {})
                    self.autopilot_enabled = data.get("autopilot_enabled", {})
                    self.human_edit_history = data.get("human_edit_history", [])
            except Exception:
                pass

    def save_state(self):
        try:
            with open(self.state_file, "w", encoding="utf-8") as f:
                json.dump({
                    "consecutive_unedited": self.consecutive_unedited,
                    "autopilot_enabled": self.autopilot_enabled,
                    "human_edit_history": self.human_edit_history[-50:]
                }, f, indent=2)
        except Exception:
            pass

    def calculate_similarity(self, original_draft, final_sent_text):
        """
        Calculates similarity ratio between original draft and human-sent version.
        'Without changing' = similarity >= 0.95 (allows minor signature/greeting whitespace).
        """
        # Normalize whitespace
        orig_clean = " ".join(original_draft.split())
        sent_clean = " ".join(final_sent_text.split())
        ratio = difflib.SequenceMatcher(None, orig_clean, sent_clean).ratio()
        return round(ratio, 4)

    def is_autopilot_active(self, category):
        """Checks if a category has earned full autonomous sending privileges."""
        return self.autopilot_enabled.get(category, False)

    def process_review(self, email_id, category, original_draft, final_sent_text, user_complaint=False):
        """
        Processes human review or autonomous outcome:
        1. If user complaint occurs: immediately revoke autopilot & reset streak.
        2. If similarity >= 0.95: streak increases. If reaches 20, unlock autopilot.
        3. If similarity < 0.95: human edited it; learn the edit diff, reset streak to 0.
        """
        # Tripwire: Quality drop or customer complaint
        if user_complaint:
            print(f"[TRIPWIRE] Quality alert on {category}! Autopilot revoked immediately.")
            self.autopilot_enabled[category] = False
            self.consecutive_unedited[category] = 0
            self.quality_incidents.append({"email_id": email_id, "category": category})
            self.save_state()
            return {
                "category": category,
                "status": "AUTOPILOT_REVOKED",
                "current_streak": 0,
                "is_autopilot": False
            }

        similarity = self.calculate_similarity(original_draft, final_sent_text)
        is_unedited = (similarity >= 0.95)

        current_streak = self.consecutive_unedited.get(category, 0)

        if is_unedited:
            current_streak += 1
            self.consecutive_unedited[category] = current_streak
            
            # Check 20-in-a-row threshold
            if current_streak >= 20:
                self.autopilot_enabled[category] = True
                status = "AUTOPILOT_UNLOCKED"
            else:
                status = "STREAK_PROGRESS"
        else:
            # Human edited the draft
            current_streak = 0
            self.consecutive_unedited[category] = 0
            # If it was on autopilot, an edit means human intervened due to quality mismatch
            if self.autopilot_enabled.get(category, False):
                self.autopilot_enabled[category] = False
                status = "AUTOPILOT_LOST_DUE_TO_EDIT"
            else:
                status = "EDIT_LEARNED_STREAK_RESET"

            # Record human edit delta for continuous learning
            diff = list(difflib.unified_diff(
                original_draft.splitlines(),
                final_sent_text.splitlines(),
                lineterm=""
            ))
            self.human_edit_history.append({
                "email_id": email_id,
                "category": category,
                "similarity": similarity,
                "diff": diff[:10]
            })

        self.save_state()
        return {
            "category": category,
            "status": status,
            "similarity": similarity,
            "current_streak": current_streak,
            "is_autopilot": self.autopilot_enabled.get(category, False)
        }

# Global singleton instance
learning_engine = InboxLearningEngine()
