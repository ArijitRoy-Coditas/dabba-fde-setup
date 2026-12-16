---
name: export-conversation
description: Export the full current conversation (user, assistant, tool calls) to a text file in the project's conversation/ folder, named conversation1.txt, conversation2.txt, etc. Use when the user says "export conversation", "save this chat", or invokes /export-conversation.
---

# Export conversation

Run the bundled script from the project root. Do not use sub agents.

```bash
python3 .claude/skills/export-conversation/export.py
```

The script finds the most recently modified session transcript (`~/.claude/projects/<project-slug>/*.jsonl`) for the current directory, converts it to readable text, and writes it to `conversation/conversationN.txt`, where N is the next unused number (never overwrites).

After it runs, tell the user the saved file path. The export reflects the transcript up to the moment of the call, so it will not include this final reply.
