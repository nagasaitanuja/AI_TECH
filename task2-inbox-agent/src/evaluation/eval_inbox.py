import json
from pathlib import Path

task2_root = Path(__file__).resolve().parent.parent.parent
memory = json.loads((task2_root / "inbox_memory.json").read_text(encoding="utf-8"))

for kind, stats in memory.items():
    print(f"Category '{kind}': streak={stats['streak']}, auto_send={stats['auto_send']}, lessons={len(stats['lessons'])}")
