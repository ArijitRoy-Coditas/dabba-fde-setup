# Row formats (single source: /intake reuses these)

## Q-row in `docs/open-questions.md`
`| ID | Question | Type | Priority | Why it matters | Blocks | Ask (client side) | If no answer | Raised | Status | Answer + source |`

- **Type:** `contradiction` (people disagree) · `conflict` (two requirements clash) · `gap` (never discussed) · `unclear` (word or meaning, including transcription doubt).
- **One ask per row.** The Question cell asks one thing, answerable in a line. A second thing to ask (also one a reviewer found,
  or one that came up later) is a new Q row with its own Blocks. Never add an "Also:" part to an existing row: one answer could not close it.
- **Priority** (`check.py` tests this against Blocks):
  - `P1`: blocks scope sign-off, or blocks 3 or more requirements.
  - `P2`: blocks one or two requirements.
  - `P3`: nice to know, nothing waits on it.
- **Blocks:** R-ids, or `scope sign-off`. A question that blocks nothing is P3.
- **Ask:** `Name (Role)`, taken from `stakeholders.md`.
- **If no answer:** the A-id of a proposed default, e.g. `A-004`, or `none: <reason>` when no default makes sense
  (a date, who signs off, a price, a number we would have to invent). Never invent a default to fill the cell.
  Only propose one where we would otherwise be blocked. The A row is a proposal; it becomes a D record only when we actually proceed on it (`/decision`).
- **Raised:** date from `date +%F`. **Status:** `OPEN`. Leave the last column empty.
- Contradictions: put both versions in the Question cell with their sources, e.g.
  `Founder said X (inputs/call.txt @ 00:04:10), Ops lead said Y (inputs/call.txt @ 00:31:20). Which is right?`
  Timestamps are written as in the file. A quote of a transcription error shows the fix in square brackets, never silently.
- Answered or dropped: change Status to `ANSWERED` or `DROPPED` plus date and reason. Never delete the row.

## A-row in `docs/assumptions.md`
`| ID | Assumption | Why we assumed it | Risk if wrong | Validate with | Status |`

- **Why we assumed it:** "No answer yet to Q-xxx" plus the reasoning. Not client evidence.
  If the assumption would reverse or cut against a CONFIRMED requirement, say so here and add one line to that R row's reasoning cell
  ("A-xxx would reverse this if used"). A default never quietly overrides what the client said.
- **Validate with:** the same person as the Q row. **Status:** `UNVERIFIED`, later `VALIDATED` or `DROPPED` plus date (`/intake` step 7 does this).
