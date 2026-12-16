# Intake formats

## Intake note: `docs/intake/<input-file-name>.md`
```
# Intake: <input file name>
- **Source:** inputs/<file> · **Type:** call / email / document · **Date of material:** <as in file, or "unknown">
- **Intake run:** YYYY-MM-DD · **Participants:** names or "Speaker N (unnamed)"

## Transcription fixes
| Heard as (verbatim) | At | Probably meant | Confidence | Clue |
|---------------------|----|----------------|------------|------|

## Who said what
| Person | Said (short, with timestamp) | Cares about |
|--------|------------------------------|-------------|

## Contradictions, conflicts, gaps
| What | Between / where | Type | Question |
|------|-----------------|------|----------|

## Added this run
R-xxx to R-xxx · Q-xxx to Q-xxx · A-xxx · glossary: n terms · stakeholders: n added, n updated
```

## Rules
- **Confidence:** `HIGH` (only one sensible reading) · `MED` (likely, context helps) · `LOW` (a guess). Give the clue: a nearby word, a repeat of the term, the topic.
- **Quotes:** verbatim as transcribed, fix in square brackets: `"we send the [invoice] at month end"`.
- **Requirement rows:** columns are in `docs/requirements.md`. Source cell: `inputs/<file> @ mm:ss` (calls), page or section (documents), sent date (emails).
- **Stakeholder row:** columns are in `docs/stakeholders.md`. Source: where we first heard them.
- **Glossary row:** `| Term | Meaning (plain language) | Source |`. The client's term, not ours.
- **Q and A rows:** see `.claude/skills/clarify/formats.md`.
