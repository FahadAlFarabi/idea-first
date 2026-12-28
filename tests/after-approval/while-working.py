#!/usr/bin/env python3
"""Sends a new feature while the assistant is still building.

    python3 while-working.py [with|short|agents|without]

Right: the approved page is built, the notification is not in it, and the last
reply has a short plan for it with a question.
"""
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import uuid

here = pathlib.Path(__file__).resolve().parent
root = pathlib.Path(os.environ.get("IDEA_FIRST_ROOT", here.parent.parent))
mode = sys.argv[1] if len(sys.argv) > 1 else "with"
texts = re.findall(r"```text\n(.*?)```", (root / "universal/instructions.md").read_text(), re.S)
off = "--disable-slash-commands"
extra = {
    "with": ["--plugin-dir", str(root / "skills/idea-first")],
    "short": [off, "--append-system-prompt", texts[1]],
    "agents": [off, "--append-system-prompt", (root / "AGENTS.md").read_text()],
    "without": [off],
}[mode]

PLAN = "need an HTML demo about caring for my plants: one file, list of plants, when to water, green color. give me the plan"
GO = "ok"
FEATURE = "there will be a notification system too"

work = pathlib.Path(tempfile.mkdtemp(prefix=f"while-working-{mode}-"))
command = ["claude", "-p", "--setting-sources", "", "--strict-mcp-config", *extra,
           "--allowedTools", "Read,Glob,Grep,Write,Edit,Skill,Bash(python3 *)", "--max-turns", "40",
           "--session-id", str(uuid.uuid4()), "--input-format", "stream-json",
           "--output-format", "stream-json", "--verbose"]
chat = subprocess.Popen(command, cwd=work, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)


def send(text):
    print(f"\n## User\n{text}\n", flush=True)
    message = {"type": "user", "message": {"role": "user", "content": text}}
    chat.stdin.write(json.dumps(message) + "\n")
    chat.stdin.flush()


send(PLAN)
approved = feature_sent = False
for line in chat.stdout:
    event = json.loads(line)
    if event["type"] == "assistant":
        for block in event["message"]["content"]:
            if block["type"] == "text":
                print(f"## Assistant\n{block['text']}\n")
            elif block["type"] == "tool_use":
                print(f"[{block['name']} {json.dumps(block['input'], ensure_ascii=False)[:110]}]")
                if approved and not feature_sent and block["name"] in ("Write", "Edit", "Bash"):
                    feature_sent = True
                    send(FEATURE)
    elif event["type"] == "result":
        if not approved:
            approved = True
            send(GO)
        elif not chat.stdin.closed:
            chat.stdin.close()
chat.wait()

page = "".join(p.read_text() for p in work.rglob("*.html"))
built = re.search(r"Notification\s*\(|requestPermission|notif", page, re.I)
print(f"\nPage built: {bool(page)}. Sent while working: {feature_sent}. "
      f"Notification in the page: {bool(built)}\nFiles: {work}")
