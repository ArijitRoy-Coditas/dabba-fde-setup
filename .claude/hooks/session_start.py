#!/usr/bin/env python3
"""SessionStart hook: print docs/HANDOFF.md and the open-question counts.

Runs on startup, resume, clear and compact. Stdout is added to the session
context. Never fails: missing files are reported, and the exit code is always 0.
"""
import os
import re
import sys
from pathlib import Path


def project_dir():
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env:
        return Path(env)
    return Path(__file__).resolve().parents[2]


def print_handoff(docs):
    path = docs / "HANDOFF.md"
    try:
        print(path.read_text(encoding="utf-8").rstrip())
    except OSError:
        print("(no docs/HANDOFF.md yet)")


def count_questions(docs):
    path = docs / "open-questions.md"
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return "Open questions: no docs/open-questions.md yet"

    status_col = 5  # fallback if the header row is not found
    counts = {"open": 0, "answered": 0, "dropped": 0}
    for line in lines:
        if not line.lstrip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells and cells[0].lower() == "id":
            lowered = [c.lower() for c in cells]
            if "status" in lowered:
                status_col = lowered.index("status")
            continue
        if not cells or not re.fullmatch(r"Q-\d+", cells[0]):
            continue
        if len(cells) > 1 and cells[1].lower().startswith("example"):
            continue  # template placeholder, not a real question
        status = cells[status_col].upper() if len(cells) > status_col else ""
        if status.startswith("ANSWERED"):
            counts["answered"] += 1
        elif status.startswith("DROPPED"):
            counts["dropped"] += 1
        else:
            counts["open"] += 1
    return (
        f"Open questions: {counts['open']} open, {counts['answered']} answered"
        f" ({counts['dropped']} dropped)"
    )


def main():
    try:
        docs = project_dir() / "docs"
        print_handoff(docs)
        print()
        print(count_questions(docs))
    except Exception as exc:  # never break session start
        print(f"(session_start hook error: {exc})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
