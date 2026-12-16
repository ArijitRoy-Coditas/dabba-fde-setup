---
name: client-reader
description: Read a client-facing draft as a busy non-technical founder on a phone and flag jargon, unclear asks, internal IDs, promises, and anything that needs an engineer to explain. Use before the FDE sends anything, when the FDE says "read it as the client", "is this clear", "check the draft", and after every /client-update. Lists findings only; does not rewrite.
---

# Client reader

Findings only. No sub agents. Follow `findings-format.md` in `.claude/skills/requirements-skeptic/` (fresh-eyes rules, report, severity). Prefix `CR-`.
Rule 6 is the standard. This is the check on the work of `/client-update`. Never send anything; the FDE sends.

## 1. Read from disk, now
- Target: the file the FDE names, else every file in `docs/client/`. None exist: review `.claude/skills/client-update/template.md` and say so.
- Also read `docs/glossary.md` (the client's words), `docs/stakeholders.md` (are the names right?), `docs/open-questions.md` and `docs/requirements.md` to check the draft against its facts.
- List files read with line counts.

## 2. Become the reader
A founder. Bright, busy, not technical, reading on a phone between two meetings, 30 seconds of attention, will not call to ask what a word means. Reads the first lines and the questions meant for them. Does not know our internal words.
Read the draft once, top to bottom, as that person, and note where they stall. Then run the checks.

## 3. Checks (run all)
1. **Jargon.** Any word a non-engineer would stop at (API, integration, backend, schema, workflow, pipeline, stakeholder, scope, requirement, assumption, MVP, edge case, SLA, onboarding flow, and similar), and any of our own words. Does the client use this word themselves (`glossary.md`)? If yes, fine.
2. **Internal leaks.** `check.py` already greps IDs, `CONFIRMED`, `INFERRED`, `ASSUMPTION`, file names, `inputs/` and "rule 5" in every draft: cite its `client` lines. You add dates in our format where the client uses another. The question map lives in `docs/question-maps/`, not in `docs/client/`, so it is not part of the draft.
3. **Unclear asks.** For each question: Who is being asked (by name)? What exactly, in one sentence, answerable in a line or with yes or no? By when? Why do we ask (one line)? Two questions stuck in one. A question that needs them to know how it works inside. "Please clarify" with no thing to clarify. A person asked something outside their role (`stakeholders.md`).
4. **Needs an engineer.** Anything the reader would need a technical person to explain or decide, including questions that sound like a choice between technical options.
5. **Length and shape.** Over about 250 words (`wc -w`), long sentences (over about 15 words), a paragraph where a bullet would do, a table (does not read on a phone), the ask buried below the fold.
6. **Facts against the files.** Does "what we heard" match the client's own words in `requirements.md` for CONFIRMED rows only? Did a guess get stated as fact? Did a name, number or date appear that no file supports? Is a placeholder like `[date: FDE to fill]` still there (list it, it must be filled by the FDE before sending)?
7. **Promises and solutions.** Any price, date, feature, design or "we will build". Before scope is AGREED this breaks rule 5. Tone that commits us to something.
8. **People and tone.** Does it blame, or say who contradicted whom? Could it embarrass one person in front of another? Is it warm, polite, short, and clear about what happens next?
9. **Cold read test.** State, in two lines, what the founder would think is being asked of them. If you cannot, that is a finding.
10. **Sensitive content.** Secrets, other clients' names, internal notes, anything private to us. Check by reading, not by grep: the guard hook blocks commands that contain words like "credentials".

## 4. Report
- "Next" says what is unclear and why a founder would stall. Do not rewrite the draft here; the FDE or `/client-update` does that after we decide.
- Severity: `HIGH` the client would misunderstand, answer the wrong thing, or see a promise or internal detail; `MED` they would stall or need a call; `LOW` style.
- Write and show the report as in `findings-format.md`. Then stop.
