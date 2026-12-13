import json
from pathlib import Path

task2_root = Path(__file__).resolve().parent.parent.parent

# Run classifier, knowledge lookup, and drafting in order
exec((task2_root / "src" / "email" / "classifier.py").read_text(encoding="utf-8"))
exec((task2_root / "src" / "knowledge-client" / "client.py").read_text(encoding="utf-8"))
exec((task2_root / "src" / "drafting" / "drafter.py").read_text(encoding="utf-8"))

emails = json.loads((task2_root / "drafted_emails.json").read_text(encoding="utf-8"))
memory_file = task2_root / "inbox_memory.json"
memory = json.loads(memory_file.read_text(encoding="utf-8")) if memory_file.exists() else {}

for email in emails:
    kind = email["kind"]
    if kind not in memory:
        memory[kind] = {"streak": 0, "auto_send": False, "lessons": []}

    if memory[kind]["auto_send"]:
        print(f"\n[{kind}] AUTO-SENT!")
    else:
        print(f"\n[{kind}] DRAFT READY FOR HUMAN:\n{email['ai_draft']}")

    # Compare AI draft vs what human actually sent
    human_reply = email["human_sent"] or email["ai_draft"]
    if human_reply.strip() == email["ai_draft"].strip():
        memory[kind]["streak"] += 1
        if memory[kind]["streak"] >= 20:
            memory[kind]["auto_send"] = True
    else:
        memory[kind]["streak"] = 0
        memory[kind]["auto_send"] = False
        memory[kind]["lessons"].append(human_reply)

    print(f"[{kind}] Unedited Streak: {memory[kind]['streak']}/20 | Auto-Send: {memory[kind]['auto_send']}")

memory_file.write_text(json.dumps(memory, indent=2), encoding="utf-8")
