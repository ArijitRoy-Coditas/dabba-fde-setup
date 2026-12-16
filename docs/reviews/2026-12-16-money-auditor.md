# Review: money-auditor · 2026-12-16
- **Target:** every place money moves in the Dabba discovery call, as recorded in `docs/` · **Scope status at review time:** NOT AGREED
- **Files read:** `docs/requirements.md` (40 lines), `docs/open-questions.md` (49), `docs/assumptions.md` (33), `docs/engagement.md` (32), `docs/stakeholders.md` (20), `docs/glossary.md` (20), `docs/intake/dabba-discovery-call.md` (55). All read fresh this run, after the day's fixes.
- **Not reviewed:** `docs/decisions/` (template only). No FDE notes exist, so no figure is "relayed". The client gave **no price, rate, percentage, amount or date**. The only numbers are 2,000 subscribers and 15 or 50 cooks, so nothing below sets a number.
- **Run note:** this review was not in the FDE's list for the day. CLAUDE.md says to run it whenever price, payment, refund or payout appears.

## Findings
### Ledger (evidence)
Six facts per movement: who pays · who gets it · how much · why · when · how. `unknown` is a missing fact.
| # | Movement | Who pays → who gets | How much | Why | When | How | Source |
|---|----------|---------------------|----------|-----|------|-----|--------|
| M1 | Subscription | Customer → Dabba | unknown | Monthly subscription | Month start, in advance | unknown | R-001 (A-013: online, our guess) |
| M2 | Cook payout | Dabba → cook | unknown | Meals cooked | Weekly | unknown | R-015, A-008 (guess) |
| M3 | Dabba's cut | Taken from M1 or M2 | unknown, "permission" heard | Dabba's income | Per meal | unknown | R-023 INFERRED, A-008, A-009 (guesses) |
| M4 | Cook's price | Sets M1 | unknown | Cook sets and changes her own price | Any time | n/a | R-016, A-010 (guess) |
| M5 | Rider pay | IMPLIED: Dabba → rider | unknown | Delivery | unknown | unknown | not in any R row; Q-023, A-023 (guess) |
| M6 | Delivery charge | IMPLIED: customer → Dabba | unknown, A-009 says none | Delivery | unknown | unknown | Q-009, A-009 (guess) |
| M7 | Skip or pause | Dabba → customer (refund or credit) | unknown | Pay only for what you get | After an in-time change | unknown | R-002, R-003, R-007, A-002 (guess) |
| M8 | Food already bought, late change | IMPLIED: unknown → cook | unknown | Cook bought food | After cut-off | unknown | Q-003, A-003 (half guess) |
| M9 | Free trial meals | IMPLIED: Dabba or cook pays the cook | unknown | New customers' trial | Trial days | unknown | R-024, Q-013, A-014 (guess) |
| M10 | Friend reward | IMPLIED: unknown → customer | unknown, undecided | Referral | unknown | unknown | R-026, A-016 (guess: none at launch) |
| M11 | Compensation | The one who made the mistake → customer | unknown | Late, wrong or missing food | After the case | unknown | R-027, R-028, A-011 (guess) |
| M12 | Lost steel boxes | IMPLIED: Dabba pays | unknown, "so many" | Boxes not returned | Ongoing | n/a | R-019, A-024 (guess) |
| M13 | Replacement cook | IMPLIED: unknown pays any price difference | unknown | Cook could not cook | That day | unknown | R-011, Q-006 |
| M14 | Fees and tax | IMPLIED: unknown | unknown | Payment and tax | unknown | unknown | Q-012 |
| M15 | Month-end tally | n/a | "every rupee" | Books must tally | Month end | n/a | R-029 |

| ID | Severity | Where | Finding | Evidence (quote) | Next |
|----|----------|-------|---------|------------------|------|
| MA-1 | HIGH | M5, M6 · check 1 (in against out) | Delivery cost has no owner. Riders are a real cost, but the client did not mention paying them. Our guess puts it on Dabba and says there is no delivery charge, while Dabba's cut is unknown. We cannot say if one customer-month covers cook, rider and Dabba. | A-023: "Riders are paid by Dabba out of its own income." · A-009: "No separate delivery charge." · Q-023: "Rider pay is not in Shatakshi's list" | Q-023 (Mitul, Shatakshi) is open. Add to it the ask: is delivery paid for by the customer, the cook, or Dabba? |
| MA-2 | HIGH | M8 · check 3 | Food already bought by a cook, then the customer cancels late. The client's own principle says the customer pays only for what they get, the cook cannot carry it, and nobody said who does. | R-007: "Customer pays only for what they actually get." · A-003: "Who covers the cook's food cost on a late change is not assumed." | Q-003 (Aniruddha, Rahul) is open. |
| MA-3 | HIGH | M11 · check 4 | "Whoever made the mistake" covers only a mistake. A sick cook, a sick rider, a festival or a dead network is nobody's mistake, and the compensation then has no payer. | R-028: "Whoever made the mistake bears the cost of the compensation." · Q-037: "who bears the cost of compensation when nobody made a "mistake"?" | Add to Q-011 (Aniruddha): when nobody made a mistake, who pays? |
| MA-4 | HIGH | M7 · checks 5 and 7 | Customers pay a month in advance and also "only pay for what they get". Our guess turns a skipped day into credit. Nothing says whether credit can be paid back, runs out, or goes when the customer cancels or the cook leaves. Dabba holds this money and the books must tally. | R-001: "the money is paid in advance." · R-007: "Customer pays only for what they actually get." · A-002: "kept as credit for the customer, not paid back" | Q-002 and Q-035 (Aniruddha) are open. Add to Q-002: can credit be paid back, does it expire, what happens on cancel? |
| MA-5 | HIGH | M12 · check 1 (in against out) | Boxes are being lost now and no one owns the loss. No number of boxes, no price, no deposit. | R-019: "Today many are being lost." · A-024: "customers pay no deposit." | Q-024 (Mitul) is open. Add: what do the lost boxes cost so far? |
| MA-6 | HIGH | M2, M7, M11 · check 6 (payout against delivery) | A cook cooks a meal that is not delivered (rider failed, customer not there, refused). Is she paid, and is the customer charged? If the customer is not charged and the cook is paid, Dabba pays for nothing. The two rules are not tied together anywhere. | R-015: "Cooks are paid weekly." · R-007: "Customer pays only for what they actually get." · A-008: "on delivered meals" (a guess) | New question: is a cook paid for a meal that was cooked but not delivered or refused, and is the customer charged in that case? (Aniruddha, Shatakshi) |
| MA-7 | MED | M3 · check 6 | Dabba's cut: which meals earn it? Delivered ones only is our guess. Trial, replacement-cook and compensated meals are not covered. The word itself was heard as "permission". | R-023: "The word was heard as "permission" (MED confidence)." · A-008: "a percentage of the cook's price on delivered meals" | Q-008 (Aniruddha) is open. Add: do trial, replacement and compensated meals earn a cut? |
| MA-8 | MED | M9 · check 5 | Free trial: the length is unknown, and one person used it four times. The cook's cost is only our guess on Dabba. No limit on trial meals per person. | R-024: "Length not said." · A-014: "Dabba pays the cook the full price for free-trial meals." | Q-013, Q-014 (Aniruddha) are open. |
| MA-9 | MED | M13 · check 3 | Replacement cook: who pays any difference in price, since each cook sets her own price. | R-016: "Cooks set and change their own prices." · Q-006: "Who pays any price difference?" | Q-006 (Rahul, Aniruddha) is open. |
| MA-10 | MED | M4 · check 7 | A cook changes her price while customers have prepaid the month. Payouts are weekly. Which price applies to which week is a guess. | R-016: "Cooks set and change their own prices." · A-010: "Months already paid keep the old price." | Q-009 (Aniruddha) is open. |
| MA-11 | MED | M1 · check 7 | A monthly payment fails. Meals may continue to be cooked and paid for by someone. | Q-012: "What happens when a monthly payment fails?" | Q-012 (Shatakshi) is open. Ask whether service continues, and who pays if it does. |
| MA-12 | MED | M14 · check 8 | Nobody said who bears payment fees or tax, or if prices are shown with tax. | Q-012: "Are taxes added?" | Q-012 (Shatakshi). Add: who bears fees, and are shown prices with or without tax? |
| MA-13 | MED | M11 · check 4 | Compensation has no limit and no approver. "fairly" could cost more than the meal. Our cap at the meal price is a guess. | R-027: "the customer is compensated, fairly." · A-011: "is at most the price of that meal" | Q-010 (Aniruddha) and Q-039 (Shatakshi) are open. Add to Q-010: is there a maximum per case? |
| MA-14 | MED | all · check 10 (records) | The records that prove money are thin. A delivery counts when the rider says so, a refund has no named approver, and the books have no tool named. | A-026: "A delivery is treated as done when the rider says so." · Q-028: "What does she use today" | Q-026, Q-028, Q-039 are open. |
| MA-15 | MED | R-030 · check 1 (numbers agree) | The launch numbers differ by a factor of three in meals per cook: 2,000 ÷ 15 = 133 each, 2,000 ÷ 50 = 40 each. Payout and capacity sizes depend on which. | Q-018: "15 cooks for 2,000 subscribers is about 130 each" | Q-018 (Aniruddha, Rahul) is open. |
| MA-16 | LOW | M10 · check 5 | Friend reward: payer and amount unknown. Our guess is none at launch. | A-016: "There is no reward for bringing a friend in the first release." | Q-015 (Aniruddha) is open. |
| MA-17 | LOW | all · check 9 | Currency is rupees (Shatakshi said "every rupee"). No rounding rule, no minimum or maximum, no credit expiry, no limit anywhere. | R-029: "every rupee" | Add to Q-012: any minimum or maximum amounts, and how are small amounts rounded? (Shatakshi) |

## Checked and clean
- **Who pays first (check 7):** the customer pays first, the cook waits for the weekly payout. R-001 and R-015 say so. What is not clean is what happens to prepaid money (MA-4).
- **Currency (check 9):** rupees, from Shatakshi's own word. Nothing else to check.
- **Records for the month end (check 10):** the client states the need (R-029). The gaps are in MA-14.
- **FDE-note figures:** none exist.

## Counts
HIGH 6 · MED 9 · LOW 2 (the ledger rows are evidence, not findings). Nothing was fixed. Tell me which to fix.

## Decisions on findings
| ID | Decision (FIXED / NOT FIXED / DEFERRED) | Why, and what changed |
|----|------------------------------------------|-----------------------|
| MA-1 | FIXED | Q-023 now also asks who pays for delivery. |
| MA-2 | NOT FIXED | Nothing to add. Q-003 (P1) already asks this. |
| MA-3 | FIXED | Q-011 now also asks who pays when nobody made a mistake. |
| MA-4 | FIXED | Q-002 now also asks about paying credit back, expiry and cancel. |
| MA-5 | FIXED | Q-024 now also asks the cost of lost boxes. |
| MA-6 | FIXED | New Q-041 (P1), linked to R-007, R-015, R-027. |
| MA-7 | FIXED | Q-008 extended (which meals earn a cut). |
| MA-8 | NOT FIXED | Nothing to add. Q-013 and Q-014 already ask this. |
| MA-9 | NOT FIXED | Nothing to add. Q-006 already asks this. |
| MA-10 | NOT FIXED | Nothing to add. Q-009 already asks this. |
| MA-11 | NOT FIXED | Nothing to add. Q-012 already asks whether meals continue. |
| MA-12 | FIXED | Q-012 now asks who bears fees and about prices with tax. |
| MA-13 | FIXED | Q-010 now asks about a maximum per case. Q-039 covers the approver. |
| MA-14 | NOT FIXED | Covered by Q-026, Q-028, Q-039. |
| MA-15 | NOT FIXED | Nothing to add. Q-018 already asks this. |
| MA-16 | NOT FIXED | Nothing to add. Q-015 already asks this. |
| MA-17 | FIXED | Q-012 now asks about minimum and maximum amounts. Rounding was not added; it is too early (DEFERRED). |
