import json
from pathlib import Path

brain_file = Path(__file__).resolve().parent.parent / "brain_data.json"
assert brain_file.exists(), "Run app/chatbot.py first to create brain_data.json"

brain = json.loads(brain_file.read_text(encoding="utf-8"))
assert len(brain) >= 3, "Knowledge Brain should have at least 3 articles"
print("Task 1 Tests Passed!")
