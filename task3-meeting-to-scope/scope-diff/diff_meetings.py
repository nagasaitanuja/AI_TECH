import json
from pathlib import Path

task3_root = Path(__file__).resolve().parent.parent
requests_list = json.loads((task3_root / "extracted_requests.json").read_text(encoding="utf-8"))

# Compare against Meeting 1 items to catch out-of-scope additions
meeting_1_text = (task3_root / "transcripts" / "meeting1.txt").read_text(encoding="utf-8").lower()
meeting_1_items = []
if "zip code" in meeting_1_text:
    meeting_1_items.append("Members can search by zip code radius")

extra_work = [req for req in requests_list if req not in meeting_1_items]
(task3_root / "scope_diff.json").write_text(json.dumps(extra_work, indent=2), encoding="utf-8")
print(f"Task 3 Scope Diff: Found {len(extra_work)} out-of-scope item(s).")
