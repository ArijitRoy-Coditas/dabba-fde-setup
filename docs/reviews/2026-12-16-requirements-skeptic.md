# Review: requirements-skeptic · 2026-12-16
- **Target:** the first real intake of `inputs/dabba-discovery-call.docx` (R-001 to R-031, Q-001 to Q-032, A-001 to A-027, stakeholders, glossary, engagement, intake note) · **Scope status at review time:** NOT AGREED
- **Files read:** `docs/requirements.md` (40 lines), `docs/open-questions.md` (41), `docs/assumptions.md` (33), `docs/engagement.md` (32), `docs/stakeholders.md` (20), `docs/glossary.md` (20), `docs/intake/dabba-discovery-call.md` (54), `docs/intake/dabba-discovery-call.transcript.md` (83, the text copy of the cited docx; every cited quote was checked against it by script, word for word and by timestamp line)
- **Not reviewed:** `docs/decisions/` (only the template, no D rows), `docs/fde-notes/` (empty). The docx itself was read through its text copy, not opened in Word.

## Findings
| ID | Severity | Where | Finding | Evidence (quote) | Next |
|----|----------|-------|---------|------------------|------|
| RS-1 | HIGH | `requirements.md:17` R-008 vs `assumptions.md:23` A-017 | R-008 reads as a promise that meals fit allergy needs. The client only listed the needs. Our own A-017 says no allergy guarantee. If R-008 goes into a client draft we promise something nobody agreed to, on a health matter. | R-008: "get meals that fit those needs" · A-017: "does not promise there is no allergy risk" · client: "some have [allergies], like peanut and all." | Reword R-008 to what was said (customers have these needs). Q-016 (Aniruddha, Rahul) decides who is responsible and what is promised. |
| RS-2 | MED | `requirements.md:39` R-030 | Marked CONFIRMED, but the row itself says the numbers disagree. Rahul's "fifty" and "that's what I said" make even the 2,000 a number said in passing. At best INFERRED. | "The number of cooks is not agreed (15 or 50)" · "Only the 2,000 is used here." | Mark INFERRED until Q-018 is answered (Aniruddha, Rahul). |
| RS-3 | MED | `assumptions.md:10` A-004 vs `requirements.md:19` R-010 | The default for Q-004 breaks a CONFIRMED promise: it says the capacity cap wins and customers get compensated, while the client said the guarantee "is the promise". The R row does not point to the A row. | A-004: "the capacity limit wins and the customer is compensated" · R-010: "guaranteed [lunch] every working day. that is the promise" | Keep it as a guess only if R-010's Blocked by shows it; the client chooses (Q-004, Aniruddha and Rahul). |
| RS-4 | MED | `requirements.md:35` R-026 vs `assumptions.md:22` A-016 | R-026 is CONFIRMED although the client said it is not decided and "something, like a reward" is vague. A-016 then assumes the opposite (no reward at launch). | R-026: "Only the wish is confirmed." · A-016: "There is no reward for bringing a friend in the first release." | Mark R-026 INFERRED. Q-015 (Aniruddha): is there a reward at launch at all? |
| RS-5 | MED | `requirements.md:20` R-011 | The requirement text adds "without staff phoning other cooks by hand". Rahul only described the pain. Aniruddha's "the system should just handle" is on a different line (02:27) that the Source cell does not cite. | R-011: "handled without staff phoning other cooks by hand" · Source `@ 02:14` | Cite both lines and drop what the client did not say. Q-006 (Rahul, Aniruddha) asks what outcome they want. |
| RS-6 | MED | `stakeholders.md:5` | "Said he decides" is not what Aniruddha said. He said "we". The table claims decision rights we have no evidence for. | "Said he decides: cook payment and prices, commission, free trial, compensation ... (all as 'we')" | Reword to "spoke for Dabba on ... (said 'we')". Q-032 asks who decides. |
| RS-7 | MED | `requirements.md:15, 28, 32, 39, 40` (R-006, R-019, R-023, R-030, R-031) and `intake/...md:51` | Actor "Founder" is a title we invented. `stakeholders.md:5` says "Role not stated". | R-006 Actor: "Founder" · stakeholders: "Role not stated. Led the call" | Use "Aniruddha (role not stated)" as the Actor, or a neutral role like "Dabba management" until Q-032 is answered. |
| RS-8 | MED | `requirements.md:40` R-031 | The client's own solution (four apps) is recorded as theirs, correctly. But no question asks the need behind it, which check 6 requires. Q-021 and Q-022 only ask side details. | R-031: "This is the client's own proposed solution" · Q-021: "What does finance need to see at month end" | New question for Aniruddha: what must be different for customers, cooks, riders and Rahul's team after launch? |
| RS-9 | MED | `open-questions.md:11, 12, 30` vs `requirements.md:10, 36, 38` | Three Q rows block R rows that do not list them back. The link is our audit trail. | Q-002 Blocks "R-001, R-002, R-003, R-007, R-029" vs R-001 Blocked by "Q-007, Q-009, Q-012". Q-003 blocks R-027 but R-027 lists "Q-010, Q-011". Q-021 blocks R-029 but R-029 does not list Q-021. | Add Q-002 to R-001, Q-003 to R-027, Q-021 to R-029. |
| RS-10 | MED | `open-questions.md:10, 13, 16, 18, 28, 41` (Q-001, Q-004, Q-007, Q-009, Q-019, Q-032) | Questions ask several things at once. One answer cannot close the row, and the client gets a long list. | Q-009: "What does the customer pay ... Is there a delivery charge? When a cook changes a price ..." · Q-019: "By when ... why that date ... Is there a budget?" | Split into one question per row, or mark the extra parts as follow-ups the answer must cover. |
| RS-11 | MED | `requirements.md` (missing) | What the customer actually gets each day is not covered: a fixed menu from one cook, a choice each day, lunch only? Only the cook's weekly menu (R-012) and the diet needs appear. | R-012: "Cook puts up the menu for the week." No row says what a customer picks. | Ask Aniruddha: what does a subscriber choose and when, and is it lunch only? |
| RS-12 | MED | `requirements.md` (missing) | Ending is not covered: a customer who stops for good, or a cook who leaves while customers have paid a month ahead. The client says "we lost two cooks in the pilot". | R-003: "Customer can pause the subscription" is the only exit. R-014: "we lost two cooks in the pilot because of this only" | Ask Aniruddha and Rahul: what happens to a customer's prepaid month when the cook leaves, and how does a customer cancel? |
| RS-13 | MED | whole intake | Every cook, rider and customer need comes from the people who manage them. No cook, rider or customer was on the call. A-022 (cooks use a smartphone) is the riskiest guess and rests on nobody who cooks. | A-022: "Cooks have smartphones and will use the cook app themselves" | Ask the FDE whether a short call with two cooks, a rider and a customer can be arranged (client side owner: Rahul). |
| RS-14 | MED | `open-questions.md:18, 21, 22, 29, 30, 32, 38` | Priority does not follow the rule in the file header. P1 means "blocks scope sign-off or 3+ requirements". P2 means "blocks one requirement". P3 means nothing waits. | Q-009 P1 blocks "R-001, R-016" · Q-020 P1 blocks "R-022, R-031" · Q-012, Q-013, Q-021, Q-023 are P2 and block two R rows · Q-029 is P3 but blocks "R-018" | Q-009 and Q-020 should say they block scope sign-off. Re-rate Q-012, Q-013, Q-021, Q-023 to P1 or reduce their Blocks. Q-029 to P2 or drop R-018 from Blocks. |
| RS-15 | LOW | `requirements.md:14, 30, 34, 37, 39` | Source cell shows one timestamp but the row uses more than one line. | R-005 quotes Rahul at 01:06, source `@ 00:44`. R-021 uses 02:44 and 03:12, source `@ 03:12`. R-025 uses 03:33 and 03:36. R-028 uses 03:36 and 03:49. R-030 uses 04:33 and 04:36. | List every timestamp the row relies on. |
| RS-16 | LOW | `open-questions.md:12` Q-003, `assumptions.md:20` A-014 | The reason given stretches what Rahul said. He said cooks left because they were pushed past capacity. It was not about last-minute cancels or trial meals. | Q-003: "Cooks have already left the pilot over unfair load (01:51); this is a cost they carry" · A-014: "Cooks left over unfair load (01:51)." | Drop the link, or say "same kind of risk" and mark it our reading. |
| RS-17 | LOW | `assumptions.md:25` A-019 | Picks one side of a logged contradiction (50 cooks). Rule 3 says log both and do not pick one. It is labelled a default and shows the arithmetic, so the harm is small. | A-019: "we size for the higher number, 50 cooks" | Keep only if the FDE accepts it as a rule-4 default (then record it as a decision). |
| RS-18 | LOW | `assumptions.md:13, 23` A-007, A-017 | Some guesses describe how the product works, not what the client needs, which is design before scope is agreed. | A-017: "Dabba matches customers to cooks on that" · A-007: "customers rate cooks" | Rephrase as the business rule (who is responsible, who is rated), not how it is done. |
| RS-19 | LOW | `open-questions.md:28, 37-41` | Six questions have no A-row default. The format asks for one, but a default for a deadline or a sign-off person would be invented. | Q-019: "none: we cannot guess a date" · Q-032: "none: cannot default" | Accept. Tell the format that "none: reason" is allowed for Q rows that cannot be defaulted. |
| RS-20 | LOW | `engagement.md:26` | The placeholder row still sits next to a real `R-001` elsewhere, so two things are called R-001. | "R-001 | Example: what is in scope" | Leave until sign-off (the file says so), or change the placeholder ID to `R-xxx`. |
| RS-21 | LOW | `engagement.md:3, 6` | "India" is our reading, not said. The counts will go stale after the next input. | "in India (rupees, IT parks)" · "31 requirements, 32 open questions (14 are P1), 27 assumptions" | Say "probably India". Drop the counts or point to the files. |
| RS-22 | LOW | `stakeholders.md:8`, `open-questions.md:29` | We call it "the rider app". Mitul only said "the app". | stakeholders: "the rider app" · Mitul: "the app just ... hangs" | Write "an app (probably the rider's), Q-020". |
| RS-23 | LOW | `requirements.md` (all rows), the docx | The docx shows `hh:mm:ss` (00:03:21), our sources show `mm:ss` (03:21). Someone who searches the docx for "03:21" finds nothing. | intake note: "Sources in `docs/` use `mm:ss` (03:21), as CLAUDE.md says." | Setup: let CLAUDE.md say "as written in the file". The intake note already explains the difference. |
| RS-24 | LOW | `engagement.md:29` | Only one "not" has been heard. No question asks what should stay out of the first release. | "The only 'not' heard so far." | Add to the client update: what is NOT needed at launch? (Aniruddha) |

## Checked and clean
- **No source (check 1):** all 31 R rows have a file and a timestamp, and every timestamp exists in the transcript. No ASSUMPTION rows in `requirements.md`, so no `none:` sources to check.
- **Quotes word for word (check 2):** a script took every quoted segment in "Client's words" (bracket fixes and `...` removed) and found it in the transcript text. 0 of 31 rows failed. A second script checked each quote is on the line of its cited timestamp: all except the multi-line rows in RS-15.
- **FDE notes (check 2):** none used. No CONFIRMED row cites `docs/fde-notes/`.
- **INFERRED reasoning (check 3):** all 7 INFERRED rows (R-008, R-009, R-019, R-020, R-021, R-023, R-025) have a "Reasoning:" sentence. Every A row has a Q row that points to it, and every Q "If no answer" A-id exists.
- **Contradictions (check 5):** the 8 contradictions or conflicts in the intake note are all in Q rows with both sides quoted. I looked for others (pay weekly vs pay monthly, own prices vs commission, ratings vs capacity) and found none that is not already a Q.
- **Question owners (check 7):** every "Ask" name is in `stakeholders.md`. No ANSWERED rows. No "Blocks" id points to a row that does not exist.
- **Bookkeeping (check 9):** R-001 to R-031, Q-001 to Q-032, A-001 to A-027: no gaps, no duplicates. No placeholder rows in the R, Q, A, stakeholder or glossary tables.
- **Decisions (check 8):** none exist.

## Counts
HIGH 1 · MED 13 · LOW 10. Nothing was fixed. Tell me which to fix.

## Decisions on findings
| ID | Decision (FIXED / NOT FIXED / DEFERRED) | Why, and what changed |
|----|------------------------------------------|-----------------------|
| RS-1 | FIXED | R-008 reworded to what was said (no promise). Q-016 raised to P1 and now also blocks scope sign-off. |
| RS-2 | FIXED | R-030 now INFERRED, with the reasoning. |
| RS-3 | FIXED | R-010 now says A-004 is only our guess for a clash. A-004's reason says it is the opposite of the promise. |
| RS-4 | FIXED | R-026 now INFERRED and worded as a wish. A-016 stays as the default. |
| RS-5 | FIXED | R-011 cites 02:14 and 02:27 and no longer says staff must stop phoning cooks. |
| RS-6 | FIXED | `stakeholders.md` now says he spoke for Dabba ('we'), decision rights not stated. |
| RS-7 | FIXED | Actor 'Founder' replaced in R-006, R-019, R-023, R-028, R-030, R-031 (R-028 was missed in the finding). Intake note wording changed to 'management'. |
| RS-8 | FIXED | New Q-033 asks the need behind the four apps (P1). |
| RS-9 | FIXED | Q-002 added to R-001, Q-003 to R-027, Q-021 to R-029. A script now finds 0 mismatches between Q 'Blocks' and R 'Blocked by'. |
| RS-10 | DEFERRED | Splitting would double the list the client sees. The client draft asks one thing per topic. The scenario fixes added more 'Also:' parts, so this is now larger. Needs a rule in the setup (see feedback). |
| RS-11 | FIXED | New Q-034. |
| RS-12 | FIXED | New Q-035 (cook stops, customer stops). |
| RS-13 | DEFERRED | FDE decision: ask the client for a short call with two cooks, a rider and a customer. Put in HANDOFF next steps. |
| RS-14 | FIXED (partly) | Q-009 and Q-020 now say they block scope sign-off. Q-029 raised to P2. Q-012, Q-013, Q-021, Q-023 stay P2: the priority rule has no case for exactly two requirements (setup feedback). |
| RS-15 | FIXED | Source cells list every timestamp used in R-005, R-021, R-025, R-028, R-030 (R-011 under RS-5). |
| RS-16 | FIXED | Reasons in Q-003 and A-014 reworded. |
| RS-17 | NOT FIXED | A-019 stays as a labelled default. FDE decides whether to record it as a D row. |
| RS-18 | FIXED | A-007 and A-017 reworded as business rules. |
| RS-19 | NOT FIXED | Accepted. It is now 13 Q rows with 'none: reason' (setup feedback). |
| RS-20 | FIXED | Placeholder row ID changed to R-xxx. |
| RS-21 | FIXED | 'probably India'. Counts removed from `engagement.md`. |
| RS-22 | FIXED | Stakeholders and Q-020 now say 'an app that hangs' (probably the riders'). |
| RS-23 | DEFERRED | Setup change, FDE decides (see feedback). |
| RS-24 | FIXED | New Q-040 (P3). |
