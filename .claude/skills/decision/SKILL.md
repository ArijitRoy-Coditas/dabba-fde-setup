---
name: decision
description: Write a decision record (ADR) in docs/decisions/ with context, options, what we chose, consequences, and which open question can change it. Use when we are blocked and must take an easy-to-change default, when the FDE says "decide", "log a decision", "go with X for now", or when scope changes after it is AGREED. Not for design or code choices before scope is agreed.
---

# Decision

One decision, one file. No sub agents.
An A row (`assumptions.md`) only proposes a default. A D record is written when we actually proceed on it; then say in the A row "taken as D-NNNN". A question with `none: reason` has no default, so no D record comes from it.

## 1. Check before writing
- `Scope status` in `docs/engagement.md`.
  - **NOT AGREED:** only business-rule defaults that unblock a requirement are allowed. If this is a solution, design or technology choice, stop: do not write it, log it with `/clarify` instead and tell the FDE why (rule 5).
  - **AGREED:** any decision, including scope changes (say "scope change" in the title).
- `docs/decisions/` (existing numbers, and whether a similar decision exists: supersede it, do not duplicate), `docs/open-questions.md`, `docs/requirements.md`.
- Today's date: `date +%F`.

## 2. Write `docs/decisions/NNNN-short-title.md`
- NNNN: highest number in `docs/decisions/` file names plus 1, 4 digits (`ls docs/decisions`). Only the template exists: the first decision is `0001`. Never reuse. `0000-template.md` is not a decision.
- Follow `template.md` (same sections as `0000-template.md`). Fill every section; no section left as placeholder.
- **Options:** at least two, each with good and bad. The easiest to change usually wins when we are only defaulting.
- **Can be changed by:** the Q-id whose answer may overturn it. No Q exists: run `/clarify` first, then link it.
- **Source:** `inputs/<file> @ <timestamp>` if the client said something relevant, or `docs/fde-notes/<file> @ point N` if the FDE relayed it, else `none: our default`.
- **Who confirms:** a name and role from `stakeholders.md`; else `UNKNOWN owner` and tell the FDE.
- **Status:** `DEFAULT` while the client has not confirmed. Never mark `CONFIRMED` without a client source in `inputs/` (FDE notes do not count).

## 3. Link back
- Q row: add `D-NNNN` to "If no answer" (keep the A-id).
- R rows it touches: add the D-id in "Blocked by" or the client words column.
- Superseding an old decision: change the old one's Status to `SUPERSEDED by D-NNNN`. Do not edit the rest.

## 4. Finish
Show the file path and the Status line. State who must confirm and which Q can change it.
