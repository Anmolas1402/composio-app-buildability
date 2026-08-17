"""Merge a batch JSON file into results.json (+ needs_human.json).

Usage: python merge_batch.py batch.json
Batch file format: {"results": {id: record}, "needs_human": [{id, name, reason}]}
"""
import json
import sys
from pathlib import Path

BASE = Path(__file__).parent
batch = json.loads(Path(sys.argv[1]).read_text())

results_path = BASE / "results.json"
nh_path = BASE / "needs_human.json"
results = json.loads(results_path.read_text()) if results_path.exists() else {}
needs_human = json.loads(nh_path.read_text()) if nh_path.exists() else []

results.update(batch.get("results", {}))
for entry in batch.get("needs_human", []):
    needs_human = [n for n in needs_human if n["id"] != entry["id"]]
    needs_human.append(entry)

results_path.write_text(json.dumps(results, indent=2))
nh_path.write_text(json.dumps(needs_human, indent=2))
print(f"results: {len(results)}, needs_human: {len(needs_human)}")
