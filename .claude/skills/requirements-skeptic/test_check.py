#!/usr/bin/env python3
"""Proves check.py catches what it claims to. Builds a tiny clean project in a temp folder, breaks one thing at a time,
and expects the matching finding. Run after any change to check.py:

    python3 .claude/skills/requirements-skeptic/test_check.py

Exit 0 = the clean project passes and every injected fault is caught.
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]

FILES = {
    "CLAUDE.md": "# test\n",
    "inputs/call.txt": (
        "Anna 00:00:10 we need lunch for fifty people every day\n"
        "Ben 00:00:25 payment is monthly, in advance\n"
        "Anna 00:01:05 skip a day is fine if told in time\n"
    ),
    "docs/stakeholders.md": "| Name | Role |\n|---|---|\n| Anna | lead |\n| Ben | books |\n",
    "docs/requirements.md": (
        "| ID | Actor | Requirement | Status | Source | Client's words / reasoning | Blocked by |\n"
        "|---|---|---|---|---|---|---|\n"
        "| R-001 | Customer | Lunch for fifty daily. | CONFIRMED | `inputs/call.txt @ 00:00:10` | Anna: \"we need lunch for fifty people every day\" | Q-001 |\n"
        "| R-002 | Customer | Pays monthly in advance. | CONFIRMED | `inputs/call.txt @ 00:00:25` | Ben: \"payment is monthly, in advance\" | Q-001 |\n"
        "| R-003 | Customer | Can skip a day. | CONFIRMED | `inputs/call.txt @ 00:01:05` | Anna: \"skip a day is fine if told in time\" | Q-001 |\n"
        "| R-004 | Customer | A guess. | ASSUMPTION | none: our guess, A-002 | none | none |\n"
    ),
    "docs/open-questions.md": (
        "| ID | Question | Type | Priority | Why it matters | Blocks | Ask (client side) | If no answer | Raised | Status | Answer + source |\n"
        "|---|---|---|---|---|---|---|---|---|---|---|\n"
        "| Q-001 | What is the cut-off? | gap | P1 | x | R-001, R-002, R-003 | Anna | A-001 | 2026-01-01 | OPEN |  |\n"
        "| Q-002 | Who signs off? | gap | P1 | x | scope sign-off | Anna | none: cannot default | 2026-01-01 | OPEN |  |\n"
    ),
    "docs/assumptions.md": (
        "| ID | Assumption | Why we assumed it | Risk if wrong | Validate with | Status |\n"
        "|---|---|---|---|---|---|\n"
        "| A-001 | Cut-off is 8am. | No answer yet to Q-001. | x | Anna | UNVERIFIED |\n"
        "| A-002 | A guess. | Our guess. | x | Anna | UNVERIFIED |\n"
    ),
    "docs/HANDOFF.md": "# Handoff\n4 R rows (0 INFERRED), 2 Q rows, 2 A rows.\n",
    "docs/engagement.md": "# Engagement\n- **Scope status:** NOT AGREED\n- **Agreed by:**\n",
    "docs/client/2026-01-01-update.md": (
        "Hi Anna,\n\n**Our questions**\n1. Anna: What is the cut-off for skipping a day?\n2. Anna: Who signs off?\n\n**What we suggest next**\nA call.\n"
    ),
    "docs/question-maps/2026-01-01-update-map.md": (
        "| # | Q-id | Asked of | What |\n|---|---|---|---|\n| 1 | Q-001 | Anna | cut-off |\n| 2 | Q-002 | Anna | sign-off |\n"
    ),
}

# name -> (file, old text, new text, (severity, code) expected)
FAULTS = {
    "R names a Q that does not list it": ("docs/open-questions.md", "R-001, R-002, R-003", "R-002, R-003", ("ERROR", "links")),
    "Q blocks an R that does not exist": ("docs/open-questions.md", "R-001, R-002, R-003", "R-001, R-002, R-003, R-009", ("ERROR", "links")),
    "R still blocked by an ANSWERED Q": ("docs/open-questions.md", "| 2026-01-01 | OPEN |  |\n| Q-002", "| 2026-01-01 | ANSWERED |  |\n| Q-002", ("ERROR", "links")),
    "P1 that blocks only one R": ("docs/open-questions.md", "R-001, R-002, R-003 | Anna", "R-001 | Anna", ("ERROR", "priority")),
    "P2 that blocks scope sign-off": ("docs/open-questions.md", "| P1 | x | scope sign-off", "| P2 | x | scope sign-off", ("ERROR", "priority")),
    "default that is neither A-id nor none:": ("docs/open-questions.md", "| A-001 |", "| TBD |", ("ERROR", "ifnone")),
    "two asks in one row": ("docs/open-questions.md", "What is the cut-off?", "What is the cut-off? And who tells the cook?", ("WARN", "ask")),
    "Ask names nobody we know": ("docs/open-questions.md", "| Anna | none: cannot default", "| Zed | none: cannot default", ("WARN", "ask")),
    "quote changed": ("docs/requirements.md", "lunch for fifty people every day\"", "lunch for sixty people every day\"", ("ERROR", "quote")),
    "quote at the wrong time": ("docs/requirements.md", "@ 00:00:25` | Ben:", "@ 00:01:05` | Ben:", ("ERROR", "quote")),
    "timestamp not in the file": ("docs/requirements.md", "@ 00:00:10`", "@ 00:09:10`", ("ERROR", "quote")),
    "CONFIRMED resting on FDE notes": ("docs/requirements.md", "`inputs/call.txt @ 00:00:10`", "`docs/fde-notes/a.md @ point 1`", ("ERROR", "source")),
    "source file does not exist": ("docs/requirements.md", "inputs/call.txt @ 00:00:10", "inputs/other.txt @ 00:00:10", ("ERROR", "source")),
    "ASSUMPTION row without an A row": ("docs/requirements.md", "none: our guess, A-002", "none: our guess, A-009", ("ERROR", "source")),
    "duplicate id": ("docs/requirements.md", "| R-004 |", "| R-003 |", ("ERROR", "table")),
    "internal id in a client draft": ("docs/client/2026-01-01-update.md", "Who signs off?", "Who signs off? (Q-002)", ("ERROR", "client")),
    "draft without a map": ("docs/question-maps/2026-01-01-update-map.md", "| 2 | Q-002 | Anna | sign-off |\n", "", ("ERROR", "map")),
    # Q-002 is named by no R row, so only the closed check can fire
    "ANSWERED with no source": ("docs/open-questions.md", "| none: cannot default | 2026-01-01 | OPEN |  |", "| none: cannot default | 2026-01-01 | ANSWERED | Anna said so on a call |", ("ERROR", "closed")),
    "id mentioned that has no row": ("docs/HANDOFF.md", "4 R rows", "4 R rows, see Q-099,", ("ERROR", "ids")),
    "HANDOFF count out of date": ("docs/HANDOFF.md", "4 R rows", "9 R rows", ("WARN", "counts")),
    "AGREED while a P1 is open": ("docs/engagement.md", "NOT AGREED", "AGREED", ("ERROR", "scope")),
}


def build(dest, edits=()):
    for name, text in FILES.items():
        p = dest / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    conv = dest / ".claude/skills/intake"
    conv.mkdir(parents=True, exist_ok=True)
    shutil.copy(ROOT / ".claude/skills/intake/convert.py", conv / "convert.py")
    for f, old, new in edits:
        p = dest / f
        t = p.read_text(encoding="utf-8")
        if old not in t:
            raise SystemExit(f"test setup: '{old[:40]}' not in {f}")
        p.write_text(t.replace(old, new, 1), encoding="utf-8")


def findings(dest):
    out = subprocess.run([sys.executable, str(HERE / "check.py"), "--root", str(dest)], capture_output=True, text=True)
    got = set()
    for line in out.stdout.splitlines():
        m = re.match(r"(ERROR|WARN|INFO)\s+(\w+)\s", line)
        if m:
            got.add((m.group(1), m.group(2)))
    return got, out


def main():
    bad = []
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp) / "clean"
        build(base)
        got, out = findings(base)
        noisy = {g for g in got if g[0] != "INFO"}
        if noisy or out.returncode != 0:
            bad.append(f"clean project should give no ERROR or WARN, got {sorted(noisy)}\n{out.stdout}")
        for name, (f, old, new, expect) in FAULTS.items():
            d = Path(tmp) / re.sub(r"\W+", "_", name)
            build(d, [(f, old, new)])
            got, _ = findings(d)
            if expect not in got:
                bad.append(f"fault not caught: {name} (wanted {expect}, got {sorted(got)})")
    print(f"clean project + {len(FAULTS)} injected faults checked; {len(bad)} problem(s)")
    for b in bad:
        print(" -", b)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
