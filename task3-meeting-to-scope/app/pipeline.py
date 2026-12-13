"""
Task 3: Meeting to Scope Pipeline
End-to-end orchestration that processes Meeting 1 discovery call, generates SOW & Proposal,
and processes Meeting 2 follow-up to detect scope creep and generate Change Orders.
"""

import sys
import os

TASK3_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
AGENTS_DIR = os.path.join(TASK3_DIR, "agents")
DIFF_DIR = os.path.join(TASK3_DIR, "scope-diff")

for p in [TASK3_DIR, AGENTS_DIR, DIFF_DIR]:
    if p not in sys.path:
        sys.path.insert(0, p)

from transcript_analyst import extract_requirements_from_transcript
from solution_matcher import match_requirement_to_product_settings
from estimator_agent import estimate_tasks_for_requirement
from proposal_writer import generate_full_proposal
from diff_engine import generate_scope_diff, format_scope_diff_report

def process_meeting(transcript_text, client_name="HomeServicesHQ", project_name="Directory Portal Launch"):
    """Runs Analyst, Matcher, Estimator, and Writer on a transcript."""
    # 1. Analyst extracts requirements
    requirements = extract_requirements_from_transcript(transcript_text)
    
    # 2. Matcher audits against Task 1 Knowledge Brain
    estimated_requirements = []
    for req in requirements:
        match_info = match_requirement_to_product_settings(req)
        # 3. Estimator assigns hours and developer roles
        estimation = estimate_tasks_for_requirement(req, match_info)
        estimated_requirements.append(estimation)

    # 4. Writer formats SOW, Task Table, and Proposal
    proposal_package = generate_full_proposal(client_name, project_name, estimated_requirements)
    return proposal_package

def run_end_to_end_meeting_lifecycle():
    print("=" * 70)
    print(" TASK 3: MEETING TO SCOPE OF WORK (SOW) MULTI-AGENT PIPELINE")
    print("=" * 70)

    # Load Meeting 1
    m1_path = os.path.join(TASK3_DIR, "transcripts", "meeting_1_initial.txt")
    with open(m1_path, "r", encoding="utf-8") as f:
        m1_text = f.read()

    print("\n--- PHASE 1: PROCESSING MEETING 1 (DISCOVERY CALL) ---")
    sow_1 = process_meeting(m1_text, "HomeServicesHQ", "HomeServicesHQ Portal Launch")
    print(f"Extracted Requirements: {len(sow_1['requirements'])} items")
    for r in sow_1["requirements"]:
        tag = "[BUILT-IN SETTING]" if r["is_built_in"] else "[CUSTOM DEV]"
        print(f"  * {r['requirement']} -> {tag} ({r['total_hours']} hrs | ${r['total_cost']:,.2f})")
    print(f"Meeting 1 Total: {sow_1['total_hours']} hrs | ${sow_1['total_cost']:,.2f}")

    # Load Meeting 2
    m2_path = os.path.join(TASK3_DIR, "transcripts", "meeting_2_followup.txt")
    with open(m2_path, "r", encoding="utf-8") as f:
        m2_text = f.read()

    print("\n--- PHASE 2: PROCESSING MEETING 2 (FOLLOW-UP & SCOPE CHANGES) ---")
    m2_raw_reqs = extract_requirements_from_transcript(m2_text)
    m2_estimations = []
    for req in m2_raw_reqs:
        match_info = match_requirement_to_product_settings(req)
        m2_estimations.append(estimate_tasks_for_requirement(req, match_info))

    # Run Scope Diff Engine
    diff_result = generate_scope_diff(sow_1, m2_raw_reqs, m2_estimations)
    diff_report = format_scope_diff_report(diff_result)
    
    print("\n" + diff_report)
    print("=" * 70)
    print(" TASK 3 PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 70)
    return sow_1, diff_result

if __name__ == "__main__":
    run_end_to_end_meeting_lifecycle()
