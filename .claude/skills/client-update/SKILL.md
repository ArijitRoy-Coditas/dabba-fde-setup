---
name: client-update
description: Draft a short, plain-language update for the client in docs/client/ with what we heard, what we assumed, our questions ranked with names, and what we suggest next. Readable on a phone by a non-technical founder. Use when the FDE says "client update", "write to the client", "send them our questions", or after /intake. Draft only; never send.
---

# Client update

A draft for the FDE to send. I never send. No sub agents. Rule 6 applies: simple language.

## 1. Gather
- `docs/open-questions.md` (OPEN only), `docs/assumptions.md` (UNVERIFIED), `docs/requirements.md` (CONFIRMED), `docs/stakeholders.md`, `docs/engagement.md`, `docs/decisions/`.
- Today's date: `date +%F`.

## 2. Write `docs/client/YYYY-MM-DD-update.md` (follow `template.md`)
| Section | Content |
|---------|---------|
| What we heard | 3 to 6 bullets, the client's own words where possible. Only CONFIRMED items. |
| What we guessed | The assumptions that matter, as "We are guessing that...". Ask them to correct us. |
| Our questions | OPEN questions, ranked P1 first, at most 5 per update (the rest wait for the next one). Each: the person's name, the question, one line on why we ask. |
| What we suggest next | One next step in the engagement (a short call, a document to share). Not a solution. |

## 3. Style (check before finishing)
- Under about 250 words. Short lines, bullets, numbered questions. No tables.
- Sentences under 15 words. Everyday words. No internal IDs (`Q-`, `R-`, `A-`, `D-`), no words like requirement, assumption, scope, stakeholder, CONFIRMED.
- Contradictions: say "we heard two different things about X". Never say who contradicted whom.
- Group questions by person if one person owns several. Keep P1 first.
- Dates: use `[date: FDE to fill]` for "by when". Never invent one.
- No prices, promises, designs or solutions. Rule 5 still holds before scope is agreed.
- Check: `wc -w` on the file.

## 4. Save the question map (a file, never chat only)
Write `docs/question-maps/<draft-file-name-without-.md>-map.md`, e.g. `docs/question-maps/2026-12-17-update-map.md` (format: copy the existing one). It is internal and never goes to the client.
It holds: the draft path, who it goes to, a `Sent:` line for the FDE to fill, and a table `| # | Q-id | Asked of | What the draft asks (short) |`, one row per numbered question in the draft.
Answers come back in a later session, and chat is not storage: without this file nobody can tell which Q row an answer closes.
Then run `python3 .claude/skills/requirements-skeptic/check.py`: it fails on internal IDs in the draft, a missing map, or numbers that do not match.

## 5. Finish
Tell the FDE the draft path, the map path, the word count, and how many open questions were held back. Remind them the FDE sends it, and fills the `Sent:` line in the map when they do.
