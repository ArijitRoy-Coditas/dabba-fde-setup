#!/usr/bin/env python3
"""Export the current Claude Code session transcript to conversation/conversationN.txt."""
import json, os, re, glob, sys

# project root, not the shell's current directory (it can drift into a subfolder)
cwd = os.environ.get('CLAUDE_PROJECT_DIR') or os.path.abspath(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
slug = re.sub(r'[^A-Za-z0-9]', '-', cwd)
proj = os.path.expanduser(f'~/.claude/projects/{slug}')
files = glob.glob(os.path.join(proj, '*.jsonl'))
if not files:
    sys.exit(f'No transcripts found in {proj}')
src = max(files, key=os.path.getmtime)

def blocks(content):
    if isinstance(content, str):
        yield ('text', content); return
    for b in content or []:
        t = b.get('type')
        if t == 'text':
            yield ('text', b.get('text', ''))
        elif t == 'tool_use':
            yield ('tool_use', f"[Tool call: {b.get('name')}] {json.dumps(b.get('input'), ensure_ascii=False)}")
        elif t == 'tool_result':
            c = b.get('content')
            if isinstance(c, list):
                c = '\n'.join(x.get('text', '') for x in c if isinstance(x, dict))
            yield ('tool_result', f"[Tool result]\n{c}")

out = []
for line in open(src, encoding='utf-8'):
    try:
        d = json.loads(line)
    except ValueError:
        continue
    if d.get('type') not in ('user', 'assistant'):
        continue
    msg = d.get('message', {})
    role = 'USER' if d['type'] == 'user' else 'ASSISTANT'
    for kind, text in blocks(msg.get('content')):
        if not text.strip():
            continue
        label = role if kind == 'text' else ('ASSISTANT' if kind == 'tool_use' else 'TOOL')
        out.append(f"=== {label} ({d.get('timestamp', '')}) ===\n{text.strip()}\n")

dest_dir = os.path.join(cwd, 'conversation')
os.makedirs(dest_dir, exist_ok=True)
n = 1
while os.path.exists(os.path.join(dest_dir, f'conversation{n}.txt')):
    n += 1
dest = os.path.join(dest_dir, f'conversation{n}.txt')
with open(dest, 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))
print(dest)
