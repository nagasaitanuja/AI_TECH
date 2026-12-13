import json
from pathlib import Path

task3_root = Path(__file__).resolve().parent.parent
brain_file = task3_root.parent / "task1-knowledge-brain" / "brain_data.json"

requests_list = json.loads((task3_root / "extracted_requests.json").read_text(encoding="utf-8"))
brain = json.loads(brain_file.read_text(encoding="utf-8"))

# Agent 2 & 3: Check Knowledge Brain (built-in setting = 2 hrs vs custom = 15 hrs)
scope_tasks = []
for req in requests_list:
    q_words = set(req.lower().split())
    best_score = 0
    for art in brain:
        art_text = (art["title"] + " " + art["text"]).lower()
        score = len(q_words & set(art_text.split()))
        if score > best_score:
            best_score = score

    if best_score >= 2:
        hours = 2
        note = "Built-in setting (no custom code needed)"
    else:
        hours = 15
        note = "Custom development required"

    scope_tasks.append({"request": req, "type": note, "hours": hours})

(task3_root / "scope_tasks.json").write_text(json.dumps(scope_tasks, indent=2), encoding="utf-8")
print("Task 3 Product Checker: Checked built-in settings & estimated hours.")
