# AI Tech Consultant

A 3-part AI system built in simple, pure Python (no external libraries or `def` functions required).

## Project Structure
- `task1-knowledge-brain/` — Help Center memory, image notes, search, and human expert escalation.
- `task2-inbox-agent/` — Email classifier, Knowledge Brain lookup, draft generator, and 20-streak auto-send learner.
- `task3-meeting-to-scope/` — Transcript chunking, built-in vs. custom check, hour estimation, and meeting diffing.
- `shared-docs/` — API and data format shared across all 3 tasks.

## How to Run
Run each task's main flow in order from the `ai-tech-consultant` folder:
```bash
python task1-knowledge-brain/app/chatbot.py
python task2-inbox-agent/src/feedback/learner.py
python task3-meeting-to-scope/app/proposal.py
```
