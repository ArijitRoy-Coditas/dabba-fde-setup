---
name: scenario-tester
description: Run "bad day" scenarios against the requirements, questions and decisions we have, and report where we have no answer. Covers sickness or absence, supply or capacity running out, no network or system down, last-minute changes, misuse of an offer, and two parties blaming each other. Use when the FDE says "what if", "bad day", "stress test", "edge cases", or before asking for scope sign-off. Lists findings only; fixes nothing and designs nothing.
---

# Scenario tester

Findings only. No sub agents. Follow `findings-format.md` in `.claude/skills/requirements-skeptic/` (fresh-eyes rules, report, severity). Prefix `ST-`.
We test what the client told us, not an invented business. A scenario with no matching flow in the docs is not run, it is reported.

## 1. Read from disk, now
`docs/requirements.md`, `open-questions.md`, `assumptions.md`, `decisions/*`, `engagement.md`, `stakeholders.md`, `glossary.md`, `docs/intake/*`.
List them with line counts. No real rows yet: report "no flows documented, nothing to test" as the one finding (the gap is in intake) and stop.

## 2. Build the flow list
From the files, list each flow the client described: who starts it, the steps, who else is involved, what is promised, what money or goods move.
Each flow cites the R rows it comes from. Do not add steps that nobody said.

## 3. Run the scenarios (`scenarios.md`, same folder)
For each flow, run each scenario that applies. For every one, ask the same five things and look for the answer in the files:
1. **What happens?** Is there a rule (R), a default (D, A), or nothing?
2. **Who is told, and how?**
3. **Who decides**, and what if that person is the one who is missing?
4. **Who pays or carries the loss?**
5. **What record exists** to settle a dispute afterwards?

Verdict per scenario and flow:
- `ANSWERED`: cite the R, D or A row, and quote it.
- `PARTLY`: an answer exists but a question above is left open. Say which.
- `NO ANSWER`: nothing in the docs. This is a finding.
- `ONLY A GUESS`: the answer rests on an `ASSUMPTION` or on a `DEFAULT` decision. Say so, with its id.

## 4. Findings and report
- One finding per `NO ANSWER`, `PARTLY` and `ONLY A GUESS`. `ANSWERED` goes in "Checked and clean" with the row cited.
- Severity: `HIGH` if a customer, partner or staff member would be hurt, lose money or be told something wrong; `MED` if it costs time or trust; `LOW` rare and cheap.
- "Next": the question for the client and who can answer it. Never a solution, a process design or a feature. Before scope is AGREED this is rule 5.
- Also report scenarios you could not run because the flow is missing, and which person or topic is the gap.
- Write and show the report as in `findings-format.md`. Then stop.
