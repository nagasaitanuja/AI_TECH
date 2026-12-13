import json
from pathlib import Path

task3_root = Path(__file__).resolve().parent.parent

# Run extractor, product checker, and meeting diff in order
exec((task3_root / "agents" / "extractor.py").read_text(encoding="utf-8"))
exec((task3_root / "agents" / "product_checker.py").read_text(encoding="utf-8"))
exec((task3_root / "scope-diff" / "diff_meetings.py").read_text(encoding="utf-8"))

scope_tasks = json.loads((task3_root / "scope_tasks.json").read_text(encoding="utf-8"))
extra_work = json.loads((task3_root / "scope_diff.json").read_text(encoding="utf-8"))

total_hours = sum(t["hours"] for t in scope_tasks)

print("\n=== PROPOSAL (STATUS: WAITING FOR HUMAN APPROVAL) ===")
for task in scope_tasks:
    print(f"- {task['request']} | {task['type']} | {task['hours']} hrs")

print(f"Total Estimated Hours: {total_hours} hrs")

if extra_work:
    print("\n=== OUT OF SCOPE / QUOTE EXTRA ===")
    for item in extra_work:
        print(f"- {item}")
