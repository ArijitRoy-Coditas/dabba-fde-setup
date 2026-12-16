#!/usr/bin/env python3
"""Allowed and blocked commands for guard_bash.py. Run after any change to the guard:

    python3 .claude/hooks/test_guard_bash.py

Add a line to ALLOWED when the guard blocks something harmless, and to BLOCKED when something harmful got through.
The first two ALLOWED lines are the real false positives from the first client run (setup feedback S-2).
Exit 0 = all as expected. Exit 1 = a list of the commands the guard got wrong.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import guard_bash  # noqa: E402

PROJECT = os.path.dirname(os.path.dirname(HERE))

ALLOWED = [
    # real false positives from the first run
    "unzip -p inputs/dabba-discovery-call.docx word/document.xml | head -c 200",
    "grep -n 'quote from inputs/ file' docs/intake/dabba-discovery-call.md",
    # more reads
    "unzip -l inputs/a.docx",
    "grep -rn 'inputs/' docs/ CLAUDE.md",
    "grep -n 'Q-001 -> inputs/dabba.docx @ 00:44' docs/open-questions.md 2>&1 | head",
    "cat inputs/a.txt",
    "ls -la inputs",
    "head -20 inputs/a.txt | wc -l",
    "sed -n '1,5p' inputs/a.txt",
    "find inputs -name '*.docx'",
    "pdftotext inputs/a.pdf -",
    "pdftotext inputs/a.pdf /tmp/a.txt",
    "cp inputs/a.docx /tmp/a.docx",
    "cp inputs/a.docx docs/intake/",
    "git add inputs/dabba-discovery-call.docx",
    "git status --short",
    "git log --oneline -- inputs/",
    "git commit -m 'add inputs/a.docx'",
    "wc -w docs/client/*.md",
    "for f in inputs/*; do wc -c \"$f\"; done",
    "bash -c 'cat inputs/a.txt'",
    "cd inputs && ls && cat a.txt",
    "cd inputs && cd .. && echo x > docs/a.md",
    "pushd inputs && ls && popd && echo x > docs/a.md",
    "ls docs/inputs",
    "mkdir -p docs/inputs-notes",
    # text about inputs is not a write
    "echo 'see inputs/x' > docs/note.md",
    "cat > docs/a.md <<'EOF'\nthe file went > inputs/foo and rm inputs/bar\nEOF",
    "sed -i 's/inputs/evidence/' docs/a.md",
    "unzip -o foo.zip -d /tmp/x",
    # our own scripts
    "python3 .claude/skills/intake/convert.py inputs/a.docx",
    "python3 .claude/skills/requirements-skeptic/check.py",
    "python3 .claude/hooks/test_guard_bash.py",
    # ordinary work
    "python3 -c 'print(1)'",
    "echo hi > /tmp/x.txt",
]

BLOCKED = [
    # redirects
    "echo x > inputs/a.txt",
    "cat y >> ./inputs/b",
    "echo x 2>&1 > inputs/a",
    "echo hi &> inputs/a",
    "echo x > \"$P/inputs/a\"",
    "cd inputs && echo x > a.txt",
    "cd inputs; echo x >> a.txt",
    "bash -c 'echo x > inputs/a'",
    # file commands
    "rm inputs/a.txt",
    "rm -rf inputs",
    "cd inputs && rm -rf *",
    "mv inputs/a.txt docs/",
    "mv docs/a inputs/",
    "cp docs/a.md inputs/",
    "cp -t inputs docs/a.md",
    "install -m 644 a inputs/b",
    "touch inputs/new",
    "truncate -s 0 inputs/a",
    "chmod 000 inputs/a",
    "ln -s x inputs/a",
    "dd if=/dev/zero of=inputs/a",
    "echo x | tee -a inputs/a",
    "sed -i 's/a/b/' inputs/a.txt",
    "sed -i.bak 's/a/b/' inputs/a.txt",
    "sed -n 'w inputs/a' docs/b",
    "awk '{print > \"inputs/a\"}' docs/b",
    "sort -o inputs/a docs/b",
    "pdftotext docs/a.pdf inputs/a.txt",
    "find inputs -delete",
    "find inputs -name x -exec rm {} \\;",
    "for f in docs/*; do cp $f inputs/; done",
    # archives
    "unzip foo.zip -d inputs/",
    "cd inputs && unzip foo.zip",
    "tar -xf a.tar -C inputs",
    # git
    "git checkout -- inputs/a.txt",
    "git rm inputs/a",
    "git mv inputs/a docs/a",
    "git restore inputs/a",
    "git clean -fd inputs",
    # scripts we do not know
    "python3 -c \"open('inputs/a','w').write('x')\"",
    "python3 evil.py inputs/a",
    "python3 - <<'EOF'\nopen('inputs/a','w')\nEOF",
    "somecmd inputs/a",
    # secrets
    "cat .env",
    "cat server.pem",
    "cat credentials.json",
    "ls secrets/",
]


def main():
    wrong = []
    for cmd in ALLOWED:
        reason = guard_bash.evaluate(cmd, PROJECT, PROJECT)
        if reason:
            wrong.append(f"should be ALLOWED but was blocked: {cmd!r}\n    {reason}")
    for cmd in BLOCKED:
        if guard_bash.evaluate(cmd, PROJECT, PROJECT) is None:
            wrong.append(f"should be BLOCKED but was allowed: {cmd!r}")
    print(f"{len(ALLOWED)} allowed, {len(BLOCKED)} blocked checked; {len(wrong)} wrong")
    for w in wrong:
        print(" -", w)
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
