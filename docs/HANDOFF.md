# Handoff
- **Last updated:** 2026-12-17 (session 6) · **Scope status:** NOT AGREED

## Where we are
First real input done: the Dabba discovery call (`inputs/dabba-discovery-call.docx`, about 5 min, cut short before pricing and the deadline). Text copy and intake note are in `docs/intake/`.
31 R rows (9 INFERRED), 41 Q rows (19 P1, all OPEN), 27 A rows (all UNVERIFIED), no D rows. No answer from the client yet.
Reviews run and fixed: skeptic, scenario-tester, money-auditor, client-reader (`docs/reviews/`). Still open: 0 HIGH, 2 MED (skeptic RS-10, RS-13), 3 LOW (skeptic RS-23, client-reader CR-6, CR-10).
Client draft: `docs/client/2026-12-17-update.md` (244 words, 5 questions). Not sent. Placeholders: reply date and FDE name. The greeting names Aniruddha and Rahul.
Known gaps: FDE name, start date and call date unknown. Who Vandith is, and how names are spelled, is unconfirmed. Nobody who cooks, rides or orders was on the call (RS-13).
Setup test result: 15 suggested changes in `docs/reviews/2026-12-17-setup-test-feedback.md`, none made yet. FDE picks.
Older open setup review (`2026-12-16-requirements-skeptic-setup.md`): 1 HIGH (RS-3, build phase after scope), 7 MED, 4 LOW. Accepted for now.

## Decided
none. The 27 defaults in `assumptions.md` (A-001 to A-027) are our guesses, none confirmed.

## Next steps
1. FDE: fill the date and name in the client draft, decide who it goes to, send. Answer map (not in the draft): 1 = Q-019, 2 = Q-018, 3 = Q-001, 4 = Q-002, 5 = Q-036.
2. When replies come: save them in `inputs/`, run `/intake` on them. It closes the Q rows it answers.
3. FDE: tell us the FDE name, the call date, who Vandith is and how names are spelled. Then fill `docs/engagement.md` (FDE, Started).
4. Book the second call (pricing and what was cut short). Consider a short call with two cooks, a rider and a customer (RS-13).
5. FDE: choose which setup changes to make from the feedback file. Highest value is S-8 (one check script).
6. Run `/export-conversation`, then commit and push, including `conversation/` and the untracked `inputs/dabba-discovery-call.docx`.
7. Later: how the build phase works (setup review RS-3), after scope is AGREED.

## Stuck on
| What | Waiting for (name/role from stakeholders.md) | Ref |
|------|------------------------------------------------|-----|
| Deadline, 15 or 50 cooks, cut-off, refund or credit | Aniruddha, Rahul (roles not stated) | Q-019, Q-018, Q-001, Q-002 |
| How a cook tells Dabba she cannot cook | Rahul | Q-036 |
| Who signs off scope, and everyone's title | Aniruddha | Q-032 |
| FDE name, call date, Vandith, name spelling | FDE | none |
| Client terms on storing their data | FDE to ask the client | setup review RS-7 |
