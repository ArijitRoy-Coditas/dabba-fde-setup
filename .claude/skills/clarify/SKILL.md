---
name: clarify
description: Log ONE open question for the client in docs/open-questions.md, with who should answer, why it matters, what it blocks, and what we will assume if nobody answers. Use when the FDE says "we need to ask", "add a question", "clarify", or when something unclear, contradictory or missing comes up outside /intake. Do not decide it ourselves; ask.
---

# Clarify

One question, one row. Unclear means ask, not decide. No sub agents. No solutions or design.

## 1. Gather
- `docs/open-questions.md`, `docs/stakeholders.md`, `docs/assumptions.md`, `docs/requirements.md`.
- Today's date: `date +%F`.
- Duplicate check: if the SAME question exists, update it (add the new source or blocked R-id). A different question, even on the same topic, is a new row: one ask per row.

## 2. Fill the five fields
| Field | Rule |
|-------|------|
| Question | ONE question, plain words, answerable in a line. A second thing to ask is a second row. Quote the client if they said something unclear (the fix for a transcription error in square brackets). |
| Type + Priority | See `formats.md`. P1 = scope sign-off or 3+ requirements, P2 = one or two, P3 = none. |
| Why it matters + Blocks | What goes wrong if we guess wrong. Blocks = R-ids, or `scope sign-off`. |
| Ask | A name that exists in `stakeholders.md`. None fits: write `UNKNOWN owner` and tell the FDE. Never invent a name. |
| If no answer | A proposed default (A-id), cheap to change, only where we would otherwise be blocked. Or `none: <reason>`: many questions have no sensible default. |

Ask the FDE one short question only if the Ask person is truly unknowable. Otherwise do not stop.

## 3. Write
- Next Q-id: highest ID in the first column of the table rows (dropped and answered count). Placeholder rows (text starts with `Example`) and example IDs in other files (`HANDOFF.md`) do not count.
  `grep -oE '^\| Q-[0-9]+ \| [^|]*' docs/open-questions.md | grep -v '| Example' | sort | tail -1`. No real row yet: the first one is `Q-001`. Never reuse.
- Add the row to `open-questions.md` (format in `formats.md`). The placeholder row (starts with `Example`) is replaced by the first real row; delete it, do not keep both.
- If there is a default: add the matching A-row to `assumptions.md` and put its A-id in the Q row's "If no answer".
  No default: write `none: <reason>` and add no A row. If the default would cut against a CONFIRMED R row, say so in the A row and in that R row.
- Add the Q-id to "Blocked by" on the R-rows it blocks.
- Run `python3 .claude/skills/requirements-skeptic/check.py --quiet`: links and priority must be clean.

## 4. Finish
Show the new Q row and A row (if any). If we are already acting on the default to unblock work, say: run `/decision`.
