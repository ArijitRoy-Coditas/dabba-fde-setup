#!/usr/bin/env python3
"""Convert one raw client file to plain text so /intake can read and cite it.

Usage: python3 .claude/skills/intake/convert.py inputs/<file> [--out docs/intake/<name>.transcript.md]

Reads: .docx, .pdf (needs `pdftotext`), .vtt, .srt, .txt, .md, .eml.
Writes: docs/intake/<name>.transcript.md (never anywhere inside inputs/). Standard library only.
Prints what it could not carry over (tables, comments, images, pages with no text) so nothing is lost quietly.
Exit 0 = written. Exit 1 = not written (the reason is printed).
"""
import re
import shutil
import subprocess
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
HMS = re.compile(r"\b\d{1,2}:\d{2}:\d{2}\b")


def project_root():
    here = Path(__file__).resolve()
    for p in here.parents:
        if (p / ".claude").is_dir() and (p / "CLAUDE.md").exists():
            return p
    return Path.cwd()


def run_text(p):
    """Text of one paragraph; bold runs wrapped in ** **, tabs and breaks kept as spaces."""
    parts = []
    for r in p.iter(W + "r"):
        bold = r.find(f"{W}rPr/{W}b") is not None
        txt = ""
        for el in r:
            if el.tag == W + "t":
                txt += el.text or ""
            elif el.tag in (W + "tab", W + "br"):
                txt += " "
        if not txt:
            continue
        parts.append(f"**{txt.strip()}**" + (" " if txt.endswith(" ") else "") if bold and txt.strip() else txt)
    return "".join(parts).strip()


def docx_to_text(path):
    notes = []
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        root = ET.fromstring(z.read("word/document.xml"))
        body = root.find(W + "body")
        out = []
        tables = 0

        def walk(parent):
            nonlocal tables
            for el in parent:
                if el.tag == W + "p":
                    t = run_text(el)
                    if t:
                        out.append(t)
                elif el.tag == W + "tbl":
                    tables += 1
                    for tr in el.iter(W + "tr"):
                        cells = []
                        for tc in tr.findall(W + "tc"):
                            cells.append(" ".join(filter(None, (run_text(p) for p in tc.iter(W + "p")))))
                        out.append("| " + " | ".join(cells) + " |")
                elif el.tag in (W + "sdt", W + "sdtContent"):
                    walk(el)

        walk(body)
        if tables:
            notes.append(f"{tables} table(s) copied as rows with `|` between cells (layout lost)")
        for name, label in (("word/comments.xml", "comments"), ("word/footnotes.xml", "footnotes"),
                            ("word/endnotes.xml", "endnotes")):
            if name in names:
                items = [c for c in ET.fromstring(z.read(name)) if "".join(c.itertext()).strip()]
                if items:
                    notes.append(f"{len(items)} {label} in the file are NOT copied: read them in the original")
        if any(n.startswith("word/header") or n.startswith("word/footer") for n in names):
            hf = [n for n in names if re.match(r"word/(header|footer)\d*\.xml", n)
                  and "".join(ET.fromstring(z.read(n)).itertext()).strip()]
            if hf:
                notes.append("headers or footers with text are NOT copied")
        media = [n for n in names if n.startswith("word/media/")]
        if media:
            notes.append(f"{len(media)} image(s) NOT copied (text inside images is not read)")
        if b"<w:ins " in z.read("word/document.xml") or b"<w:del " in z.read("word/document.xml"):
            notes.append("tracked changes present: inserted and deleted text are both copied as plain text")
    return "\n\n".join(out), notes


def pdf_to_text(path):
    if not shutil.which("pdftotext"):
        raise SystemExit("cannot convert a PDF: `pdftotext` is not installed. Ask the FDE for a text copy.")
    res = subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True, text=True)
    if res.returncode != 0:
        raise SystemExit(f"pdftotext failed: {res.stderr.strip()}")
    pages = res.stdout.split("\f")
    if pages and not pages[-1].strip():
        pages.pop()
    notes, out = [], []
    empty = [str(i) for i, pg in enumerate(pages, 1) if not pg.strip()]
    for i, pg in enumerate(pages, 1):
        out.append(f"--- page {i} ---\n\n{pg.strip()}")
    if empty:
        notes.append(f"page(s) {', '.join(empty)} had no text (scanned image?). NOT read; needs OCR or the FDE")
    if not pages or not any(pg.strip() for pg in pages):
        raise SystemExit("the PDF has no text layer (a scan). Nothing written. Ask the FDE for a text copy or OCR it.")
    notes.append("page breaks marked `--- page N ---`: cite the page number, not a line number")
    return "\n\n".join(out), notes


def vtt_to_text(path):
    """WebVTT / SRT: one line per cue, `**speaker** hh:mm:ss text`; cue numbers and settings dropped."""
    raw = Path(path).read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
    out = []
    for block in re.split(r"\n\s*\n", raw):
        lines = [ln for ln in block.strip().split("\n") if ln.strip()]
        lines = [ln for ln in lines if not re.fullmatch(r"WEBVTT.*|\d+|NOTE.*", ln.strip())]
        if not lines:
            continue
        m = re.match(r"(\d{1,2}:)?(\d{2}):(\d{2})[.,]\d+\s+-->", lines[0])
        if not m:
            out.append(" ".join(lines))
            continue
        ts = f"{int((m.group(1) or '0:').rstrip(':')):02d}:{m.group(2)}:{m.group(3)}"
        text = " ".join(lines[1:])
        sp = re.match(r"<v ([^>]+)>(.*)", text)
        text = f"**{sp.group(1)}** {sp.group(2)}" if sp else text
        text = re.sub(r"</?v[^>]*>|</?c[^>]*>", "", text)
        out.append(f"{ts} {text}" if not sp else text.replace("** ", f"** {ts} ", 1))
    return "\n\n".join(out), ["cue numbers and styling dropped; timestamps are the cue start times"]


def plain_to_text(path):
    return Path(path).read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n").strip(), []


HANDLERS = {".docx": docx_to_text, ".pdf": pdf_to_text, ".vtt": vtt_to_text, ".srt": vtt_to_text,
            ".txt": plain_to_text, ".md": plain_to_text, ".eml": plain_to_text}


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    out_arg = None
    if "--out" in argv:
        out_arg = argv[argv.index("--out") + 1]
        args = [a for a in args if a != out_arg]
    if len(args) != 1:
        print(__doc__)
        return 1
    root = project_root()
    src = Path(args[0]).resolve()
    if not src.is_file():
        print(f"not a file: {args[0]}")
        return 1
    ext = src.suffix.lower()
    if ext not in HANDLERS:
        print(f"cannot convert {ext or 'this'} files. Supported: {', '.join(sorted(HANDLERS))}. "
              "Ask the FDE for a docx, pdf or text copy. Nothing written.")
        return 1
    out = Path(out_arg).resolve() if out_arg else root / "docs" / "intake" / f"{src.stem}.transcript.md"
    if (root / "inputs").resolve() in out.parents or out == (root / "inputs").resolve():
        print("refusing to write inside inputs/: it is read-only evidence.")
        return 1
    try:
        text, notes = HANDLERS[ext](src)
    except zipfile.BadZipFile:
        print("not a valid docx (could not open it as a zip). Nothing written.")
        return 1
    if not text.strip():
        print("no text found in the file. Nothing written.")
        return 1
    try:
        shown = src.relative_to(root)
    except ValueError:
        shown = src
    stamps = "hh:mm:ss" if HMS.search(text) else ("mm:ss" if re.search(r"\b\d{1,2}:\d{2}\b", text) else None)
    ts_line = (f"timestamps are written `{stamps}` in the file: cite them exactly as written, "
               f"e.g. `{shown} @ {'00:03:21' if stamps == 'hh:mm:ss' else '03:21'}`") if stamps else \
        "no timestamps found: cite a page, section or sent date"
    head = [
        f"# {src.stem} (converted text)",
        "",
        f"> **Converted from `{shown}`** by `.claude/skills/intake/convert.py`. Text is copied as it is in the file,",
        "> including its transcription errors. Nothing is fixed here; fixes go in the intake note.",
        f"> **Cite the ORIGINAL, not this file:** {ts_line}.",
    ]
    for n in notes:
        head.append(f"> **Not carried over / note:** {n}.")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(head) + "\n\n---\n\n" + text + "\n", encoding="utf-8")
    words = len(text.split())
    try:
        print(f"wrote {out.relative_to(root)}  ({words} words, {len(text.splitlines())} lines)")
    except ValueError:
        print(f"wrote {out}  ({words} words, {len(text.splitlines())} lines)")
    for n in notes:
        print(f"  note: {n}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
