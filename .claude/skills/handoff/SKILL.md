---
name: handoff
description: End-of-session handoff. Rewrites docs/HANDOFF.md (current state, under 40 lines), adds a dated entry to docs/session-log.md, then reminds the user to run /export-conversation and shows uncommitted files. Use when the user says "handoff", "wrap up the session", or invokes /handoff.
---

# Handoff

Run this before closing a session. Do not use sub agents. Do not commit.

## 1. Gather (read, do not guess)
- `docs/HANDOFF.md`, `docs/engagement.md` (scope status), `docs/open-questions.md`,
  `docs/requirements.md`, `docs/assumptions.md`, `docs/decisions/`, top of `docs/session-log.md`.
- The latest report of each reviewer in `docs/reviews/`: findings whose "Decisions on findings" row is empty or `DEFERRED` are still open.
- Run `python3 .claude/skills/requirements-skeptic/check.py`. Take every count in HANDOFF from its first line, never from memory, and list any ERROR still open under "Where we are".
- The question maps in `docs/question-maps/`: a draft not sent yet, or one sent with no replies yet, is a Next step (the map says which answer closes which Q row).
- This conversation, and `git status --short` / `git diff --stat` for what changed.
- Today's date: run `date +%F`. Do not invent dates, names, numbers or IDs.

## 2. Rewrite `docs/HANDOFF.md` (max 40 lines)
It is current state only, not history (history goes in the session log). Use these sections:

```
# Handoff
- **Last updated:** YYYY-MM-DD (session N) · **Scope status:** NOT AGREED / AGREED (date)

## Where we are
2 to 4 lines.

## Decided
- D-0001 one line each (also defaults taken, which still need client confirmation)

## Next steps
1. numbered, most important first

## Stuck on
| What | Waiting for (name/role from stakeholders.md) | Ref |
|------|------------------------------------------------|-----|
```

- Cite IDs (`R-`, `Q-`, `D-`, `A-`) instead of repeating their content.
- Keep still-true known gaps as one line each under "Where we are". Drop anything resolved.
- Open review findings: say how many HIGH and MED are open and which report holds them, under "Where we are" (and a Next step if a HIGH is open).
- If something is empty, write `none`.
- Check with `wc -l docs/HANDOFF.md`. If over 40, trim. Do not finish while over.

## 3. Session log
Add a new row at the top of the table in `docs/session-log.md` (newest first), same columns:
`# | Date | What we did | Outputs / files | Next`. The number is the previous top number + 1.
Replace the example row only if it is still the placeholder (`YYYY-MM-DD`); never delete real rows.

## 4. Finish
Tell the user, in this order:
1. One line: HANDOFF.md rewritten (N lines) and the session log entry added.
2. Reminder: **run `/export-conversation` now**, then commit.
3. Run `git status --short` and show the output (what is not committed yet).
   Note that the export adds a new file in `conversation/`, so run `git status` again after it.
