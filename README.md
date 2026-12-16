# FDE Partner

A Claude Code setup for a Forward Deployed Engineer (FDE). The FDE talks to a client. Claude turns what the client said
into clear scope: requirements, open questions, assumptions. Only after the FDE agrees the scope does a build start.
Claude does not remember past sessions, so everything that matters is written to files in this repo.

## Two layers
| Layer | Where | Changes per client? |
|-------|-------|---------------------|
| Generic FDE setup | `CLAUDE.md`, `.claude/` (skills, hooks, settings) | No. Reuse it for the next client. |
| This engagement (Dabba) | `inputs/`, `docs/`, `conversation/` | Yes. Client facts live only here, never in `CLAUDE.md`. |

## Rules in one breath
Every requirement has a source and a status (`CONFIRMED`, `INFERRED`, `ASSUMPTION`). Unclear means ask, not decide.
No solution or code until the FDE sets `Scope status: AGREED` in `docs/engagement.md`. `inputs/` is read-only evidence.
Anything for the client is in simple language, and Claude never sends it. Full rules: `CLAUDE.md`.

## Session routine
1. **Start:** a hook prints `docs/HANDOFF.md`. Claude reads `docs/engagement.md` and says where we are in 3 lines.
2. **During:** `/intake` each client file or FDE note, `/clarify` for one-off questions, `/client-update` to draft the ask,
   `/decision` when we take a default. Reviewers run before scope sign-off.
3. **End:** `/handoff`, then `/export-conversation`, then the FDE commits and pushes (including `conversation/`).

## Skills (`.claude/skills/`)
| Skill | What it does |
|-------|--------------|
| `/intake` | Raw file to understanding: stakeholders, requirements, ranked questions, glossary. Converts docx, pdf, vtt first. |
| `/clarify` | Logs one open question with who answers it and what it blocks. |
| `/decision` | Writes a decision record when we take a reversible default or scope changes. |
| `/client-update` | Drafts a short plain-language note for the client, plus an internal question map. |
| `/requirements-skeptic` | Finds rows with no source, fake CONFIRMED, hidden assumptions. `setup` reviews the setup itself. |
| `/scenario-tester` | Runs bad days (sickness, no network, late change, misuse) against our docs. |
| `/money-auditor` | Checks money in vs out, who pays for refunds, payouts vs delivery. |
| `/client-reader` | Reads a client draft as a busy non-technical founder. |
| `/handoff` | Rewrites `docs/HANDOFF.md` and adds a session-log entry. |
| `/export-conversation` | Saves the chat to `conversation/`. |

Reviewers list findings only. The FDE decides what to fix. Reports go to `docs/reviews/`.
`requirements-skeptic/check.py` does the mechanical checks (links both ways, quotes verbatim at the cited time, counts).

## Hooks (`.claude/hooks/`)
| Hook | What it does |
|------|--------------|
| `session_start.py` | On startup, resume, clear, compact: prints the handoff and open-question counts. |
| `guard_bash.py` | Before any Bash command: blocks writes to `inputs/` and any use of secret files. Reads are fine. |
| `test_guard_bash.py` | Allowed and blocked command lists for the guard. Run it after changing the guard. |

`settings.json` also denies reading `.env`, keys and credentials, and editing `inputs/`.

## How it was tested
We ran the whole flow on one real input, a 5-minute Dabba discovery call (`inputs/dabba-discovery-call.docx`):
convert, `/intake`, all reviewers, `/client-update`, `/client-reader`, `/handoff`. It produced 31 requirements and 41 open
questions. The reviewers caught real faults (an allergy promise, broken links, guesses labelled CONFIRMED).
The test also showed where the setup fell short: no docx converter, a guard that blocked harmless commands, rows with several asks.
Those are logged in `docs/reviews/2026-12-17-setup-test-feedback.md`. We fixed the main ones (`convert.py`, `check.py`,
a rewritten guard with tests). The rest is backlog there.

## Where to look first
`docs/HANDOFF.md` for the current state, then `docs/engagement.md`. History is in `docs/session-log.md` and `conversation/`.
