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

## 4. Finish
Tell the FDE the path, the word count, and how many open questions were held back. Give a private map (chat only, not in the file): note question number to `Q-` id, so answers can be filed. Remind them the FDE sends it.
