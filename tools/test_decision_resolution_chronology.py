"""Exercise the portable chronology predicate against canonical fixtures."""
import copy
import json
from pathlib import Path

from decision_resolution_chronology import chronology_valid

ROOT = Path(__file__).resolve().parents[1]
resolved = json.loads((ROOT / "examples/decision-resolution-evidence-change.json").read_text())
unresolved = json.loads((ROOT / "examples/decision-resolution-unresolved-peer.json").read_text())


def check(base, path, value, expected):
    record = copy.deepcopy(base)
    target = record
    for key in path[:-1]:
        target = target[key]
    target[path[-1]] = value
    assert chronology_valid(record) is expected, (path, value, expected)


assert chronology_valid(resolved)
assert chronology_valid(unresolved)
for value, expected in [
    ("2026-09-28T01:54:59.999999999Z", False),
    ("2026-09-28T01:55:00Z", True),
    ("2026-09-28T03:55:00+02:00", True),
    ("2026-09-28T02:00:00.000000001Z", False),
    ("2026-09-28T02:00:00.000Z", True),
    ("2026-09-28T01:59:59.999999999Z", True),
    ("2026-02-30T01:55:00Z", False),
    ("2026-09-28T01:55:00", False),
    ("2026-09-28T01:55:00+24:00", False),
    ("2026-09-28T01:55:60Z", False),
    (None, False),
]:
    check(resolved, ("condition", "resolved_at"), value, expected)
check(resolved, ("observed_at",), "2026-09-28T01:59:59Z", False)
check(unresolved, ("observed_at",), "2026-09-28T01:59:59Z", False)
check(unresolved, ("condition", "resolved_at"), "2026-09-28T02:00:00Z", False)
for field in ("observed_at", "condition"):
    record = copy.deepcopy(resolved)
    del record[field]
    assert not chronology_valid(record)
print("Decision-resolution chronology: 2 canonical + 16 boundary/negative cases PASS")
