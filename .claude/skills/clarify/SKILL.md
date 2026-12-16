---
name: clarify
description: Log ONE open question for the client in docs/open-questions.md, with who should answer, why it matters, what it blocks, and what we will assume if nobody answers. Use when the FDE says "we need to ask", "add a question", "clarify", or when something unclear, contradictory or missing comes up outside /intake. Do not decide it ourselves; ask.
---

# Clarify

One question, one row. Unclear means ask, not decide. No sub agents. No solutions or design.

## 1. Gather
- `docs/open-questions.md`, `docs/stakeholders.md`, `docs/assumptions.md`, `docs/requirements.md`.
- Today's date: `date +%F`.
- Duplicate check: if a similar Q exists, update it (add the new source or blocked R-id) instead of adding a new one.

## 2. Fill the five fields
| Field | Rule |
|-------|------|
| Question | One question, plain words, answerable in a sentence. Quote the client if they said something unclear. |
| Type + Priority | See `formats.md`. P1 / P2 / P3 by how much it blocks. |
| Why it matters + Blocks | What goes wrong if we guess wrong. Blocks = R-ids, or `scope sign-off`. |
| Ask | A name and role that exists in `stakeholders.md`. None fits: write `UNKNOWN owner` and tell the FDE. Never invent a name. |
| If no answer | The default we will assume. It must be cheap to change. |

Ask the FDE one short question only if the Ask person or the default is truly unknowable. Otherwise do not stop.

## 3. Write
- Next Q-id: highest ID in the first column of the table rows (dropped and answered count). Placeholder rows (text starts with `Example`) and example IDs in other files (`HANDOFF.md`) do not count.
  `grep -oE '^\| Q-[0-9]+ \| [^|]*' docs/open-questions.md | grep -v '| Example' | sort | tail -1`. No real row yet: the first one is `Q-001`. Never reuse.
- Add the row to `open-questions.md` (format in `formats.md`). The placeholder row (starts with `Example`) is replaced by the first real row; delete it, do not keep both.
- Add the matching A-row to `assumptions.md` for the default, and put its A-id in the Q row's "If no answer".
- Add the Q-id to "Blocked by" on the R-rows it blocks.

## 4. Finish
Show the new Q row and A row. If we are already acting on the default to unblock work, say: run `/decision`.
