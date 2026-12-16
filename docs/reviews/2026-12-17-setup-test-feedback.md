# Setup test feedback · first real input (Dabba discovery call) · 2026-12-17
Not a reviewer report. It lists where CLAUDE.md, the skills and the hook fell short in one full run: convert, `/intake`, `/requirements-skeptic`, `/scenario-tester`, `/money-auditor` (extra), `/client-update`, `/client-reader`, `/handoff`. Nothing here is changed yet. The FDE picks.
Effort: S = a line or two · M = an hour · L = a day. "Value" is my view.

## Things that broke or misled us
| ID | What happened (evidence) | Suggested change | Effort · Value |
|----|--------------------------|------------------|----------------|
| S-1 | No step or tool converts a docx (or pdf, vtt) into text. I used Python's zipfile by hand. `/intake` assumes text already exists. | Add a step 0 to `/intake` and a small script `.claude/skills/intake/convert.py` (stdlib only) that writes `docs/intake/<name>.transcript.md` with the "cite the original, not this copy" header. Say it in CLAUDE.md too. | M · high |
| S-2 | The guard hook blocked two harmless commands: `unzip -p` on the docx (read-only), and a `grep` whose *pattern* contained the text `inputs/` run on another file. | Match only writes to `inputs/` (redirects, `mv`, `cp` target, `rm`, `sed -i`, `tee`), not the word. Allow read-only `unzip -p/-l`. Add a test list of allowed and blocked commands. | M · medium |
| S-3 | CLAUDE.md says timestamps are `mm:ss`. The docx has `hh:mm:ss`. Searching the docx for "03:21" finds nothing. Several R rows used 2 or 3 lines but the Source cell held one timestamp. | CLAUDE.md: "timestamp as written in the file, list every one the row relies on". | S · medium |
| S-4 | The priority rule has no case for exactly two requirements. Seven Q rows did not fit it. | "P2: blocks one or two requirements. P1: scope sign-off or three or more." | S · medium |
| S-5 | The Q format forces an A-row default. 15 of 41 questions have no sensible default (deadline, who signs off, rider pay), so I wrote "none: reason" outside the format. The 27 A rows are invented content: two reversed CONFIRMED rows (A-004, A-016), some drifted into design (A-017). Also: CLAUDE.md rule 4 says a default is a D-record, `/clarify` says it is an A-id. | Allow "none: reason" for Q rows. Defaults only where we would otherwise be blocked. An A row that reverses an R row must say so in the R row. Say once: A-row = proposed default, D-record = only when we actually proceed on it. | S · high |
| S-6 | One question, one ask is not enforced. Rows grew to 3 to 5 asks, and 20 "Also:" parts were added to 15 rows after the reviews. A single answer cannot close such a row. | Rule: one ask per row. Reviewer follow-ups become new rows. Or add a `Parts` rule: closes only when every part is answered. | M · high |
| S-7 | Intake says never guess titles, yet the R table's Actor column held "Founder" for a person whose role is "not stated" (RS-7). CLAUDE.md and the table header use "founder" as the example. | Actor = a role from `stakeholders.md`, else the person's name. Replace the "founder" example. | S · medium |
| S-8 | Two-way links and counts drift: 3 Q/R link mismatches, 7 priority mismatches, stale counts in `engagement.md`. I wrote the same checking script by hand three times (quotes word for word, quotes at the right timestamp, links). | One script `docs/check.py` or `.claude/skills/requirements-skeptic/check.py`: links both ways, ID gaps, priority against Blocks, quotes verbatim and at the cited timestamp, placeholders, leaked IDs in `docs/client/`. Run by `/intake` at the end and by the reviewers. | M · **highest** |
| S-9 | `/client-update` keeps the question-number to Q-id map "in chat only". That breaks "chat is not storage": the answers will come back in a later session. Also "at most 5 questions" has no ranking rule among 19 P1s, and the template assumes one recipient (ours had three people). | Write the map to `docs/client/.internal/<date>-map.md` (not the draft folder). Ranking rule: P1, most blocks, answerable in a line, spread over people. Template: allow "To: A and B" and a line per person. | S · high |
| S-10 | Reviewers repeat each other and the Q list. 3 of 24 scenario findings and 8 of 17 money findings were pure repeats of an existing question, and 15 more scenario findings only added a part to one. It buries the new gaps. | Add a verdict `ASKED` (question exists): listed in one line, not a finding. Findings only for missing questions or missing parts. | S · medium |
| S-11 | A cut-short input has no handling. The call ended before pricing and the deadline. We logged 41 questions from 5 minutes. Nobody says "this input was partial". There is no list of things only the FDE can answer (FDE name, call date, who Vandith is, name spelling). | `/intake`: add "Not covered by this input" to the note, and a short list "FDE to answer" (kept in HANDOFF or `docs/fde-notes`). Suggest the top 5 for the next update, so the list the client sees is short. | M · high |
| S-12 | `stakeholders.md` is client side only. Vandith (our side?) has no place, nor does the call date or our FDE name. | Add "Our side on the call" and "Date of call" lines to the intake note and `engagement.md`. Let `/intake` fill Started from the call date once known. | S · medium |
| S-13 | CLAUDE.md says run `/money-auditor` whenever money appears. The day's plan left it out. It found 6 HIGH. | Make `/requirements-skeptic` end with "Reviewers whose trigger fired but not run: ...". | S · medium |
| S-14 | "Fix whatever is valid" has no flow. I fixed, then filled the Decisions table by hand, and wrote one wrong row (CR-7 "trimmed" when the draft had grown). | Reviewer skills: after fixes, re-run the mechanical checks (S-8) and only then fill the Decisions table. | S · medium |
| S-15 | Every Ask cell repeats "Aniruddha (role not stated)" 40 times. Clutter. | Ask = name only. The role lives in `stakeholders.md`. | S · low |

## What worked (keep)
- The reviewers found real faults the intake missed: an allergy promise in R-008 (HIGH), three broken Q/R links, a made-up title, defaults that reversed CONFIRMED rows, two CONFIRMED rows that were guesses.
- "Quote at the cited time" turned out checkable by script: 0 of 31 quotes were wrong.
- `/client-reader` caught the one-recipient problem and the unclear "credit" before the FDE saw it.
- Separating the converted copy (`transcript.md`) from the intake note kept sources pointing at the original.

## Decisions on suggestions
Decided 2026-12-17 (session 7). The FDE picked S-8, S-5, S-2, S-1, S-3, S-4, S-6 and the map part of S-9. The rest is backlog.

| ID | Decision (DO / DO NOT / LATER) | Note |
|----|--------------------------------|------|
| S-1 | DO (done) | `.claude/skills/intake/convert.py`: docx, pdf, vtt, srt, txt, md, eml. Prints what it could not carry over (tables, comments, images, scanned pages). `/intake` step 0 and a line in CLAUDE.md. Tested on the Dabba docx: body identical to the hand-made copy. Also tested on a generated pdf and a vtt. Not covered: xlsx, pptx, scanned pdf (it stops and says so). |
| S-2 | DO (done) | `guard_bash.py` rewritten: parses quotes and redirects, resolves real paths, follows `cd`, blocks writes to `inputs/` only. `unzip -p/-l`, `pdftotext`, greps with `inputs/` in the pattern now pass. Unknown interpreters (python and others) with an inputs path or text still fail closed. Our two scripts are allowed by path. `test_guard_bash.py`: 35 allowed, 47 blocked. |
| S-3 | DO (done) | CLAUDE.md rule 1, `/intake` and `intake/formats.md`: timestamp as written in the file, list every one the row relies on. The 31 old R rows keep `mm:ss` (`check.py` matches on seconds and reports them as INFO). `check.py` shows 3 R rows that miss a timestamp they rely on (R-008, R-023, R-030). |
| S-4 | DO (done) | P2 = one or two requirements. In `clarify/formats.md`, `clarify/SKILL.md`, the `open-questions.md` header. `check.py` tests it: 0 mismatches in the current rows. |
| S-5 | DO (done) | "If no answer" may be `none: reason`; propose a default only where blocked; A row = proposal, D record = only when we proceed (CLAUDE.md rule 4, `clarify`, `decision`). An A row that reverses a CONFIRMED row must say so in that R row. Not done: A-004 and A-016 were not changed. |
| S-6 | DO (done) | One ask per row: CLAUDE.md rule 3, `clarify`, `intake`, `findings-format.md` (a reviewer's new question is a new Q row). `check.py` warns on rows with more than one question mark or an "Also:" part: 27 of the 41 rows. Not done: splitting those rows (it creates new IDs; FDE decides). |
| S-7 | LATER | Backlog. |
| S-8 | DO (done) | `.claude/skills/requirements-skeptic/check.py` plus `test_check.py` (a clean project and 21 injected faults, all caught). Called from `/intake`, `/clarify`, `/client-update`, `/handoff` and all four reviewers (`findings-format.md`). Checks: table structure, links both ways, priority, If no answer, Ask, one ask per row, sources, quotes word for word and at the cited time, closed rows, client drafts (leaked ids, length, tables, placeholders), question maps, ids with no row, decisions, counts, scope. |
| S-9 | DO (map only) | The map is a file: `docs/question-maps/<draft-name>-map.md`, made in `/client-update` step 4, checked by `check.py`. First one: `2026-12-17-update-map.md`. I did not use `docs/client/.internal/`: that sits inside the folder `/client-reader` reads. LATER: ranking rule among P1s, template for several recipients. |
| S-10 | LATER | Backlog. |
| S-11 | LATER | Backlog. |
| S-12 | LATER | Backlog. |
| S-13 | LATER | Backlog. |
| S-14 | LATER | Backlog. |
| S-15 | LATER | Backlog. |
