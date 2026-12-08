"""Validate submission and review records before they reach a member.

Run from the repo root: python scripts/validate.py
Exits 1 on any error so GitHub Actions fails the push.
"""

import json
import pathlib
import sys

ROOT = pathlib.Path(".")
ERRORS = []

SUBMISSION_FIELDS = ["member", "memberName", "cohort", "assignment", "submittedAt", "notes"]
REVIEW_FIELDS = ["member", "cohort", "assignment", "reviewedAt", "verdict", "score", "feedback"]
VERDICTS = {"pass", "redo", "fail"}


def load(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        ERRORS.append(f"{path}: not valid JSON ({error})")
        return None


def check_fields(path, data, fields):
    for field in fields:
        if field not in data or data[field] in ("", None):
            ERRORS.append(f"{path}: missing {field}")


def main():
    catalog_path = ROOT / "catalog" / "assignments.json"
    catalog = load(catalog_path) if catalog_path.exists() else {}
    known = set()
    if catalog:
        for group in ("assignments", "projects"):
            known.update((catalog.get(group) or {}).keys())

    for path in ROOT.glob("submissions/**/submission.json"):
        data = load(path)
        if data is None:
            continue
        check_fields(path, data, SUBMISSION_FIELDS)
        if known and data.get("assignment") not in known:
            ERRORS.append(f"{path}: assignment '{data.get('assignment')}' is not in the catalog")
        if not data.get("repoUrl") and not data.get("liveUrl"):
            ERRORS.append(f"{path}: needs a repoUrl or a liveUrl")

    for path in ROOT.glob("reviews/**/*.json"):
        data = load(path)
        if data is None:
            continue
        check_fields(path, data, REVIEW_FIELDS)
        if data.get("verdict") not in VERDICTS:
            ERRORS.append(f"{path}: verdict must be one of {sorted(VERDICTS)}")
        score = data.get("score")
        if not isinstance(score, int) or not 0 <= score <= 100:
            ERRORS.append(f"{path}: score must be an integer from 0 to 100")

    if ERRORS:
        print("Problems found:")
        for error in ERRORS:
            print(f"  - {error}")
        return 1
    print("All records valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
