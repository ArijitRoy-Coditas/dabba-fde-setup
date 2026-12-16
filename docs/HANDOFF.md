# Handoff

_Updated at the end of every session. The next session reads this first._

- **Last updated:** YYYY-MM-DD (session N)
- **Scope status:** NOT AGREED / AGREED (date)

## Where we are
One short paragraph.

## Next steps
1. Example: send questions Q-001 to Q-003 to the client contact

## Blocked on
| What | Waiting for | Ref |
|------|-------------|-----|
| Example: pricing rules | Answer from client finance lead | Q-001 |

## Known gaps
- **Bash bypass (setup, session 1):** deny rules in `.claude/settings.json` block the Read/Edit/Write tools only.
  A Bash command (e.g. `sed -i` on `inputs/`, `cat .env`) is not blocked. Close with a hook in the next session.

## Decisions taken by default (need client confirmation)
| ID | Default | Ref |
|----|---------|-----|
| D-0001 | Example default | `decisions/0001-example.md` |

## Files changed this session
- Example: `docs/requirements.md` (added R-001 to R-004)
