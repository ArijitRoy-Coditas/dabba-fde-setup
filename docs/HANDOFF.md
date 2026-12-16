# Handoff
- **Last updated:** 2026-12-16 (session 5) · **Scope status:** NOT AGREED

## Where we are
Setup only. No client material yet (`inputs/` and `docs/fde-notes/` are empty), so no real R-, Q-, A- or D- rows exist.
Ten skills in `.claude/skills/`: `/intake` (now also takes FDE notes), `/clarify`, `/decision`, `/client-update`, `/handoff`, `/export-conversation`, and four reviewers: `/requirements-skeptic`, `/scenario-tester`, `/money-auditor`, `/client-reader`.
Relayed information goes in `docs/fde-notes/YYYY-MM-DD-<topic>.md`, headed "FDE notes, not verbatim", max INFERRED. `inputs/` is client material only.
`/intake`, `/client-update` and all four reviewers are **untested** on real input. `docs/engagement.md` has FDE, start date and goal empty.
Open review findings (`docs/reviews/2026-12-16-requirements-skeptic-setup.md`): 1 HIGH (RS-3), 7 MED, 4 LOW. All accepted by the FDE for now.
**Next phase, after scope is AGREED: the build phase (RS-3).** This setup covers only the work up to agreed scope. Nothing exists yet for design, build or handover.

## Decided
none

## Next steps
1. Put the discovery call (or first email/doc) in `inputs/`. Or, if it came by voice or chat, write a FDE note in `docs/fde-notes/`. Then run `/intake <file>` and check its output closely, it is the first real run.
2. Run `/requirements-skeptic` on that output, review the Q rows, then `/client-update` and `/client-reader` on the draft. The FDE sends it.
3. Fill FDE, start date and goal in `docs/engagement.md`.
4. Commit and push this session's work, including `conversation/`.
5. Later: design how the build phase works (RS-3), and settle the deferred review items (RS-7 client data terms, RS-8 asked-status, RS-10 row statuses) once a real input shows what is needed.

## Stuck on
| What | Waiting for (name/role from stakeholders.md) | Ref |
|------|------------------------------------------------|-----|
| First client input | FDE to add a file to `inputs/` or write an FDE note | none |
| Client terms on storing their data (RS-7) | FDE to ask the client | RS-7 |
