# Handoff
- **Last updated:** 2026-12-16 (session 4) · **Scope status:** NOT AGREED

## Where we are
Setup only. No client material is in `inputs/` yet, so no real R-, Q-, A- or D- rows exist (all rows in `docs/` are placeholders).
The four FDE skills are built: `/intake`, `/clarify`, `/decision`, `/client-update` (in `.claude/skills/`, listed in the CLAUDE.md map).
`/clarify` and `/decision` were tested on a dummy case and removed. `/intake` and `/client-update` are **untested** (need a real input).
Table columns changed: Actor (requirements), Cares about (stakeholders), Type/Priority/Blocks/If no answer (open questions).
`docs/engagement.md` still has FDE, start date and goal empty.

## Decided
none

## Next steps
1. Put the discovery call (or first email/doc) in `inputs/`, then run `/intake <file>`. Check its output closely, it is the first real run.
2. Review the Q rows it raises, then `/client-update` to draft the ask. The FDE sends it.
3. Fill FDE, start date and goal in `docs/engagement.md`.
4. Commit this session's work (skills, doc columns, CLAUDE.md).

## Stuck on
| What | Waiting for (name/role from stakeholders.md) | Ref |
|------|------------------------------------------------|-----|
| First client input | FDE to add a file to `inputs/` | none |
