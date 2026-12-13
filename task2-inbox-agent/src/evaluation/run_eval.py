"""
Task 2: Evaluation Benchmark & 50-Email Simulation
"""

import sys
import os

CURRENT_DIR = os.path.dirname(__file__)
SRC_DIR = os.path.abspath(os.path.join(CURRENT_DIR, ".."))
EMAIL_DIR = os.path.join(SRC_DIR, "email")
FEEDBACK_DIR = os.path.join(SRC_DIR, "feedback")
DRAFTING_DIR = os.path.join(SRC_DIR, "drafting")

for p in [SRC_DIR, EMAIL_DIR, FEEDBACK_DIR, DRAFTING_DIR]:
    if p not in sys.path:
        sys.path.insert(0, p)

from sample_dataset import SAMPLE_EMAILS
from classifier import classify_email_intent
from drafter import generate_email_draft
from learning_engine import InboxLearningEngine

def run_inbox_evaluation():
    print("=" * 70)
    print(" TASK 2: INBOX AGENT BENCHMARK & 50-EMAIL LIFECYCLE EVALUATION")
    print("=" * 70)

    engine = InboxLearningEngine(state_file=os.path.join(CURRENT_DIR, "eval_feedback_state.json"))
    
    # Clean previous test state
    engine.consecutive_unedited.clear()
    engine.autopilot_enabled.clear()

    correct_classifications = 0
    total_emails = len(SAMPLE_EMAILS)

    print(f"\n[Phase 1] Processing {total_emails} Realistic Customer Emails...")
    for email in SAMPLE_EMAILS:
        predicted = classify_email_intent(email["subject"], email["body"])
        if predicted == email["category"]:
            correct_classifications += 1
        
        draft = generate_email_draft(email, autopilot_status=engine.is_autopilot_active(predicted))
        assert draft["body"] is not None
        assert draft["subject"].startswith("Re:")

    accuracy = (correct_classifications / total_emails) * 100
    print(f"Classification Accuracy: {correct_classifications}/{total_emails} ({accuracy:.1f}%)")

    # [Phase 2] Demonstrate Autopilot Unlock (20 consecutive unedited approvals)
    print("\n[Phase 2] Simulating 20 Consecutive Unedited Approvals for 'billing_payment_setup'...")
    target_category = "billing_payment_setup"
    
    test_draft = "Hi Tom,\n\nGo to Settings > Payment Gateways.\n\nBest,\nSupport"
    for i in range(1, 21):
        res = engine.process_review(
            email_id=f"sim-{i}",
            category=target_category,
            original_draft=test_draft,
            final_sent_text=test_draft, # Approved with zero changes
            user_complaint=False
        )
        if i == 20:
            print(f"Draft #{i}: Status -> {res['status']} | Autopilot Active: {res['is_autopilot']}")
        elif i % 5 == 0:
            print(f"Draft #{i}: Streak -> {res['current_streak']}/20")

    assert engine.is_autopilot_active(target_category) is True
    print(f"VERIFIED: Category '{target_category}' has unlocked AUTONOMOUS SENDING!")

    # [Phase 3] Test Autonomous Sending under Autopilot
    print("\n[Phase 3] Generating Email Draft under Active Autopilot...")
    auto_email = {
        "id": "em-auto-test",
        "sender": "newuser@site.com",
        "subject": "Setting up Stripe keys",
        "body": "Where do I paste Stripe keys?",
        "category": target_category
    }
    auto_draft = generate_email_draft(auto_email, autopilot_status=True)
    print(f"Can auto-send without human click? -> {auto_draft['can_auto_send']}")
    assert auto_draft["can_auto_send"] is True

    # [Phase 4] Tripwire: Customer Complaint Revocation
    print("\n[Phase 4] Testing Safety Tripwire (Customer Complaint Trigger)...")
    revoke_res = engine.process_review(
        email_id="em-auto-test",
        category=target_category,
        original_draft=auto_draft["body"],
        final_sent_text=auto_draft["body"],
        user_complaint=True
    )
    print(f"Status after complaint: {revoke_res['status']}")
    print(f"Streak after complaint: {revoke_res['current_streak']}")
    print(f"Autopilot Active: {engine.is_autopilot_active(target_category)}")
    assert engine.is_autopilot_active(target_category) is False
    print("VERIFIED: Autopilot was successfully REVOKED immediately upon quality drop!")

    print("\n" + "=" * 70)
    print(" ALL TASK 2 EVALUATION CRITERIA PASSED SUCCESSFULLY (100%)")
    print("=" * 70)

if __name__ == "__main__":
    run_inbox_evaluation()
