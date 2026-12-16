#!/usr/bin/env python3
"""check.py: the mechanical checks on the engagement docs. Findings only; it never edits a file.

    python3 .claude/skills/requirements-skeptic/check.py            # all checks
    python3 .claude/skills/requirements-skeptic/check.py --quiet    # only ERROR lines and the counts

Run it at the end of /intake, at the start of every reviewer, before /client-update is finished and before /handoff.
A reviewer cites its output instead of redoing these checks by hand, and spends its effort on what a script cannot judge.

Checks (code in the first column of every line):
  table     each table has its columns; no duplicate or malformed IDs, no ID gaps, no placeholder rows next to real ones
  links     R "Blocked by" and Q "Blocks" agree both ways; every id they name exists; no R blocked by an ANSWERED Q
  priority  Q priority against what it blocks:  P1 = scope sign-off or 3+ requirements, P2 = 1 or 2, P3 = none
  ifnone    Q "If no answer" is an A-id that exists, or `none: reason`; A rows and Q rows point at each other
  ask       Q "Ask" names someone in stakeholders.md (or UNKNOWN owner); one ask per Q row
  source    R rows have a source that exists; CONFIRMED never rests on FDE notes; ASSUMPTION rows have an A row
  quote     every quote in an R or Q row is in the cited file word for word, at the cited timestamp
  closed    ANSWERED Q rows have an answer with a source in inputs/
  client    drafts in docs/client/: no internal IDs or file names, length, tables, placeholders left to fill
  map       every draft has a question map in docs/question-maps/ that matches its numbered questions
  ids       every R-, Q-, A- or D- id mentioned anywhere in docs/ has a row (or file)
  decision  D files: the Q that can change them exists; CONFIRMED has a client source
  counts    counts in HANDOFF.md and engagement.md match the tables
  scope     scope status AGREED but P1 questions still open, or "Agreed by" empty

Exit 1 if any ERROR. WARN and INFO do not change the exit code. Standard library only.
"""
import importlib.util
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = None
FINDINGS = []  # (severity, code, where, message)
TS = r"\d{1,2}:\d{2}(?::\d{2})?"


def find_root():
    here = Path(__file__).resolve()
    for p in here.parents:
        if (p / "CLAUDE.md").exists() and (p / "docs").is_dir():
            return p
    return Path.cwd()


def add(sev, code, where, msg):
    FINDINGS.append((sev, code, where, msg))


def rel(p):
    try:
        return str(Path(p).resolve().relative_to(ROOT))
    except ValueError:
        return str(p)


# ----------------------------------------------------------------------------- tables
def read_table(path, first_col="ID"):
    """-> (header list, [(line number, [cells])]) for the first table whose header starts with `first_col`."""
    p = Path(path)
    if not p.exists():
        return None, []
    header, rows, inside = None, [], False
    for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        if not line.startswith("|"):
            if inside:
                break
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip()[1:-1] if line.rstrip().endswith("|") else line.strip()[1:])]
        if header is None:
            if cells and cells[0] == first_col:
                header, inside = cells, True
            continue
        if cells and set("".join(cells)) <= set("-: "):
            continue
        rows.append((n, cells))
    return header, rows


def load_rows(path, prefix, needed, label):
    """Rows as dicts keyed by column name, plus `_line` and `_id`. Reports structure problems."""
    header, raw = read_table(path)
    f = rel(path)
    if header is None:
        add("ERROR", "table", f, "table with an ID column not found")
        return {}, [], []
    idx = {name: i for i, name in enumerate(header)}
    for col in needed:
        if col not in idx:
            add("ERROR", "table", f, f"column '{col}' missing from the header (found: {', '.join(header)})")
    rows, placeholders, seen = [], [], {}
    for n, cells in raw:
        if len(cells) != len(header):
            add("ERROR", "table", f"{f}:{n}", f"{len(cells)} cells but the header has {len(header)} (a stray | in a cell?): {cells[0][:30]}")
            continue
        d = dict(zip(header, cells))
        d["_line"], d["_id"] = n, cells[0]
        if not re.fullmatch(rf"{prefix}-\d{{3,4}}", cells[0]):
            if "Example" in " ".join(cells[:3]) or re.search(r"-x+", cells[0]):
                placeholders.append(d)
            else:
                add("ERROR", "table", f"{f}:{n}", f"'{cells[0][:30]}' is not a valid {prefix}-id")
            continue
        if cells[0] in seen:
            add("ERROR", "table", f"{f}:{n}", f"{cells[0]} is used twice (first at line {seen[cells[0]]})")
        seen[cells[0]] = n
        rows.append(d)
    if rows and placeholders:
        add("WARN", "table", f"{f}:{placeholders[0]['_line']}", "placeholder (Example) row still sits next to real rows: delete it")
    nums = sorted(int(r["_id"].split("-")[1]) for r in rows)
    if nums:
        missing = [f"{prefix}-{k:03d}" for k in range(nums[0], nums[-1] + 1) if k not in nums]
        if missing:
            add("WARN", "table", f, f"ID gap, no row for: {', '.join(missing)} (only fine if the row was marked DROPPED, never deleted)")
    return {r["_id"]: r for r in rows}, rows, placeholders


def ids_in(text, prefix):
    return re.findall(rf"\b{prefix}-\d{{3,4}}\b", text)


# ----------------------------------------------------------------------------- source files and quotes
_convert = None
_lines_cache = {}


def convert_module():
    global _convert
    if _convert is None:
        spec = importlib.util.spec_from_file_location("intake_convert", ROOT / ".claude/skills/intake/convert.py")
        _convert = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(_convert)
    return _convert


def secs(ts):
    parts = [int(x) for x in ts.split(":")]
    return parts[0] * 60 + parts[1] if len(parts) == 2 else parts[0] * 3600 + parts[1] * 60 + parts[2]


def norm(s):
    s = s.lower().replace("’", "'").replace("‘", "'").replace("'", "")
    s = re.sub(r"[^\w\s]|_", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def source_lines(relpath):
    """-> (list of (seconds or None, normalized text), style) for an input file, or None if it cannot be read."""
    if relpath in _lines_cache:
        return _lines_cache[relpath]
    path = ROOT / relpath
    result = None
    try:
        if path.exists():
            ext = path.suffix.lower()
            handler = convert_module().HANDLERS.get(ext)
            if handler:
                text, _ = handler(path)
                lines, style = [], None
                for ln in text.splitlines():
                    m = re.search(rf"(?<![\d:])({TS})(?![\d:])", ln)
                    if m:
                        style = style or ("hms" if m.group(1).count(":") == 2 else "ms")
                        lines.append((secs(m.group(1)), norm(ln[m.end():])))
                    elif ln.strip():
                        lines.append((None, norm(ln)))
                result = (lines, style)
    except SystemExit as e:
        add("WARN", "quote", relpath, f"could not read the file to check quotes: {e}")
    except Exception as e:
        add("WARN", "quote", relpath, f"could not read the file to check quotes ({type(e).__name__}: {e})")
    _lines_cache[relpath] = result
    return result


def quote_regex(q):
    parts = re.split(r"(\[[^\]]*\]|\.\.\.|…)", q)
    frags = []  # (normalized text, separator that follows)
    for p in parts:
        if p == "..." or p == "…":
            frags.append(("", "ellipsis"))
        elif p.startswith("[") and p.endswith("]"):
            frags.append(("", "bracket"))
        else:
            frags.append((norm(p), None))
    rx, pending = "", None
    for text, kind in frags:
        if kind:
            pending = r"(?: \w+)*?" if kind == "ellipsis" else r"(?: \w+){0,6}?"
            continue
        if not text:
            continue
        if rx:
            rx += (pending or "") + " "
        rx += re.escape(text)
        pending = None
    return re.compile(rx) if rx else None


def quote_check(where, text, srcfile, cited, code="quote"):
    """Every quoted passage in `text` must be in `srcfile`, word for word, at a cited timestamp if there is one."""
    src = source_lines(srcfile)
    if src is None:
        add("WARN", code, where, f"cannot check quotes: {srcfile} not found or not readable")
        return 0
    lines, style = src
    checked = 0
    quotes = [(m.group(1), m.start(), m.end()) for m in re.finditer(r'["“]([^"”\n]{3,}?)["”]', text)]
    for i, (q, s, e) in enumerate(quotes):
        rx = quote_regex(q)
        if not rx or len(norm(q).split()) < 2:
            continue
        checked += 1
        want = list(cited)
        if code == "quote" and where.startswith("Q-") or not cited:
            # Q rows: the timestamp is in a bracket after the quote, before the next quote
            nxt = quotes[i + 1][1] if i + 1 < len(quotes) else len(text)
            seg = text[e:min(nxt, e + 160)]
            m = re.search(rf"\(([^()]*?)({TS})", seg)
            want = [m.group(2)] if m else []
        at_ts = [t for (sec, t) in lines if sec is not None and sec in {secs(w) for w in want}] if want else None
        if want and not at_ts:
            add("ERROR", "quote", where, f'cites {", ".join(want)} but {srcfile} has no line at that time (quote: "{q[:50]}")')
            continue
        if at_ts is not None and want:
            # one cited line, or all cited lines read as one (a sentence can run across two lines)
            if any(rx.search(t) for t in at_ts + [" ".join(at_ts)]):
                continue
            elsewhere = [sec for (sec, t) in lines if sec is not None and rx.search(t)]
            if elsewhere:
                h = elsewhere[0]
                add("ERROR", "quote", where, f'quote is at {h // 3600:02d}:{h % 3600 // 60:02d}:{h % 60:02d}, not at {", ".join(want)}: "{q[:60]}"')
            else:
                add("ERROR", "quote", where, f'quote not word for word in {srcfile} at {", ".join(want)}: "{q[:60]}"')
        else:
            if not any(rx.search(t) for (_, t) in lines):
                add("ERROR", "quote", where, f'quote not found word for word in {srcfile}: "{q[:60]}"')
    return checked


def parse_sources(cell):
    """-> list of (file, [timestamps], point or None) from backticked `file @ ...` parts."""
    out = []
    for m in re.finditer(r"`((?:inputs|docs/fde-notes)/[^`@\s]+)\s*@?\s*([^`]*)`", cell):
        f, rest = m.group(1), m.group(2)
        out.append((f, re.findall(TS, rest), re.findall(r"point\s+\d+", rest)))
    return out


# ----------------------------------------------------------------------------- main checks
def main():
    global ROOT
    args = sys.argv[1:]
    quiet = "--quiet" in args
    ROOT = Path(args[args.index("--root") + 1]).resolve() if "--root" in args else find_root()
    docs = ROOT / "docs"

    R, rrows, _ = load_rows(docs / "requirements.md", "R", ["Status", "Source", "Blocked by"], "requirements")
    Q, qrows, _ = load_rows(docs / "open-questions.md", "Q", ["Priority", "Blocks", "Ask (client side)", "If no answer", "Status"], "questions")
    A, arows, _ = load_rows(docs / "assumptions.md", "A", ["Why we assumed it", "Status"], "assumptions")
    D = {}
    for f in sorted((docs / "decisions").glob("[0-9][0-9][0-9][0-9]-*.md")) if (docs / "decisions").is_dir() else []:
        if not f.name.startswith("0000"):
            D[f"D-{f.name[:4]}"] = f
    if not (rrows or qrows or arows):
        add("INFO", "table", "docs/", "no real R, Q or A rows yet: only the structure was checked")

    stake_names = []
    _, srows = read_table(docs / "stakeholders.md", "Name")
    for _, cells in srows:
        if cells and cells[0]:
            stake_names.append(cells[0])

    # ---- links, both ways
    for r in rrows:
        blocked = ids_in(r["Blocked by"], "Q")
        for q in blocked:
            if q not in Q:
                add("ERROR", "links", f'{r["_id"]}', f"Blocked by {q}, but no such question row")
            else:
                if r["_id"] not in ids_in(Q[q]["Blocks"], "R"):
                    add("ERROR", "links", f'{r["_id"]}', f"Blocked by {q}, but {q}'s Blocks does not list {r['_id']}")
                if Q[q]["Status"].startswith("ANSWERED") and not r["Status"].startswith("DROPPED"):
                    add("ERROR", "links", f'{r["_id"]}', f"still Blocked by {q}, which is ANSWERED: take it out")
        if not blocked and r["Blocked by"].strip().lower() not in ("none", "") and not r["Blocked by"].lower().startswith("none"):
            add("WARN", "links", r["_id"], f"Blocked by has no Q-id and is not 'none': {r['Blocked by'][:40]}")
    for q in qrows:
        for rid in ids_in(q["Blocks"], "R"):
            if rid not in R:
                add("ERROR", "links", q["_id"], f"Blocks {rid}, but no such requirement row")
            elif q["_id"] not in ids_in(R[rid]["Blocked by"], "Q") and not q["Status"].startswith(("ANSWERED", "DROPPED")):
                add("ERROR", "links", q["_id"], f"Blocks {rid}, but {rid}'s Blocked by does not list {q['_id']}")

    # ---- priority against Blocks (the S-4 rule)
    for q in qrows:
        if q["Status"].startswith(("ANSWERED", "DROPPED")):
            continue
        blocks = q["Blocks"]
        n = len(set(ids_in(blocks, "R")))
        scope = "scope sign-off" in blocks.lower()
        want = "P1" if (scope or n >= 3) else ("P2" if n >= 1 else "P3")
        if q["Priority"] != want:
            add("ERROR", "priority", q["_id"],
                f"is {q['Priority']} but blocks {n} requirement(s){' and scope sign-off' if scope else ''}: rule gives {want} "
                f"(P1 = scope sign-off or 3+, P2 = 1 or 2, P3 = none)")

    # ---- If no answer, A rows
    mentioned_a = set()
    for q in qrows:
        cell = q["If no answer"]
        aids = ids_in(cell, "A")
        mentioned_a.update(aids)
        if aids:
            for a in aids:
                if a not in A:
                    add("ERROR", "ifnone", q["_id"], f"If no answer names {a}, but no such assumption row")
        elif not re.match(r"none:\s*\S+(\s+\S+)", cell.strip(), re.I):
            add("ERROR", "ifnone", q["_id"], f"If no answer must be an A-id or 'none: reason', not: '{cell[:50]}'")
    for r in rrows:
        mentioned_a.update(ids_in(r["Source"] + " " + r.get("Client's words / reasoning", ""), "A"))
    for a in arows:
        qs = ids_in(a["Why we assumed it"], "Q")
        for qid in qs:
            if qid in Q and a["_id"] not in ids_in(Q[qid]["If no answer"], "A"):
                add("WARN", "ifnone", a["_id"], f"says it stands in for {qid}, but {qid}'s If no answer does not list {a['_id']}")
        if a["_id"] not in mentioned_a:
            add("WARN", "ifnone", a["_id"], "no question or requirement points to this assumption")

    # ---- Ask and one ask per row
    for q in qrows:
        ask = q["Ask (client side)"]
        if "UNKNOWN owner" not in ask and not any(re.search(rf"\b{re.escape(n)}\b", ask) for n in stake_names):
            add("WARN", "ask", q["_id"], f"Ask names nobody in stakeholders.md: '{ask[:50]}'")
        cell = re.sub(r'["“][^"”]*["”]', "", q["Question"])
        cell = re.sub(r"\([^)]*\)", "", cell)
        asks, also = cell.count("?"), len(re.findall(r"\bAlso:", q["Question"]))
        if asks > 1 or also:
            add("WARN", "ask", q["_id"], f"more than one ask in the row ({asks} question marks, {also} 'Also:' parts): one row, one ask. "
                                          "A part that needs its own answer is a new Q row")

    # ---- sources and quotes in R rows
    inputs_files = sorted(p.name for p in (ROOT / "inputs").glob("*") if p.is_file() and p.name != ".gitkeep") if (ROOT / "inputs").is_dir() else []
    short_cites = 0
    for r in rrows:
        status, src, rid = r["Status"], r["Source"], r["_id"]
        if status.startswith("DROPPED"):
            continue
        if src.lower().startswith("none"):
            if not status.startswith("ASSUMPTION"):
                add("ERROR", "source", rid, f"{status} row with no source ('{src[:30]}'): only an ASSUMPTION row may have none")
            else:
                aid = ids_in(src, "A")
                if not aid or aid[0] not in A:
                    add("ERROR", "source", rid, "ASSUMPTION row has no existing A-id in its Source cell")
            continue
        parsed = parse_sources(src)
        if not parsed:
            add("ERROR", "source", rid, f"no source file and time in: '{src[:50]}'")
            continue
        for f, stamps, points in parsed:
            if not (ROOT / f).exists():
                add("ERROR", "source", rid, f"cites {f}, which does not exist")
            if f.startswith("docs/fde-notes/") and status.startswith("CONFIRMED"):
                add("ERROR", "source", rid, f"CONFIRMED but cites {f}: FDE notes are not verbatim, so INFERRED at most")
            if f.startswith("docs/fde-notes/") and not points:
                add("WARN", "source", rid, f"cites {f} without 'point N'")
            if f.startswith("inputs/") and not stamps and not re.search(r"page|section|sent|p\.", src, re.I):
                add("WARN", "source", rid, f"cites {f} without a timestamp, page or sent date")
        if status.startswith(("CONFIRMED", "INFERRED")):
            words = r.get("Client's words / reasoning", "")
            if status.startswith("CONFIRMED") and not re.search(r'["“][^"”]{3,}["”]', words):
                add("ERROR", "source", rid, "CONFIRMED but there is no quote in the Client's words cell")
            for f, stamps, points in parsed:
                if f.startswith("inputs/"):
                    sl = source_lines(f)
                    if sl and sl[1] == "hms" and any(t.count(":") == 1 for t in stamps):
                        short_cites += 1
                    quote_check(rid, words, f, stamps)
                    break
    if short_cites:
        add("INFO", "quote", "docs/requirements.md",
            f"{short_cites} requirement(s) cite mm:ss for a file that writes hh:mm:ss (they match on the seconds). "
            "New rows should copy the timestamp as written in the file")

    # ---- quotes in Q rows, and closed rows
    for q in qrows:
        files = re.findall(r"inputs/[^\s)`;,]+", q["Question"])
        f = files[0] if files else (f"inputs/{inputs_files[0]}" if len(inputs_files) == 1 else None)
        if f:
            quote_check(q["_id"], q["Question"], f, [])
        if q["Status"].startswith("ANSWERED"):
            ans = q.get("Answer + source", "")
            if not ans.strip():
                add("ERROR", "closed", q["_id"], "ANSWERED but the Answer + source cell is empty")
            elif "inputs/" not in ans:
                add("ERROR", "closed", q["_id"], "ANSWERED without a source in inputs/ (an FDE note alone cannot close a question)")

    # ---- client drafts and question maps
    cdir = docs / "client"
    drafts = sorted(p for p in cdir.glob("*.md") if not p.name.startswith(".")) if cdir.is_dir() else []
    leak = re.compile(r"\b[RQAD]-\d{3,4}\b|CONFIRMED|INFERRED|ASSUMPTION|UNVERIFIED|inputs/|docs/|\.md\b|rule 5", re.I)
    for p in drafts:
        text = p.read_text(encoding="utf-8")
        f = rel(p)
        for n, ln in enumerate(text.splitlines(), 1):
            for m in leak.finditer(ln):
                add("ERROR", "client", f"{f}:{n}", f"internal word or id in a client draft: '{m.group(0)}'")
            if ln.startswith("|"):
                add("WARN", "client", f"{f}:{n}", "table in a client draft (does not read on a phone)")
        wc = len(text.split())
        if wc > 250:
            add("WARN", "client", f, f"{wc} words (aim for about 250 or fewer)")
        for ph in sorted(set(re.findall(r"\[[^\]]*(?:FDE|fill|date)[^\]]*\]", text, re.I))):
            add("INFO", "client", f, f"placeholder for the FDE to fill before sending: {ph}")
        # the map
        mp = docs / "question-maps" / f"{p.stem}-map.md"
        if not mp.exists():
            add("ERROR", "map", f, f"no question map at {rel(mp)}: answers cannot be filed without it")
            continue
        _, mrows = read_table(mp, "#")
        sect = text.split("Our questions", 1)[-1].split("**What we suggest", 1)[0]
        numbered = re.findall(r"^\s*(\d+)\.\s+(.*)$", sect, re.M)
        mapped = {}
        for n, cells in mrows:
            qids = ids_in(" ".join(cells), "Q")
            if cells and cells[0].isdigit() and qids:
                mapped[cells[0]] = qids[0]
        if set(mapped) != {n for n, _ in numbered}:
            add("ERROR", "map", rel(mp), f"draft has questions {sorted(n for n, _ in numbered)} but the map has {sorted(mapped)}")
        for n, textq in numbered:
            qid = mapped.get(n)
            if not qid:
                continue
            if qid not in Q:
                add("ERROR", "map", rel(mp), f"question {n} maps to {qid}, which does not exist")
                continue
            who = re.match(r"([^:]{2,40}):", textq)
            if who:
                for name in re.split(r",| and ", who.group(1)):
                    name = name.strip()
                    if name and name not in Q[qid]["Ask (client side)"]:
                        add("WARN", "map", rel(mp), f"draft asks {name} (question {n}), but {qid}'s Ask does not name {name}")

    # ---- every id mentioned has a row
    all_ids = {"R": set(R), "Q": set(Q), "A": set(A), "D": set(D)}
    for p in sorted(docs.rglob("*.md")):
        if p.parent.name in ("client", "reviews") or p.name == "0000-template.md":
            continue  # drafts have no ids; reviews quote bad ids as evidence; the template is a pattern
        for n, ln in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            for pre in "RQAD":
                for i in set(ids_in(ln, pre)):
                    if i not in all_ids[pre]:
                        add("ERROR", "ids", f"{rel(p)}:{n}", f"mentions {i}, but there is no such row or file")

    # ---- decisions
    for did, f in D.items():
        t = f.read_text(encoding="utf-8")
        status = re.search(r"\*\*Status:\*\*\s*(\S+)", t)
        change = re.search(r"\*\*Can be changed by:\*\*\s*(.*)", t)
        if not change or not ids_in(change.group(1), "Q"):
            add("ERROR", "decision", rel(f), "no Q-id under 'Can be changed by'")
        if status and status.group(1).startswith("CONFIRMED"):
            src = t.split("## Source", 1)[-1].split("##", 1)[0]
            if "inputs/" not in src:
                add("ERROR", "decision", rel(f), "CONFIRMED without a client source in inputs/")
    if not D:
        add("INFO", "decision", "docs/decisions", "no decisions yet")

    # ---- counts against HANDOFF.md and engagement.md
    nR, nQ, nA = len(R), len(Q), len(A)
    inf = sum(1 for r in rrows if r["Status"].startswith("INFERRED"))
    p1 = sum(1 for q in qrows if q["Priority"] == "P1" and q["Status"].startswith("OPEN"))
    openq = sum(1 for q in qrows if q["Status"].startswith("OPEN"))
    for name in ("HANDOFF.md", "engagement.md"):
        fp = docs / name
        if not fp.exists():
            continue
        t = fp.read_text(encoding="utf-8")
        for pat, actual, label in ((r"(\d+) R rows", nR, "R rows"), (r"(\d+) Q rows", nQ, "Q rows"),
                                   (r"(\d+) A rows", nA, "A rows"), (r"\((\d+) INFERRED\)", inf, "INFERRED requirements"),
                                   (r"\((\d+) P1", p1, "open P1 questions")):
            for m in re.finditer(pat, t):
                if int(m.group(1)) != actual:
                    add("WARN", "counts", name, f"says {m.group(1)} {label}, the tables have {actual}")

    # ---- scope
    eng = (docs / "engagement.md")
    if eng.exists():
        t = eng.read_text(encoding="utf-8")
        agreed = re.search(r"\*\*Scope status:\*\*\s*AGREED", t)
        if agreed:
            by = re.search(r"\*\*Agreed by[^*]*\*\*\s*(.*)", t)
            if not by or not by.group(1).strip():
                add("ERROR", "scope", "docs/engagement.md", "Scope status is AGREED but 'Agreed by' is empty")
            if p1:
                add("WARN", "scope", "docs/engagement.md", f"Scope status is AGREED but {p1} P1 question(s) are still OPEN")

    # ---- report
    order = {"ERROR": 0, "WARN": 1, "INFO": 2}
    by_sev = Counter(s for s, *_ in FINDINGS)
    by_code = defaultdict(Counter)
    for s, c, *_ in FINDINGS:
        by_code[c][s] += 1
    print(f"check.py  root={ROOT.name}  R {nR} ({inf} INFERRED) · Q {nQ} ({openq} open, {p1} open P1) · "
          f"A {nA} · D {len(D)} · client drafts {len(drafts)}")
    shown = [f for f in FINDINGS if not (quiet and f[0] != "ERROR")]
    for sev, code, where, msg in sorted(shown, key=lambda f: (order[f[0]], f[1], f[2])):
        print(f"{sev:<5}  {code:<8}  {where}  {msg}")
    print()
    print("Counts: " + " · ".join(f"{s} {by_sev.get(s, 0)}" for s in order))
    for c in sorted(by_code):
        print(f"  {c:<9} " + ", ".join(f"{s} {n}" for s, n in sorted(by_code[c].items(), key=lambda x: order[x[0]])))
    return 1 if by_sev.get("ERROR") else 0


if __name__ == "__main__":
    sys.exit(main())
