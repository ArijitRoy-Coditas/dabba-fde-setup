---
name: intake
description: Turn one raw client file from inputs/ (call transcript, email, document) into understanding, never a solution. Lists transcription errors, updates stakeholders (who said what, what they care about), extracts requirements by actor with source and CONFIRMED/INFERRED/ASSUMPTION, finds contradictions and gaps and logs them as ranked open questions, and adds glossary terms. Use when the FDE names a file in inputs/ or says read, process, digest or analyse a call, email or doc.
---

# Intake

Input: one file in `inputs/`. Output: understanding only. No sub agents.
**No solutions, designs, tech choices or "we could build".** If the client proposed a solution, record it as their requirement or constraint, not as ours.
Never write in `inputs/`. All output goes to `docs/`.

## 1. Prepare
- Read the whole input. For audio-style text, keep every timestamp.
- Read `docs/` (requirements, stakeholders, open-questions, assumptions, glossary, existing `docs/intake/`) so we add to it, not duplicate.
- The intake note is `docs/intake/<input-file-name>.md`. If it exists already, update it and do not add duplicate rows.
- Next IDs (R, Q, A): highest ID in the first column of that file's table rows plus 1, counting dropped and answered rows. Placeholder rows (text starts with `Example`) and example IDs in `HANDOFF.md` do not count. No real row yet: start at 001 and replace the placeholder. Never reuse or renumber.

## 2. Do these, in order (formats in `formats.md`)
1. **Transcription fixes.** Words the transcript got wrong: heard as, probably meant, confidence HIGH/MED/LOW, the clue. Only into the intake note. Elsewhere quote verbatim and show the fix in brackets. Not sure at all: leave it, mark LOW.
2. **Stakeholders.** Add or update `stakeholders.md`: role, what they decide, what they care about, source. "Who said what" goes in the intake note. Unnamed speaker: `Speaker 2 (unnamed)`. Never guess names or titles.
3. **Requirements by actor** in `requirements.md`. Actor = who needs it. Each has a source (`inputs/<file> @ <timestamp>`) and a status. CONFIRMED needs a quote. INFERRED needs the reasoning. ASSUMPTION also goes in `assumptions.md`. No source, no requirement.
4. **Contradictions, conflicts, gaps.**
   - People disagree, or one person disagrees with themselves, or two inputs disagree: log both with sources, pick neither.
   - Two requirements that cannot both be true.
   - Never discussed: walk `gap-checklist.md` for each actor.
5. **Open questions.** One per finding, using the row format in `.claude/skills/clarify/formats.md` (type, priority P1-P3 by how much it blocks, who to ask, default if no answer + A-row). Ask person must be in `stakeholders.md`, else `UNKNOWN owner`. Add each Q-id to "Blocked by" on its R rows.
6. **Glossary.** New terms in the client's words with a plain meaning and a source. Unsure of the meaning: mark `(unconfirmed)` and raise a question.

## 3. Check, then report
- Every R row has a source and status. No design language anywhere. No invented names, numbers or dates.
- Chat summary: counts added per file, the P1 questions with who to ask, LOW-confidence transcription items, anything that needs the FDE's call.
- Suggest `/client-update` next. Do not send anything.
