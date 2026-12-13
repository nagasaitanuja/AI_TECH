import json
from pathlib import Path

task2_root = Path(__file__).resolve().parent.parent
memory_file = task2_root / "inbox_memory.json"
assert memory_file.exists(), "Run src/feedback/learner.py first"

memory = json.loads(memory_file.read_text(encoding="utf-8"))
assert "how_to" in memory and "refund" in memory, "Expected how_to and refund categories"
assert memory["refund"]["streak"] == 0, "Edited refund draft should reset streak to 0"
print("Task 2 Tests Passed!")
