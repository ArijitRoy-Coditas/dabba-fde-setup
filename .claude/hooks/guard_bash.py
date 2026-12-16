#!/usr/bin/env python3
"""PreToolUse hook on Bash: stop accidents on inputs/ and secret files.

- Blocks any command that mentions .env / .env.* / *.pem / *.key / credentials* / secrets/
- Blocks WRITING to the inputs/ folder: a redirect into it, rm/mv/touch/chmod/ln on it, cp or tee into it,
  sed -i, find -delete/-exec, unzip/tar extracting into it, a git command that changes files in it,
  and a script we do not know (python, perl, ...) that is handed an inputs/ path.
- Reading is fine, and so is the word "inputs" inside a pattern, a quote or a text: cat, grep, ls, head,
  unzip -p/-l, pdftotext, git add, and our own scripts convert.py and check.py.
- Paths are resolved (cd is followed), so only the real <project>/inputs folder counts, not any folder with that name.

This is a guard against accidents, not against someone trying to get around it.
Exit 2 blocks the command and shows stderr to Claude.
Tests: python3 .claude/hooks/test_guard_bash.py
"""
import json
import os
import re
import shlex
import sys

SECRET_PATTERNS = [
    r"(?<![\w.])\.env(?:\.[\w.-]*)?(?!\w)",          # .env, .env.local
    r"\.(?:pem|key)(?!\w)",                            # x.pem, x.key
    r"(?:^|[\s/\"'=])credentials",                     # credentials*, path/credentials*
    r"(?:^|[\s/\"'=])secrets/",                        # secrets/ directory
]

# Cannot write by themselves; flags that make them write are checked below.
READ_ONLY = {
    "cat", "grep", "egrep", "fgrep", "rg", "head", "tail", "ls", "wc", "file", "stat", "diff", "less", "more",
    "cut", "uniq", "tr", "nl", "strings", "du", "tree", "echo", "printf", "pwd", "md5sum", "sha1sum", "sha256sum",
    "sha512sum", "cksum", "od", "hexdump", "base64", "jq", "realpath", "basename", "dirname", "readlink", "test",
    "[", "true", "false", "date", "pdfinfo", "zipinfo", "column", "fold", "expand", "paste", "comm", "join", "tac",
    "rev", "fmt", "which", "type", "wait", "sleep", "env", "id", "whoami", "uname", "df", "nproc", "sort", "awk",
    "gawk", "sed", "find", "unzip", "tar", "git", "pdftotext", "xxd", "cd", "pushd", "popd", "export", "unset",
    "set", "alias",
}
WRITES_ANY_ARG = {"rm", "rmdir", "unlink", "shred", "truncate", "touch", "chmod", "chown", "chgrp", "chattr", "setfacl",
                  "mv", "mkdir", "mkfifo", "mknod", "ln"}
DEST_LAST = {"cp", "install", "rsync", "scp"}
TWO_ARG_OUT = {"pdftotext", "pdftoppm", "xxd"}          # second plain argument is a file they write
FIND_WRITE_FLAGS = {"-delete", "-exec", "-execdir", "-ok", "-okdir", "-fprint", "-fprintf", "-fls", "-fprint0"}
GIT_SAFE = {"status", "log", "diff", "show", "add", "ls-files", "blame", "branch", "rev-parse", "remote", "config",
            "commit", "push", "fetch", "tag", "check-ignore", "diff-tree", "describe", "shortlog", "grep", "ls-tree",
            "cat-file", "rev-list", "reflog", "stash-list", "version", "help", "init", "clone"}
INTERPRETERS = re.compile(r"^(python[\d.]*|node|nodejs|perl|ruby|php|deno|bun|lua|Rscript)$")
SHELLS = {"bash", "sh", "zsh", "dash", "ksh"}
WRAPPERS = {"env", "sudo", "nohup", "time", "command", "exec", "nice", "builtin", "stdbuf", "timeout"}
LEAD_KEYWORDS = {"if", "then", "else", "elif", "while", "until", "do", "!", "{", "}"}
SKIP_KEYWORDS = {"for", "case", "select", "fi", "done", "esac", "in", ";;"}
OUR_SCRIPTS = (".claude/skills/intake/convert.py", ".claude/skills/requirements-skeptic/check.py",
               ".claude/hooks/test_guard_bash.py")


class Block(Exception):
    pass


def find_project(cwd):
    p = os.environ.get("CLAUDE_PROJECT_DIR")
    if p:
        return p
    d = cwd
    while d and d != os.path.dirname(d):
        if os.path.isdir(os.path.join(d, ".claude")):
            return d
        d = os.path.dirname(d)
    return cwd


class Ctx:
    def __init__(self, cwd, project):
        self.cwd = os.path.realpath(cwd)
        self.stack = []
        self.project = os.path.realpath(project)
        self.inputs = os.path.join(self.project, "inputs")
        self.scripts = {os.path.realpath(os.path.join(self.project, s)) for s in OUR_SCRIPTS}

    def inside(self, path, cwd=None):
        """Is this path the inputs/ folder or something inside it?"""
        if re.search(r"[$`]", path) and re.search(r"(?:^|/)inputs(?:/|$)", path):
            return True  # unresolved variable next to inputs: assume yes
        p = os.path.expanduser(path)
        if re.search(r"[$`]", p):
            return False
        if not os.path.isabs(p):
            p = os.path.join(cwd or self.cwd, p)
        p = os.path.realpath(p)
        return p == self.inputs or p.startswith(self.inputs + os.sep)

    @property
    def cwd_in_inputs(self):
        return self.inside(".")


def check_secrets(cmd):
    for pat in SECRET_PATTERNS:
        if re.search(pat, cmd):
            raise Block(
                "command mentions a secret/credential file (.env, *.pem, *.key, "
                "credentials*, secrets/). Secrets are off limits. If this is a false "
                "match (e.g. the word 'credentials' in a search), rephrase the command."
            )


def strip_heredocs(cmd):
    """Remove heredoc bodies (they are text, not commands). Returns (command without bodies, [bodies])."""
    bodies, out, lines, i = [], [], cmd.split("\n"), 0
    pending = []
    while i < len(lines):
        line = lines[i]
        if pending:
            delim = pending[0]
            if line.strip() == delim:
                pending.pop(0)
            else:
                bodies.append(line)
            i += 1
            continue
        out.append(line)
        for m in re.finditer(r"<<-?\s*(['\"]?)(\w+)\1", line):
            pending.append(m.group(2))
        i += 1
    return "\n".join(out), "\n".join(bodies)


def lex(cmd):
    lx = shlex.shlex(cmd, posix=True, punctuation_chars=";&|<>()\n")
    lx.whitespace_split = True
    lx.whitespace = " \t\r"
    return list(lx)


def split_segments(tokens):
    """-> list of (words, [(redirect op, target)]). Quoted text is one word, so quoted > or ; never splits."""
    segs, words, redirs, i = [], [], [], 0
    sep_chars = set(";&|()\n")
    while i < len(tokens):
        t = tokens[i]
        if ("<" in t or ">" in t) and set(t) <= set("<>&|"):
            if words and re.fullmatch(r"\d", words[-1]):
                words.pop()                      # the 2 in 2>/dev/null
            tgt = tokens[i + 1] if i + 1 < len(tokens) else ""
            i += 2
            if t.endswith("&") and (tgt.isdigit() or tgt == "-"):
                continue                         # 2>&1 style, no file
            if ">" in t:
                redirs.append((t, tgt))
            continue
        if set(t) <= sep_chars:
            if words or redirs:
                segs.append((words, redirs))
            words, redirs = [], []
            i += 1
            continue
        words.append(t)
        i += 1
    if words or redirs:
        segs.append((words, redirs))
    return segs


def positionals(args):
    return [a for a in args if a == "-" or not a.startswith("-")]


def opt_value(args, short, long=None):
    """Value of `-x VAL`, `-xVAL`, `--long VAL`, `--long=VAL`."""
    for i, a in enumerate(args):
        if a == short and i + 1 < len(args):
            return args[i + 1]
        if long and a == long and i + 1 < len(args):
            return args[i + 1]
        if long and a.startswith(long + "="):
            return a.split("=", 1)[1]
        if a.startswith(short) and len(a) > len(short) and not a.startswith("--"):
            return a[len(short):]
    return None


def check_segment(words, ctx, bodies, depth):
    # leading VAR=value, wrappers and shell keywords
    while words:
        w = words[0]
        base = os.path.basename(w)
        if re.fullmatch(r"\w+=\S*", w):
            words = words[1:]
        elif base in WRAPPERS:
            words = words[1:]
            while words and (words[0].startswith("-") or re.fullmatch(r"\w+=\S*", words[0]) or words[0].isdigit()):
                words = words[1:]
        elif w in LEAD_KEYWORDS:
            words = words[1:]
        else:
            break
    if not words or words[0] in SKIP_KEYWORDS:
        return
    name, args = os.path.basename(words[0]), words[1:]
    pos = positionals(args)
    why = f"'{name}' would change inputs/. inputs/ is read-only evidence (reading with cat, grep, ls, unzip -p is fine)."

    if name in ("cd", "pushd"):
        target = pos[-1] if pos else None
        if name == "pushd":
            ctx.stack.append(ctx.cwd)
        if target and not re.search(r"[$`]", target):
            t = os.path.expanduser(target)
            ctx.cwd = os.path.realpath(t if os.path.isabs(t) else os.path.join(ctx.cwd, t))
        return
    if name == "popd":
        if ctx.stack:
            ctx.cwd = ctx.stack.pop()
        return

    if name in SHELLS:
        c = opt_value(args, "-c")
        if c is None and "-c" in args:
            i = args.index("-c")
            c = args[i + 1] if i + 1 < len(args) else None
        if c:
            check_inputs(c, ctx, depth + 1)
            return
        if pos and ctx.inside(pos[0]):
            raise Block(f"'{name}' runs a script inside inputs/. inputs/ holds evidence, not code.")
        return

    if INTERPRETERS.match(name):
        script = pos[0] if pos else None
        if script and os.path.realpath(script if os.path.isabs(script) else os.path.join(ctx.cwd, script)) in ctx.scripts:
            return
        text = " ".join(args) + "\n" + bodies
        if any(ctx.inside(a) for a in pos) or ctx.cwd_in_inputs or re.search(r"\binputs\b", text):
            raise Block(
                f"'{name}' with an inputs/ path or text: I cannot tell if it writes there. To read an input use "
                "`python3 .claude/skills/intake/convert.py inputs/<file>`; to read it raw use cat, grep, unzip -p."
            )
        return

    if name in WRITES_ANY_ARG:
        if any(ctx.inside(a) for a in pos) or (not pos and ctx.cwd_in_inputs):
            raise Block(why)
        return
    if name in DEST_LAST or (name in TWO_ARG_OUT and len(pos) >= 2):
        target = opt_value(args, "-t", "--target-directory")
        target = target or (pos[-1] if pos else None)
        if target and ctx.inside(target):
            raise Block("writing into inputs/. Copying or converting out of inputs/ is fine.")
        return
    if name == "tee":
        if any(ctx.inside(a) for a in pos):
            raise Block(why)
        return
    if name == "dd":
        if any(a.startswith("of=") and ctx.inside(a[3:]) for a in args):
            raise Block(why)
        return
    if name in ("sed", "perl", "ruby"):
        in_place = any(a == "--in-place" or (a.startswith("-") and not a.startswith("--") and "i" in a[1:]) for a in args)
        if in_place and (any(ctx.inside(a) for a in pos) or ctx.cwd_in_inputs):
            raise Block(why)
        if name == "sed" and any(re.search(r"(?:^|[;{}\s])w\s*\S*inputs", a) for a in args):
            raise Block(why)
        return
    if name in ("awk", "gawk"):
        if "-i" in args and any(ctx.inside(a) for a in pos):
            raise Block(why)
        if any(re.search(r">>?\s*\"?[^\s\"]*inputs", a) for a in args):
            raise Block(why)
        return
    if name == "sort":
        out = opt_value(args, "-o", "--output")
        if out and ctx.inside(out):
            raise Block(why)
        return
    if name == "find":
        starts = []
        for a in args:
            if a.startswith("-") or a in ("(", ")", "!"):
                break
            starts.append(a)
        in_scope = any(ctx.inside(s) for s in starts) or (not starts and ctx.cwd_in_inputs)
        if in_scope and FIND_WRITE_FLAGS & set(args):
            raise Block(why)
        return
    if name == "unzip":
        letters = "".join(a[1:] for a in args if a.startswith("-") and not a.startswith("--") and len(a) > 1)
        if any(ch in letters for ch in "plvtZzc"):
            return                                # list, test or print to the screen: read-only
        d = opt_value(args, "-d")
        if (d and ctx.inside(d)) or (not d and ctx.cwd_in_inputs):
            raise Block("unzip would extract into inputs/. Extract somewhere else (-d /tmp/x), or read with unzip -p.")
        return
    if name == "tar":
        first = args[0] if args else ""
        mode = ("".join(a for a in args if a.startswith("-") and not a.startswith("--")) + (first if not first.startswith("-") else "")).replace("-", "")
        mode += " ".join(a for a in args if a.startswith("--"))
        d = opt_value(args, "-C", "--directory")
        f = opt_value(args, "-f", "--file")
        if ("x" in mode or "--extract" in mode) and ((d and ctx.inside(d)) or (not d and ctx.cwd_in_inputs)):
            raise Block("tar would extract into inputs/. Extract somewhere else (-C /tmp/x).")
        if re.search(r"[cru]", re.sub(r"--\S+", "", mode)) and f and ctx.inside(f):
            raise Block("tar would write an archive into inputs/.")
        return
    if name == "git":
        i = 0
        while i < len(args) and args[i].startswith("-"):
            i += 2 if args[i] in ("-C", "-c") else 1
        sub = args[i] if i < len(args) else ""
        rest = args[i + 1:]
        touches = any(ctx.inside(a) for a in rest if not a.startswith("-"))
        if sub in GIT_SAFE:
            return
        if sub in ("checkout", "restore", "reset", "clean", "rm", "mv", "stash", "apply", "am", "switch",
                   "cherry-pick", "revert", "rebase", "merge", "pull") and (touches or ctx.cwd_in_inputs and sub in ("rm", "mv", "clean")):
            raise Block(f"'git {sub}' would change files in inputs/. inputs/ is read-only evidence.")
        if not sub:
            return
        if touches:
            raise Block(f"'git {sub}' on inputs/: not on the safe list (status, log, diff, show, add, ls-files, blame ...).")
        return
    if name in READ_ONLY:
        return

    # A command we do not know, handed a path in inputs/ (or run from inside it): fail closed.
    if any(ctx.inside(a) for a in pos) or (ctx.cwd_in_inputs and pos):
        raise Block(
            f"'{name}' on inputs/ is not on the read-only list, so I cannot tell if it writes there. "
            "inputs/ is read-only evidence (cat, grep, ls, head, unzip -p, pdftotext are fine)."
        )


def check_inputs(cmd, ctx, depth=0):
    if depth > 4:
        raise Block("shell nesting too deep to check.")
    stripped, bodies = strip_heredocs(cmd)
    try:
        segs = split_segments(lex(stripped))
    except ValueError:
        if re.search(r"\binputs\b", cmd):
            raise Block("could not parse this command and it mentions inputs/. Simplify it (one command per call).")
        return
    for words, redirs in segs:
        for op, target in redirs:
            if target and ctx.inside(target):
                raise Block("redirect into inputs/. inputs/ is read-only evidence.")
        if words:
            check_segment(words, ctx, bodies, depth)


def evaluate(cmd, cwd=None, project=None):
    """Return None if the command may run, else the reason it is blocked."""
    cwd = cwd or os.getcwd()
    try:
        check_secrets(cmd)
        check_inputs(cmd, Ctx(cwd, project or find_project(cwd)))
    except Block as b:
        return str(b)
    return None


def main():
    try:
        data = json.load(sys.stdin)
        cmd = (data.get("tool_input") or {}).get("command", "")
        if not isinstance(cmd, str):
            return 0
        reason = evaluate(cmd, data.get("cwd"))
        if reason:
            print(f"BLOCKED by guard_bash: {reason}", file=sys.stderr)
            return 2
    except Exception as exc:  # fail closed
        print(f"BLOCKED by guard_bash: guard hit an internal error ({exc}); command not run.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
