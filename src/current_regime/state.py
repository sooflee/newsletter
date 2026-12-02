"""Load and save the newsletter's data.

The source of truth is the `data/` directory: one JSON file per issue, plus
regime definitions, the glossary, the watchlist and the daily counts. The old
single-file `regime_state.json` is kept only as a generated compatibility
aggregate for scripts and prompts that still read it.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
ISSUES = DATA / "issues"
AGGREGATE = ROOT / "regime_state.json"


def _read(path: Path) -> Any:
    return json.loads(path.read_text())


def load() -> dict:
    """Assemble the same dict the renderers and validator have always used."""
    meta = _read(DATA / "meta.json")
    issues = [_read(p) for p in sorted(ISSUES.glob("*.json"), key=lambda p: int(p.stem))]
    return {
        "schema_version": meta["schema_version"],
        "note": meta["note"],
        "regime_defs": _read(DATA / "regime_defs.json"),
        "issues": issues,
        "bsig_watch": _read(DATA / "watchlist.json"),
        "daily_counts": _read(DATA / "daily_counts.json"),
        "glossary": _read(DATA / "glossary.json"),
    }


def save_split(doc: dict) -> None:
    """Write the whole dict back to the split files. Used by migration tools."""
    DATA.mkdir(exist_ok=True)
    ISSUES.mkdir(exist_ok=True)
    (DATA / "meta.json").write_text(json.dumps(
        {"schema_version": doc["schema_version"], "note": doc["note"]},
        indent=2, ensure_ascii=False) + "\n")
    (DATA / "regime_defs.json").write_text(json.dumps(doc["regime_defs"], indent=2, ensure_ascii=False) + "\n")
    (DATA / "glossary.json").write_text(json.dumps(doc["glossary"], indent=2, ensure_ascii=False) + "\n")
    (DATA / "watchlist.json").write_text(json.dumps(doc["bsig_watch"], indent=2, ensure_ascii=False) + "\n")
    (DATA / "daily_counts.json").write_text(json.dumps(doc["daily_counts"], indent=2, ensure_ascii=False) + "\n")
    for iss in doc["issues"]:
        (ISSUES / f"{int(iss['id']):02d}.json").write_text(
            json.dumps(iss, indent=2, ensure_ascii=False) + "\n")


def write_issue(issue: dict) -> Path:
    """Write one issue file and refresh the compatibility aggregate."""
    path = ISSUES / f"{int(issue['id']):02d}.json"
    path.write_text(json.dumps(issue, indent=2, ensure_ascii=False) + "\n")
    merge()
    return path


def merge() -> Path:
    """Write the generated single-file aggregate for legacy commands."""
    AGGREGATE.write_text(json.dumps(load(), indent=2, ensure_ascii=False) + "\n")
    return AGGREGATE


def last_issue() -> dict:
    return load()["issues"][-1]


def get_issue(issue_id: str) -> dict:
    for issue in load()["issues"]:
        if str(issue.get("id")) == str(issue_id):
            return issue
    raise KeyError(f"no issue {issue_id}")


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "merge":
        print(merge())
    elif len(sys.argv) > 1 and sys.argv[1] == "last":
        issue = last_issue()
        print(issue["id"], issue["week"])
    elif len(sys.argv) > 1 and sys.argv[1] == "issue":
        print(json.dumps(get_issue(sys.argv[2]), indent=2, ensure_ascii=False))
    else:
        doc = load()
        print(f"{len(doc['issues'])} issues; data in {DATA}")
