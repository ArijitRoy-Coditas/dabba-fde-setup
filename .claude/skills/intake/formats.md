# Intake formats

## FDE note: `docs/fde-notes/YYYY-MM-DD-<topic>.md`
The date is the day of the conversation. The FDE writes it, or I write it from what the FDE tells me in chat, adding nothing. One file per talk.
```
# FDE notes: <topic>
**FDE notes, not verbatim.** What the FDE relays, not the client's words. Anything from here is at most INFERRED.
- **Date of the conversation:** YYYY-MM-DD · **Written:** YYYY-MM-DD · **Written by:** FDE / assistant from FDE's chat
- **Channel:** call / meeting / chat / hallway · **With:** names and roles, or "unnamed"

## Notes
1. One point per line, numbered, so a source can say "point 3". Say who said it ("the founder said") and what is a guess.
2. ...
```
Source cell for a requirement from this file: `docs/fde-notes/<file> @ point 3`.

## Intake note: `docs/intake/<input-file-name>.md` (FDE note: `docs/intake/fde-<note-file-name>.md`)
```
# Intake: <input file name>
- **Source:** inputs/<file> or docs/fde-notes/<file> · **Type:** call / email / document / FDE notes (not verbatim) · **Date of material:** <as in file, or "unknown">
- **Intake run:** YYYY-MM-DD · **Participants:** names or "Speaker N (unnamed)"

## Transcription fixes
| Heard as (verbatim) | At | Probably meant | Confidence | Clue |
|---------------------|----|----------------|------------|------|
(FDE notes: write "n/a, FDE notes")

## Who said what
| Person | Said (short, with timestamp or point) | Cares about |
|--------|---------------------------------------|-------------|

## Contradictions, conflicts, gaps
| What | Between / where | Type | Question |
|------|-----------------|------|----------|

## Added this run
R-xxx to R-xxx · Q-xxx to Q-xxx · A-xxx · glossary: n terms · stakeholders: n added, n updated
```

## Rules
- **Confidence:** `HIGH` (only one sensible reading) · `MED` (likely, context helps) · `LOW` (a guess). Give the clue: a nearby word, a repeat of the term, the topic.
- **Quotes:** verbatim as transcribed, fix in square brackets: `"we send the [invoice] at month end"`.
- **Requirement rows:** columns are in `docs/requirements.md`. Source cell: `inputs/<file> @ <timestamp>` for calls, copied exactly as written in the file (`00:03:21` if the file has hours) and listing every timestamp the row relies on, also the line with the question being answered; page or section (documents); sent date (emails); `docs/fde-notes/<file> @ point N` (FDE notes, status at most INFERRED).
  Quotes: word for word at the cited time. `check.py` tests this.
- **Stakeholder row:** columns are in `docs/stakeholders.md`. Source: where we first heard them.
- **Glossary row:** `| Term | Meaning (plain language) | Source |`. The client's term, not ours.
- **Q and A rows:** see `.claude/skills/clarify/formats.md`.
