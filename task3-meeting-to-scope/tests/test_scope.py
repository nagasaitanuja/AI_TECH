import json
from pathlib import Path

task3_root = Path(__file__).resolve().parent.parent
tasks_file = task3_root / "scope_tasks.json"
assert tasks_file.exists(), "Run app/proposal.py first"

tasks = json.loads(tasks_file.read_text(encoding="utf-8"))
assert len(tasks) == 2, "Expected 2 tasks from meeting2.txt"
assert tasks[0]["hours"] == 2, "Zip code search should be a 2-hr built-in setting"
assert tasks[1]["hours"] == 15, "Custom mobile app should be 15-hr custom build"
print("Task 3 Tests Passed!")
