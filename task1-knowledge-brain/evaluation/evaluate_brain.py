"""
Task 1: Evaluation Benchmark for Knowledge Brain
"""

import sys
import os

TASK1_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if TASK1_DIR not in sys.path:
    sys.path.insert(0, TASK1_DIR)

from retrieval.search_engine import KnowledgeBrainEngine

TEST_CASES = [
    {
        "question": "How do I configure Stripe payment gateway API keys?",
        "expected_keyword": "payment",
        "should_find": True,
        "requires_screenshot": True
    },
    {
        "question": "How do refunds work for member transactions?",
        "expected_keyword": "refund",
        "should_find": True,
        "requires_screenshot": True
    },
    {
        "question": "Is there a cancellation fee to close my directory site?",
        "expected_keyword": "cancellation",
        "should_find": True,
        "requires_screenshot": False
    },
    {
        "question": "How does Google Maps API integration work for radius search?",
        "expected_keyword": "google",
        "should_find": True,
        "requires_screenshot": True
    },
    {
        "question": "What is the quantum computing algorithm used in Brilliant Directories?",
        "expected_keyword": None,
        "should_find": False, # Should honestly admit it doesn't know
        "requires_screenshot": False
    }
]

def run_evaluation():
    engine = KnowledgeBrainEngine()
    print("=" * 60)
    print(" TASK 1: KNOWLEDGE BRAIN BENCHMARK EVALUATION")
    print("=" * 60)

    passed_checks = 0
    total_checks = 0

    for idx, test in enumerate(TEST_CASES, 1):
        total_checks += 1
        res = engine.search(test["question"])
        
        print(f"\n[Test {idx}] Question: '{test['question']}'")
        print(f"Confidence: {res['confidence']} | Escalated: {res['escalated_to_human']}")
        
        if test["should_find"]:
            if not res["escalated_to_human"] and res["sources"]:
                print(f"PASS: Found answer and cited source: {res['sources'][0]}")
                passed_checks += 1
            else:
                print("FAIL: Expected answer but got escalation.")
        else:
            if res["escalated_to_human"]:
                print("PASS: Correctly escalated unknown out-of-domain question to human.")
                passed_checks += 1
            else:
                print("FAIL: Hallucinated an answer for out-of-domain query.")

    # Test Learning Loop
    total_checks += 1
    print("\n--- Testing Expert Learning Loop ---")
    unknown_q = "Can I accept Bitcoin payments?"
    first_attempt = engine.search(unknown_q)
    assert first_attempt["escalated_to_human"] is True
    
    # Human expert answers
    engine.add_expert_answer(unknown_q, "Yes, you can accept Bitcoin via our third-party cryptocurrency webhook extension.")
    second_attempt = engine.search(unknown_q)
    
    if not second_attempt["escalated_to_human"] and "Bitcoin" in second_attempt["answer"]:
        print("PASS: Engine successfully recalled human expert answer!")
        passed_checks += 1
    else:
        print("FAIL: Engine failed to learn expert answer.")

    print("\n" + "=" * 60)
    print(f" BENCHMARK RESULTS: {passed_checks}/{total_checks} PASSED ({(passed_checks/total_checks)*100:.1f}%)")
    print("=" * 60)

if __name__ == "__main__":
    run_evaluation()
