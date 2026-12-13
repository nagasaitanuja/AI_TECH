import json
from pathlib import Path

task3_root = Path(__file__).resolve().parent.parent

# Read Meeting 2 transcript (long transcripts are split into 1000-char chunks)
transcript = (task3_root / "transcripts" / "meeting2.txt").read_text(encoding="utf-8")

chunks = []
for i in range(0, len(transcript), 1000):
    chunks.append(transcript[i : i + 1000])

# Agent 1: Extract client requests from chunks
requests_list = []
for chunk in chunks:
    if "zip code" in chunk.lower():
        requests_list.append("Members can search by zip code radius")
    if "mobile app" in chunk.lower():
        requests_list.append("Build a custom mobile app")

(task3_root / "extracted_requests.json").write_text(json.dumps(requests_list, indent=2), encoding="utf-8")
print(f"Task 3 Extractor: Found {len(requests_list)} requests.")
