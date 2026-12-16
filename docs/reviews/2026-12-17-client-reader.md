# Review: client-reader · 2026-12-17
- **Target:** `docs/client/2026-12-17-update.md`, read as a busy founder on a phone · **Scope status at review time:** NOT AGREED
- **Files read:** `docs/client/2026-12-17-update.md` (31 lines, 250 words), `docs/glossary.md` (20), `docs/stakeholders.md` (20), `docs/open-questions.md` (50), `docs/requirements.md` (40)
- **Not reviewed:** nothing else in `docs/client/` (this is the only draft).

## The cold read
I read it once as Aniruddha. I stall twice: at "By when do you need this?" (this = what?) and at "or stay as credit?" (credit for what, used when?). Everything else I can answer in a line. In two lines, what I think is asked of me: "Give a date, say 15 or 50 cooks, say how early to skip a day, say refund or credit. Rahul says how he hears about a sick cook." That matches what we meant to ask.

## Findings
| ID | Severity | Where | Finding | Evidence (quote) | Next |
|----|----------|-------|---------|------------------|------|
| CR-1 | MED | `2026-12-17-update.md:1, 22, 25` | The note starts "Hi Aniruddha" but two of five questions are for Rahul, and one is for both. Rahul will only see them if Aniruddha forwards the note. A question sent to the wrong inbox is not answered. | "Hi Aniruddha," · "5. Rahul: When a cook cannot cook" | FDE decides who it goes to (both on one note, or two notes). |
| CR-2 | MED | `:9, :10` | Two rules sit side by side as settled: a cook is never over her limit, and lunch is guaranteed every working day. A founder reads agreement. The clash (what wins on a bad day) is held back, so nothing in the note warns we saw it. | "A cook never gets more meals than she can do." · "Lunch is "guaranteed every working day"." | Say we will come back to how the two fit on a busy day, or ask it (who answers: Aniruddha, Rahul). |
| CR-3 | MED | `:24` | "stay as credit" is unclear. Credit for what, used when? A founder may answer a different question than we asked. | "does the money go back? Or stay as credit?" | Say what credit means in plain words, for example "kept for later meals". |
| CR-4 | MED | `:21` | "this" has no object. Four apps, the first launch, the whole job? | "By when do you need this?" | Name the thing (the apps, or the launch). |
| CR-5 | LOW | `:22` | The question says "two different numbers" but not which. The founder has to guess what we mean, and two people are asked, so nobody is sure who answers. | "Aniruddha and Rahul: How many cooks at launch? We heard two different numbers." | Say the numbers (15 and 50, no names). Or ask one person. |
| CR-6 | LOW | `:28, :31` | Placeholders still in the file. The FDE must fill them before sending. | "[date: FDE to fill]" · "[FDE name]" | FDE fills. Also confirm the greeting name. |
| CR-7 | LOW | `:21, :23-25, :28` | Length sits at the limit (250 words) and five lines are over about 15 words (they hold two sentences each, so the sentences themselves are short, but the phone line is dense). | wc -w: 250 | Trim a few words. |
| CR-8 | LOW | `:21, :28` | Tone: "The call ended" and "what we missed" can read as blame for a call that dropped. Nothing says sorry or that we are happy to continue. | "The call ended before we heard a date." · "to cover what we missed" | Say "the call was cut short" and "what the call did not cover". |
| CR-9 | LOW | `:10` | A quoted phrase was changed. The transcript says "launch" and we quote it as "lunch" without a mark. Harmless here, since the sentence only works as lunch. | Lunch is "guaranteed every working day". | No change needed, or drop the quote marks. |
| CR-10 | LOW | whole note | Shatakshi (books) and Mitul (delivery) get no question and are not named. They were on the call, and Shatakshi asked about pricing (02:39). | "Aniruddha:" / "Rahul:" only | FDE decides: one line saying their questions come next, or one question each next time. |

## Checked and clean
- **Internal leaks (check 2):** grep for `R-`, `Q-`, `A-`, `D-` ids, CONFIRMED, INFERRED, ASSUMPTION and "rule 5": none. No file names.
- **Jargon (check 1):** "app", "credit", "launch", "pause", "skip", "ghar ka khana" are the client's own words or plain. No "scope", "requirement", "stakeholder".
- **Facts against the files (check 6):** each "What we heard" bullet traces to a CONFIRMED row: R-001, R-002 to R-005, R-014, R-010, R-031. The three guesses match A-002, A-008/A-009 and A-022. No name, number or date appears that no file supports.
- **Promises and solutions (check 7):** none. No price, date, feature or design. The 30-minute call is a request for their time.
- **People (check 8):** nobody is blamed and no one is named as having said something different. "two different numbers" does not say who.
- **Sensitive content (check 10):** read by eye. Nothing internal, no other client, no notes.
- **Shape (check 5):** no table, short bullets, questions numbered, the ask is in the first half.

## Counts
HIGH 0 · MED 4 · LOW 6. Nothing was fixed. Tell me which to fix.

## Decisions on findings
| ID | Decision (FIXED / NOT FIXED / DEFERRED) | Why, and what changed |
|----|------------------------------------------|-----------------------|
| CR-1 | FIXED | Greeting now 'Hi Aniruddha and Rahul'. FDE can still split it into two notes. |
| CR-2 | FIXED | Cook limit and lunch promise are now the last two bullets, followed by 'We will come back to how the last two fit on a busy day.' |
| CR-3 | FIXED | Question 4 now says 'kept for later meals'. The matching guess says the same. |
| CR-4 | FIXED | Question 1 now says 'the apps'. |
| CR-5 | FIXED | Question 2 now says '15 or 50'. Still asks two people (FDE can pick one). |
| CR-6 | DEFERRED | The FDE fills the date and name, and checks the greeting before sending. |
| CR-7 | FIXED | First attempt made it longer (270 words); trimmed again. Final count checked with `wc -w`: under 250. |
| CR-8 | FIXED | 'The call was cut short', and 'what we have not covered yet'. |
| CR-9 | NOT FIXED | Harmless; the quote only works as 'lunch'. |
| CR-10 | DEFERRED | FDE decides whether Shatakshi and Mitul get a line now or questions next time. |
