# Handoff
- **Last updated:** 2026-12-17 (session 7) · **Scope status:** NOT AGREED

## Where we are
Session 7 was setup work, no new client input. Done from the feedback file: S-8 `check.py` (+ `test_check.py`), S-5, S-2 (guard rewritten, `test_guard_bash.py`), S-1 `convert.py`, S-3, S-4, S-6, S-9 map in a file. The rest (S-7, S-10 to S-15, rest of S-9) is backlog in `docs/reviews/2026-12-17-setup-test-feedback.md`.
Client facts unchanged: 31 R rows (9 INFERRED), 41 Q rows (41 open, 19 P1), 27 A rows, no D rows. No client answer yet.
`check.py` on the Dabba docs: 0 ERROR, 27 WARN. The 6 quote and citation errors were fixed this session (Q-020, Q-023, R-008, R-023, R-030). WARN = 27 rows with more than one ask (S-6), not split yet: engagement work, not setup. Links, priority, ids, counts are clean.
Reviews still open: 0 HIGH, 2 MED (skeptic RS-10, RS-13), 3 LOW (skeptic RS-23, client-reader CR-6, CR-10).
Client draft `docs/client/2026-12-17-update.md`: not sent. Placeholders: reply date, FDE name. Map: `docs/question-maps/2026-12-17-update-map.md`.
Known gaps: FDE name, start date, call date, who Vandith is, name spelling. Nobody who cooks, rides or orders was on the call (RS-13). Older setup review (`2026-12-16-requirements-skeptic-setup.md`): 1 HIGH (RS-3, build phase), accepted for now.

## Decided
none. The 27 defaults in `assumptions.md` (A-001 to A-027) are our guesses, none confirmed. Setup choices are in the feedback file's Decisions table.

## Next steps
1. FIRST, next session: split the multi-ask question rows (27 of them, listed by `check.py`) into one-ask rows. Each new part gets its own id and Blocks; the old row keeps its id and its first ask. Update "Blocked by" on the R rows, and the question map if a draft question changes. Then run `check.py`.
2. FDE: fill date and name in the client draft, send it, then fill `Sent:` in the map. When replies come: save in `inputs/`, run `/intake` (it closes Q rows via the map).
3. FDE: tell us the FDE name, call date, who Vandith is, name spelling. Then fill `docs/engagement.md` (FDE, Started).
4. Book the second call (pricing, the cut-short part). Consider a short call with two cooks, a rider and a customer (RS-13).
5. Run `/export-conversation`, then FDE commits and pushes, including `conversation/`, `.claude/` and `docs/question-maps/`.
6. Later: the backlog (S-7, S-10 to S-15), and how the build phase works (RS-3) after scope is AGREED.

## Stuck on
| What | Waiting for (name/role from stakeholders.md) | Ref |
|------|------------------------------------------------|-----|
| Deadline, 15 or 50 cooks, cut-off, refund or credit | Aniruddha, Rahul | Q-019, Q-018, Q-001, Q-002 |
| How a cook tells Dabba she cannot cook | Rahul | Q-036 |
| Who signs off scope, and everyone's title | Aniruddha | Q-032 |
| FDE name, call date, Vandith, name spelling | FDE | none |
| Client terms on storing their data | FDE to ask the client | setup review RS-7 |
