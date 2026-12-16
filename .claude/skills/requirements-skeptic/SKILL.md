---
name: requirements-skeptic
description: Skeptical review of requirements, open questions, assumptions and decisions, read fresh from disk. Finds rows without a source, CONFIRMED rows that are really guesses, hidden assumptions, missed contradictions, and requirements that are really solutions. With the argument `setup` it reviews CLAUDE.md, the skills, hooks and templates instead. Use when the FDE says "challenge this", "skeptic", "review the requirements", before asking for scope sign-off, or after any /intake. Lists findings only; fixes nothing.
---

# Requirements skeptic

Findings only. No sub agents. Follow `findings-format.md` (same folder) for the fresh-eyes rules, the report and the severity scale.
Argument: none = review the engagement docs. `setup` = review the way we work (last section).

## 1. Read from disk, now
`docs/requirements.md`, `open-questions.md`, `assumptions.md`, `decisions/*`, `engagement.md`, `stakeholders.md`, `glossary.md`,
`docs/intake/*`, and every file in `inputs/` or `docs/fde-notes/` that a row cites. List them with line counts. No real rows yet: say so, and review only the structure (columns, rules).

## 2. Checks (run all; one finding per problem)
First run `python3 .claude/skills/requirements-skeptic/check.py`. It covers the mechanical part of checks 1, 2 (quote word for word, at the cited time, FDE-note sources), 3, 7 and 9
(links, priority, If no answer, Ask, closed rows, ids, counts). Take its ERRORs and WARNs as findings (cite the line), then spend your effort on what it cannot judge:
is a CONFIRMED row really the client's statement, hidden assumptions, missed contradictions, solutions posing as needs, missing topics.
1. **No source.** R row with an empty or vague source (no file, or no timestamp, page or sent date). An `ASSUMPTION` row is allowed `none: our guess, A-xxx`, but then the A row must exist. Source that points to a file or time that does not exist: open it and look.
2. **CONFIRMED that is not.** Open the cited source at the cited time. Is the quote there, word for word? Did the client say it, or did we? Is it a client statement or a question they asked? Was it said by someone who does not decide this (`stakeholders.md`)? Is the Actor the person who needs it, or just the speaker?
   A "yes" to a leading question, or a number said in passing, is `INFERRED` at best.
   **Any row, decision or answer that is CONFIRMED but cites `docs/fde-notes/` is a finding** (FDE notes are not verbatim, max INFERRED). So is an FDE note without the "FDE notes, not verbatim" header, a quote in quote marks that appears only in an FDE note, and a Q closed (ANSWERED) on an FDE note alone.
3. **INFERRED without reasoning**, or reasoning that skips a step. **ASSUMPTION** rows missing from `assumptions.md` (or the other way round).
4. **Hidden assumptions.** Words that carry a guess: "obviously", "always", "everyone", "just", "standard", "usual", "will", "by default", plus numbers, limits, days, hours and prices with no source. Also things a requirement silently needs that nobody stated (a person who does the work, a system that holds the data, a rule about who is allowed).
5. **Missed contradictions.** Compare every pair of rows with the same Actor or topic, and the intake notes against the requirements. Same term used with two meanings (`glossary.md`). Numbers that do not add up. A requirement that disagrees with a decision, or a decision that disagrees with the client's words. Check the Q rows: was each real conflict logged, or one side quietly picked?
6. **Solution, not requirement.** Names a tool, screen, app, database, schedule job, channel or "we will build". Before scope is AGREED these are rule-5 violations. If the client themselves asked for the solution, it must say so and be recorded as their constraint, with the need behind it asked as a question.
7. **Question quality.** Q row with no real owner (not in `stakeholders.md`), no default, default with no A row, a P1 that blocks nothing, a question that asks two things, an ANSWERED row with no answer source, a Blocks id that does not exist, or an R row whose "Blocked by" names a Q that is already ANSWERED.
8. **Decisions.** D row with no Q that can change it, no way to reverse, or Status CONFIRMED without a client source.
9. **Bookkeeping.** Duplicate rows, reused or skipped IDs (a gap in numbering is fine only if the row was dropped, not deleted), placeholder rows left beside real ones, links that point nowhere. Quick mechanical pass: `grep -c` the IDs per file and compare to links.
10. **Missing, not wrong.** Walk `.claude/skills/intake/gap-checklist.md` against what we have: topics that matter to this client with no R, Q or A row at all.

## 3. Report
Write and show the report as in `findings-format.md` (prefix `RS-`; a `setup` run is saved as `...-requirements-skeptic-setup.md`). Then stop.

## Reviewing the setup itself (`setup`)
Same skepticism, aimed at how we work. Read: `CLAUDE.md`, every `.claude/skills/*/SKILL.md` and its helper files, `.claude/settings.json`, `.claude/hooks/*`, every template, `.gitignore`.
Treat each rule and each skill step as a claim and check it:
1. **Rule without enforcement.** A rule that only relies on someone remembering (compare `CLAUDE.md` rules against settings and hooks). Say which rules are enforced and which are not.
2. **Contradiction.** `CLAUDE.md` against a skill, a skill against another skill, a skill against a template, a documented column list against the actual table header, a repo map that lists something that does not exist (or misses something that does).
3. **Gap in the flow.** Walk one real engagement from first client message to build: what does the FDE do at each step, which skill or file covers it, and where is nothing? Include: reaching agreement on scope, changes after scope is agreed, client answers coming back, a second input that contradicts the first, several clients or stakeholders disagreeing, who is allowed to change what, and what a person joining mid-engagement would read.
4. **Ambiguous instruction.** A step that two readers would do differently (a threshold with no number, "check" with no way to check, an id rule that fails on the first row).
5. **Unproven.** A skill or hook that has never been run on real input. List it as untested, not as broken.
6. **Hard to keep fresh.** Facts that will go stale (counts, lists, dates, file names repeated in several places).
Findings about setup files put the smallest fix to consider in "Next".
