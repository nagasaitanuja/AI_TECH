import json
from pathlib import Path

task3_root = Path(__file__).resolve().parent.parent
scope_tasks = json.loads((task3_root / "scope_tasks.json").read_text(encoding="utf-8"))
extra_work = json.loads((task3_root / "scope_diff.json").read_text(encoding="utf-8"))

print(f"Eval Scope Tasks: {len(scope_tasks)}, Total Hours: {sum(t['hours'] for t in scope_tasks)}")
print(f"Eval Out-of-Scope Items: {extra_work}")
