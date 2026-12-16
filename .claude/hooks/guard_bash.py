#!/usr/bin/env python3
"""PreToolUse hook on Bash: stop accidents on inputs/ and secret files.

- Blocks any command that mentions .env / .env.* / *.pem / *.key / credentials* / secrets/
- Blocks writing to inputs/ (anything but a known read-only command, or a redirect into it)
- Reading inputs/ with cat, grep, ls etc. is allowed

This is a guard against accidents, not against someone trying to get around it.
Exit 2 blocks the command and shows stderr to Claude.
"""
import json
import re
import shlex
import sys

SECRET_PATTERNS = [
    r"(?<![\w.])\.env(?:\.[\w.-]*)?(?!\w)",          # .env, .env.local
    r"\.(?:pem|key)(?!\w)",                            # x.pem, x.key
    r"(?:^|[\s/\"'=])credentials",                     # credentials*, path/credentials*
    r"(?:^|[\s/\"'=])secrets/",                        # secrets/ directory
]
READ_ONLY = {
    "cat", "grep", "egrep", "fgrep", "rg", "head", "tail", "ls", "wc", "file",
    "stat", "diff", "sort", "less", "more", "cut", "uniq", "tr", "nl", "strings",
    "du", "tree", "echo", "awk", "sed", "find", "cd", "pushd", "pwd", "cp", "git",
}
READ_ONLY_GIT = {"status", "log", "diff", "show", "add", "ls-files", "blame"}
FIND_WRITE_FLAGS = {"-delete", "-exec", "-execdir", "-ok", "-fprint", "-fprintf"}


def block(msg):
    print(f"BLOCKED by guard_bash: {msg}", file=sys.stderr)
    sys.exit(2)


def touches_inputs(token):
    # whole word "inputs" as a path part; also matches inside quoted strings like bash -c '...'
    return bool(re.search(r"(?:^|[/=\s\"'])inputs(?:$|[/\s\"'])", token))


def check_secrets(cmd):
    for pat in SECRET_PATTERNS:
        if re.search(pat, cmd):
            block(
                "command mentions a secret/credential file (.env, *.pem, *.key, "
                "credentials*, secrets/). Secrets are off limits. If this is a false "
                "match (e.g. the word 'credentials' in a search), rephrase the command."
            )


def check_inputs(cmd):
    # Redirect into inputs/ from anything: echo x > inputs/a, cat y >> ./inputs/b
    if re.search(r">>?\s*[\"']?[^\s;|&]*\binputs\b", cmd):
        block("redirect into inputs/. inputs/ is read-only evidence.")

    in_inputs = False  # set by `cd inputs` so later relative paths count as inputs/
    for seg in re.split(r"[;|\n]+|(?<!>)&(?!>)", cmd):  # keep 2>&1 and &> intact
        try:
            tokens = shlex.split(seg)
        except ValueError:
            tokens = seg.split()
        while tokens and re.fullmatch(r"\w+=\S*", tokens[0]):
            tokens.pop(0)  # leading VAR=value
        if not tokens:
            continue
        name, args = tokens[0].split("/")[-1], tokens[1:]

        if name in ("cd", "pushd"):
            in_inputs = bool(args) and touches_inputs(args[-1])
            continue
        if not (in_inputs or any(touches_inputs(t) for t in tokens)):
            continue

        # After `cd inputs`, a redirect to a relative file lands in inputs/
        if in_inputs:
            for target in re.findall(r">>?\s*([^\s;|&<>]+)", seg):
                if not target.startswith(("/", "..")) or touches_inputs(target):
                    block("redirect after `cd inputs`. inputs/ is read-only evidence.")

        why = f"'{name}' on inputs/. inputs/ is read-only evidence (cat, grep, ls are fine)."
        if name not in READ_ONLY:
            block(why)
        if name == "sed" and any(a == "-i" or a.startswith("-i") or a == "--in-place" for a in args):
            block(why)
        if name == "find" and FIND_WRITE_FLAGS & set(args):
            block(why)
        if name == "cp" and (in_inputs or touches_inputs(args[-1] if args else "")):
            block("copy into inputs/. Copying out of inputs/ is fine.")
        if name == "git" and (not args or args[0] not in READ_ONLY_GIT):
            block(why)


def main():
    try:
        data = json.load(sys.stdin)
        cmd = (data.get("tool_input") or {}).get("command", "")
        if not isinstance(cmd, str):
            return 0
        check_secrets(cmd)
        check_inputs(cmd)
    except SystemExit:
        raise
    except Exception as exc:  # fail closed
        block(f"guard hit an internal error ({exc}); command not run.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
