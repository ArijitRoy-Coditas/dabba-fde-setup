# Row formats (single source: /intake reuses these)

## Q-row in `docs/open-questions.md`
`| ID | Question | Type | Priority | Why it matters | Blocks | Ask (client side) | If no answer | Raised | Status | Answer + source |`

- **Type:** `contradiction` (people disagree) · `conflict` (two requirements clash) · `gap` (never discussed) · `unclear` (word or meaning, including transcription doubt).
- **Priority:**
  - `P1`: blocks scope sign-off, or blocks 3 or more requirements.
  - `P2`: blocks one requirement.
  - `P3`: nice to know, nothing waits on it.
- **Blocks:** R-ids, or `scope sign-off`. A question that blocks nothing is P3.
- **Ask:** `Name (Role)`, taken from `stakeholders.md`.
- **If no answer:** the A-id of the default, e.g. `A-004`.
- **Raised:** date from `date +%F`. **Status:** `OPEN`. Leave the last column empty.
- Contradictions: put both versions in the Question cell with their sources, e.g.
  `Founder said X (inputs/call.txt @ 04:10), Ops lead said Y (inputs/call.txt @ 31:20). Which is right?`
- Answered or dropped: change Status to `ANSWERED` or `DROPPED` plus date and reason. Never delete the row.

## A-row in `docs/assumptions.md`
`| ID | Assumption | Why we assumed it | Risk if wrong | Validate with | Status |`

- **Why we assumed it:** "No answer yet to Q-xxx" plus the reasoning. Not client evidence.
- **Validate with:** the same person as the Q row. **Status:** `UNVERIFIED`, later `VALIDATED` or `DROPPED` plus date (`/intake` step 7 does this).
