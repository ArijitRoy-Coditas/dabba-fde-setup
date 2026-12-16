# Review: scenario-tester · 2026-12-16
- **Target:** the flows in the Dabba discovery call, run against six bad-day scenarios plus the optional ones that fit · **Scope status at review time:** NOT AGREED
- **Files read:** `docs/requirements.md` (40 lines), `docs/open-questions.md` (41), `docs/assumptions.md` (33), `docs/engagement.md` (32), `docs/stakeholders.md` (20), `docs/glossary.md` (20), `docs/intake/dabba-discovery-call.md` (54). All were read fresh from disk this run; none changed since (timestamps checked, only the skeptic report was added).
- **Not reviewed:** `docs/decisions/` (template only, so no D rows can answer anything). `docs/fde-notes/` (empty).

## Flows the client described (from the R rows, nothing added)
| Flow | Steps as said | R rows |
|------|---------------|--------|
| F1 Subscribe and pay | Customer finds a cook nearby, subscribes monthly, pays in advance; new customers get a trial | R-001, R-024 |
| F2 Skip, pause, redirect | Customer tells Dabba "in time"; not too strict | R-002 to R-006 |
| F3 The daily meal | Cook plans the week and her limit; riders collect from several kitchens, deliver before lunch; boxes come back | R-010, R-012 to R-014, R-018 to R-021 |
| F4 Cook cannot cook | Sick, gas finished or festival; customer still eats; handled by the system | R-011 |
| F5 Late, wrong or missing food | Customer compensated fairly; whoever made the mistake pays | R-027, R-028 |
| F6 Trial and friend reward | One trial per person; friend reward undecided | R-024 to R-026 |
| F7 Cook pay and prices | Paid weekly; sets own prices; good and new cooks both get orders | R-015 to R-017 |
| F8 Month-end books | Every rupee tallies | R-029 |
| F9 Ops watching | Know about a problem before the customer calls | R-022 |

## Findings
Verdicts: NO ANSWER (nothing in the docs) · PARTLY (an answer exists, something left open) · ONLY A GUESS (rests on an A row).
| ID | Severity | Where | Finding | Evidence (quote) | Next |
|----|----------|-------|---------|------------------|------|
| ST-1 | HIGH | F2, scenario 1 (customer sick) · `requirements.md:15` R-006 | **PARTLY.** A customer who is ill after the cut-off has no rule. The cut-off is unknown and so is who pays for food already bought. | R-006: "A customer who falls ill that morning is the example given." · A-003: "Who covers the cook's food cost on a late change is not assumed." | Q-001, Q-003 are open (Aniruddha, Rahul). Add: who tells the cook, and when? (Rahul) |
| ST-2 | HIGH | F4, scenario 2 (capacity runs out) · `assumptions.md:10` A-004 | **ONLY A GUESS.** A cook is out and no other cook has room: the promise says lunch is guaranteed, our guess says the cap wins and nobody eats. | R-010: "Every subscriber is guaranteed lunch every working day." · A-004: "the capacity limit wins and the customer is compensated" | Q-004 is open (Aniruddha, Rahul). |
| ST-3 | HIGH | F1/F4, scenario 1 and "a partner leaves" | **NO ANSWER.** A cook is out for weeks or leaves for good while customers have paid a month ahead. No row covers a cook leaving or what happens to her subscribers' money. | R-001: "the money is paid in advance." · R-014: "we lost two cooks in the pilot because of this only" | New question: what happens to a customer's paid month when their cook stops? (Aniruddha, Rahul) |
| ST-4 | HIGH | F4/F9, scenarios 1 and 3 | **NO ANSWER.** How does Dabba learn that a cook cannot cook, and how early? Rahul says it "happens a lot". If the cook has no signal or no phone she cannot tell anyone. | R-011: "happens a lot. sick, gas cylinder finished, some festival" · R-022: "The ops team finds out about a problem before the customer calls them." · A-022: "Cooks have smartphones" | New question: today, how does a cook tell Rahul's team, and by what time? (Rahul) |
| ST-5 | HIGH | F3, scenario 1 (rider absent) | **NO ANSWER.** A rider is sick or does not turn up. Meals are not delivered before lunch. No row says who covers, or who pays the customer's compensation when nobody "made a mistake". | R-018: "Riders pick up from several kitchens and drop the meals before lunch." · R-028: "Whoever made the mistake bears the cost of the compensation." | New question: what happens when a rider does not turn up, and who bears that cost? (Mitul, Aniruddha) |
| ST-6 | HIGH | F5, scenario 6 (blame) · `assumptions.md:18` A-012 | **ONLY A GUESS.** Rider says the kitchen was late, the kitchen says the rider was late. Our only answer is a guess that Rahul's team decides, with no record of when the food was ready. | R-028: "rider will say kitchen gave late, kitchen will say rider came late" · A-012: "The ops team (Rahul's team) decides who was at fault, case by case." | Q-011 is open (Aniruddha). Add the record question: what shows when food was ready and when it was picked up? (Mitul, Rahul) |
| ST-7 | HIGH | F3/F5, "system disagrees with reality" · `assumptions.md:31-32` A-025, A-026 | **ONLY A GUESS.** Records say delivered, the customer says nothing arrived (left at reception, or marked while offline). Our guess is the rider's word is enough, so the customer is called a liar or compensated on a rider's say-so. | A-026: "A delivery is treated as done when the rider says so. No photo or signature is required." · A-025: "handing the box to reception counts as delivered." | Q-025, Q-026 are open (Mitul). Add: who wins when rider and customer disagree? (Aniruddha) |
| ST-8 | HIGH | F3, scenario 6 (customer and cook) · `assumptions.md:23` A-017 | **ONLY A GUESS.** A customer with a peanut allergy has a reaction. Responsibility rests on a guess that cooks declare dishes and Dabba promises nothing. | A-017: "does not promise there is no allergy risk" · Q-016: "who is responsible if a home cook's meal harms someone?" | Q-016 is open (Aniruddha, Rahul). Treat as urgent before any client draft mentions diet. |
| ST-9 | HIGH | F1, scenario 3 (half-done) | **NO ANSWER.** The payment goes through but the subscription is not created, or money is taken twice. Q-012 asks about failed payments only. | Q-012: "What happens when a monthly payment fails?" · A-013: "Customers pay online only. No cash." | Extend Q-012: what if money is taken and the subscription did not start, or it is taken twice? (Shatakshi) |
| ST-10 | MED | F2, scenario 3 (no network) | **NO ANSWER.** A customer presses cancel before the cut-off but has no signal. Whose time counts, when they pressed or when Dabba heard? | Q-001: "What is the exact cut-off (how long before the meal)" | Add to Q-001: which time counts? (Aniruddha) |
| ST-11 | MED | F3, scenario 4 (cook changes plan) | **NO ANSWER.** A cook changes her weekly menu or her number of meals after customers subscribed or after they have skipped. | R-012: "Cook puts up the menu for the week." · R-013: "Cook tells Dabba how many meals she can do." | New question: can a cook change menu or limit during the week, and what happens to subscribers? (Rahul) |
| ST-12 | MED | F1, scenario 2 (full cook) | **NO ANSWER.** A customer wants a cook who is already at her limit. | R-014: "Dabba never gives a cook more meals than she said she can do." · Q-007: "Does the customer choose the cook ... or does Dabba assign one?" | Add to Q-007: what does a customer see when a cook is full? (Aniruddha) |
| ST-13 | MED | F3, scenario 2 (supply finishes) | **NO ANSWER.** Steel boxes run out because so many are lost. What happens to that day's meals? | R-019: "Today many are being lost." | Add to Q-024: what if there is no box for a meal? (Mitul) |
| ST-14 | MED | F4, "peak load" | **NO ANSWER.** A festival day: many cooks are out at once, and Rahul and "two more" phone round by hand. | R-011: "festival" · stakeholders: "Runs day to day with two more people (his words)" | New question: how many cooks are usually out on a festival day, and has it been tried? (Rahul) |
| ST-15 | MED | F6, scenario 5 (misuse) · `assumptions.md:21` A-015 | **ONLY A GUESS.** The same person gets a second trial with another phone, another address, or through flatmates on one subscription. | A-015: "One free trial per phone number." · R-025: "One person cannot get the free trial again and again." | Q-014 is open (Aniruddha). |
| ST-16 | MED | F5, scenario 5 (misuse) | **NO ANSWER.** A customer says "not delivered" again and again to get compensation. No limit, no check, no repeat rule. | R-027: "If food is late, wrong or missing, the customer is compensated, fairly." · A-026: "No photo or signature is required." | Add to Q-010: is there a limit per customer, and who checks? (Aniruddha) |
| ST-17 | MED | F7, scenario 6 (cook and Dabba) | **NO ANSWER.** A cook says she was given more than she can do, or her weekly pay is wrong. Nothing says what record settles it. Cooks already left over this once. | R-014: "we lost two cooks in the pilot because of this only" · R-015: "Cooks are paid weekly." | New question: how does a cook check what she was given and paid? (Rahul) |
| ST-18 | MED | F2, "wrong input" | **NO ANSWER.** A customer redirects to the wrong office or mistypes an address. The meal goes to the wrong place. Who pays? | R-004: "Customer can have one day's meal sent to a different place." · R-028: "Whoever made the mistake bears the cost of the compensation." | Add to Q-011: when the customer made the mistake, who pays? (Aniruddha) |
| ST-19 | MED | F3, "unreachable person" · `assumptions.md:31` A-025 | **ONLY A GUESS.** The customer is not at reception or does not answer. | Q-025: "does the customer come down, does reception take the box?" | Q-025 is open (Mitul). Add: what if nobody is there? |
| ST-20 | MED | F1, "payment fails" | **PARTLY.** The monthly payment fails mid-month. Do meals continue, stop at once, or after a grace period? Q-012 asks what happens but A-013 is only about cash. | Q-012: "What happens when a monthly payment fails?" · A-013: "Customers pay online only. No cash." | Q-012 is open (Shatakshi). Add: do meals continue? (Aniruddha) |
| ST-21 | MED | F4/F5/F9, scenario 1 (ops absent) | **NO ANSWER.** Everything that is handled by hand goes through Rahul and two others: finding a replacement cook, deciding fault, watching WhatsApp groups. No row for a day when they are away. | A-012: "The ops team (Rahul's team) decides who was at fault" · stakeholders: "Runs day to day with two more people (his words)" | New question: who covers when Rahul or his team is away? (Rahul) |
| ST-22 | MED | F5/F8, "a bad actor inside" | **NO ANSWER.** Who is allowed to mark a meal delivered, refund, or compensate, and who checks them? Money moves on one person's word. | R-029: "The books tally at month end, every rupee" · A-026: "A delivery is treated as done when the rider says so." | New question: who may approve refunds and compensation, and who checks the month end? (Shatakshi, Aniruddha) |
| ST-23 | LOW | F6, scenario 5 (referral) | **ONLY A GUESS.** Referral abuse (fake friends). Our guess is there is no reward at launch, so nothing to abuse yet. | A-016: "There is no reward for bringing a friend in the first release." | Q-015 is open (Aniruddha). |
| ST-24 | LOW | all flows, "rules change" and customer data | **NO ANSWER.** If food, tax or data rules change, or a customer complains to an authority or asks for their data. No row mentions customer data, phone numbers or addresses. | Q-030: "Are there licence, hygiene or tax rules for home cooks selling food that Dabba must follow" | Q-030 is open (Aniruddha, P3). Add data: who sees a customer's address and phone? |

## Scenarios not run (flow missing)
- **A cook joining or leaving.** No flow for how a cook starts, is checked, or stops (the client only said new cooks need "a chance", R-017).
- **A customer stopping for good.** Only skip and pause were described.
- **A customer complaint or call.** "before the customer calls us" is all we have. No channel is named.
- **Refunds in general.** Shatakshi names refunds; no flow says when one happens.
- **Month-end close.** What finance does, and with which tools, is unknown (Q-028).
- **Cook price or menu change** (see ST-11, ST-17).

## Checked and clean
- No scenario came out fully ANSWERED. The closest are principles only: prices set by cooks (R-016, "Dabba does not control them"), weekly pay timing (R-015), and a cook's limit never to be exceeded (R-014). Each still leaves the five questions (who is told, who decides, who pays, what record) open.
- Row cited for scenario "someone misuses an offer": R-025 (principle that one person cannot repeat a trial). The mechanics are in ST-15.

## Counts
HIGH 9 · MED 13 · LOW 2. Nothing was fixed. Tell me which to fix.

## Decisions on findings
| ID | Decision (FIXED / NOT FIXED / DEFERRED) | Why, and what changed |
|----|------------------------------------------|-----------------------|
| ST-1 | FIXED | Q-001 now also asks who tells the cook and by when. |
| ST-2 | NOT FIXED | Nothing to add. Q-004 (P1) already asks this. |
| ST-3 | FIXED | New Q-035. |
| ST-4 | FIXED | New Q-036 (P1). |
| ST-5 | FIXED | New Q-037. |
| ST-6 | FIXED | Q-011 now also asks what record shows when food was ready. |
| ST-7 | FIXED | Q-026 now also asks who is believed. |
| ST-8 | FIXED | Q-016 raised to P1. |
| ST-9 | FIXED | Q-012 extended (money taken, subscription not started, double charge). |
| ST-10 | FIXED | Q-001 now asks which time counts. |
| ST-11 | FIXED | New Q-038. |
| ST-12 | FIXED | Q-007 now asks what a customer sees when a cook is full. |
| ST-13 | FIXED | Q-024 extended. |
| ST-14 | FIXED | Q-006 extended (festival, many cooks out). |
| ST-15 | NOT FIXED | Nothing to add. Q-014 already asks this. |
| ST-16 | FIXED | Q-010 extended (limit, who checks). |
| ST-17 | FIXED | Q-038 and Q-008 extended. |
| ST-18 | FIXED | Q-010 extended (customer's own mistake). |
| ST-19 | FIXED | Q-025 extended. |
| ST-20 | FIXED | Q-012 extended (do meals continue). |
| ST-21 | FIXED | Q-027 extended (who covers). |
| ST-22 | FIXED | New Q-039. |
| ST-23 | NOT FIXED | Nothing to add. Q-015 already asks this. |
| ST-24 | FIXED | Q-030 extended (customer data). |
