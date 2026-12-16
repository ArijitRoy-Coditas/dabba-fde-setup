# Findings format (shared by all four reviewers)

Used by `/requirements-skeptic`, `/scenario-tester`, `/money-auditor`, `/client-reader`.
The reviewer lists findings. It does not fix anything. The FDE decides what to fix afterwards.

## Fresh-eyes rules (the point of these skills)
- The author of the files is this same conversation, so memory is not trusted. Read every file again from disk
  (`Read` or `cat`) at the start of the review. Chat memory is not evidence.
- Start the report with the list of files read and their line counts. A file not read is not reviewed.
- **Run `python3 .claude/skills/requirements-skeptic/check.py` first** and keep its output. It already does the mechanical work (links both ways, priority
  against Blocks, quotes word for word and at the cited time, ids, leaks in drafts, counts). Cite its lines as evidence (`check.py: <line>`), do not redo
  them by hand, and spend the review on what a script cannot judge. A fact from the script is not "looked fine": say what it checked in "Checked and clean".
- Try to break the work, not to approve it. Assume the author made mistakes and look for them.
- Every finding needs a verbatim quote from a file read in this run, with `file:line`. No quote, no finding.
- If a check finds nothing, say so in "Checked and clean". Never write "looks fine" without saying what was checked.
- Placeholder rows (text starts with `Example`) are not data. Ignore them, but report them if they still sit next to real rows.
- Before scope is `AGREED` (`docs/engagement.md`), findings about client material never propose solutions or design (rule 5).
  The "Next" column holds the question to ask and who answers it (a name or role from `stakeholders.md`, else `UNKNOWN owner`).
- Do not edit any file except the report. Do not run `/clarify`, `/decision` or anything else that writes to `docs/`.

## Report: `docs/reviews/YYYY-MM-DD-<reviewer>.md` (also shown in chat)
Date from `date +%F`. If the file exists, add `-2`, `-3`. Never overwrite an old report. `<reviewer>` is the skill name; a `/requirements-skeptic setup` run uses `requirements-skeptic-setup`.

```
# Review: <reviewer> · YYYY-MM-DD
- **Target:** what was reviewed · **Scope status at review time:** NOT AGREED / AGREED
- **Files read:** path (N lines), path (N lines) ...
- **Not reviewed:** what and why (for example "no inputs/ files yet")

## Findings
| ID | Severity | Where | Finding | Evidence (quote) | Next |
|----|----------|-------|---------|------------------|------|

## Checked and clean
- check, and how it was checked

## Counts
HIGH n · MED n · LOW n. Nothing was fixed. Tell me which to fix.

## Decisions on findings
| ID | Decision (FIXED / NOT FIXED / DEFERRED) | Why, and what changed |
|----|------------------------------------------|-----------------------|
```
- **Decisions on findings:** starts empty. After the FDE decides, fill one row per finding in the same session. Never edit the findings above it.
  A finding with no row, or `DEFERRED`, is still open: `/handoff` reports it.

- **ID:** reviewer prefix plus a number from 1 for this report: `RS-1` (skeptic), `ST-1` (scenario), `MA-1` (money), `CR-1` (client reader).
  These are not project IDs. Cite them only inside the same report and in `docs/HANDOFF.md`, as the report name plus the ID.
- **Severity:** `HIGH` we could build, say or promise something wrong · `MED` a gap or weak spot that will cost time · `LOW` tidy-up.
- **Where:** `file:line`, or `file` plus the row ID.
- **Next:** for client material, the question and who answers it. A question that is not asked yet becomes a NEW Q row (`/clarify`, one ask per row),
  never an "Also:" part added to an existing row. For setup files (CLAUDE.md, skills, hooks), the smallest fix to consider.
- Rank HIGH first. Group nothing: one problem, one row.

## Chat summary (after writing the report)
Report path, counts, the HIGH rows in one line each. Then stop and wait. Do not start fixing.
