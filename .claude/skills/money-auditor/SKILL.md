---
name: money-auditor
description: Audit every place money moves in what we know: money in against money out, refunds and compensation (who pays), discounts and credits (who bears the cost), and payouts against what was actually delivered. Use when the FDE says "money check", "audit the money", "who pays", or when pricing, payments, refunds, payouts or offers appear in the requirements. Lists findings only; fixes nothing and sets no prices.
---

# Money auditor

Findings only. No sub agents. Follow `findings-format.md` in `.claude/skills/requirements-skeptic/` (fresh-eyes rules, report, severity). Prefix `MA-`.
We account for what the client told us. We never fill a missing price, rate, percentage or date with our own number.

## 1. Read from disk, now
`docs/requirements.md`, `open-questions.md`, `assumptions.md`, `decisions/*`, `engagement.md`, `stakeholders.md`, `glossary.md`, `docs/intake/*`,
and the inputs or FDE notes they cite when a number matters. A figure that rests only on an FDE note is "relayed, not confirmed": say so in the ledger. List them with line counts.
No money mentioned anywhere: report that as the finding (the Money line of `gap-checklist.md` was never covered, or the engagement has no money flow) and stop.

## 2. Build the ledger (in the report, from the files only)
One row for every movement of money, points, credits, deposits or value: who pays, who receives, how much, for what, when, how, source.
Include the less obvious ones: deposits, wallet or credit balances, discounts, taxes, platform or payment fees, tips, penalties, refunds, compensation, chargebacks, partner payouts, staff pay tied to the work, unpaid or prepaid balances.
Cite the R, A or D row for each. A movement implied but never stated gets a row marked `IMPLIED` and becomes a finding.

## 3. Checks (run all)
1. **In against out.** For one unit of the business (one order, one month, one customer): total paid in, total paid out and kept. Does it balance? Name any remainder that nobody owns. Do the numbers quoted in different places agree and add up? Recompute any sum or percentage and show the working.
2. **Every movement has all six facts.** Who pays, who gets it, how much, why, when, how. A missing fact is a finding.
3. **Refunds.** When is one owed, how much (full, part, none), to whom, in what form (money back, credit), how fast, and who pays for it when the cause is the customer, the client, a partner, or nobody. Does the money come back from the partner's payout, from the client, or from nowhere?
4. **Compensation and goodwill.** Same questions. Who approves, up to what limit, who pays. Is the cost larger than the thing sold?
5. **Discounts, offers, credits.** Who bears the cost (client margin, partner, a sponsor). Can a credit be cashed out? What happens to unused credit at the end, on cancel, on a refund?
6. **Payouts against delivery.** Is the partner or staff paid on ordered, sent, delivered, accepted or paid-for? What happens on late, partial, wrong, damaged, not accepted, or customer not available? Does the payout rule match what the customer is charged for in the same case?
7. **Time gaps.** Who pays first and who waits. Prepaid balance after a pause or cancel. Failed or late payment: is service continued, stopped, or paid for by someone?
8. **Fees and tax.** Who bears payment fees and taxes, and are prices quoted with or without them.
9. **Currency, rounding, limits.** Currency stated, rounding rule, minimum and maximum amounts, thresholds that change the rule.
10. **Records.** What record proves each movement if two parties disagree?

## 4. Report
- Include the ledger table at the top of "Findings" (it is the evidence).
- Severity: `HIGH` money has no owner, is paid twice, or is lost; `MED` rule missing for a case that will happen; `LOW` unclear wording.
- "Next": the question for the client and who answers (a finance or ops person in `stakeholders.md` if there is one). No price, rate or policy proposals. Before scope is AGREED that is rule 5.
- Write and show the report as in `findings-format.md`. Then stop.
