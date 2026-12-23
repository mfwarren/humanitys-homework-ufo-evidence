"""Reproduce the launch example offline. Run from any directory with Python 3.10+."""
from pathlib import Path
import csv

DATA = Path(__file__).resolve().parents[1] / "data"


def rows(name):
    with (DATA / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


records = rows("sources.csv")
observations = {r["id"] for r in records if r["kind"] == "observation"}
analyses = [r for r in records if r["kind"] == "analysis"]
for report in analyses:
    key = report["uses_video"]
    if key not in observations:
        raise ValueError("Missing video reference: " + key)
    print(f"{report['id']} -> {key}")
print("Analyses:", len(analyses))
print("Distinct recordings used:", len({r["uses_video"] for r in analyses}))
