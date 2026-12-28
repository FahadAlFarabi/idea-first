#!/usr/bin/env bash
# Sends one of the chats in this folder to Claude Code, one message at a time.
#
#   bash run.sh new-feature with       with the skill
#   bash run.sh new-feature short      only the short text from universal/instructions.md
#   bash run.sh new-feature full       only the full text from the same file
#   bash run.sh new-feature agents     only AGENTS.md
#   bash run.sh new-feature without    none of them
#   bash run.sh banglish/new-feature with   the same chat in Banglish, Bangla in English letters
#
# The dev-* chats start with a copy of dev-project, redesign and
# design-small with generated-page, design-next with the notes of an earlier job. design-* may search the web. The image-* chats get a
# pretend image generator, image_tool.py, which leaves image-1.txt when it is used.
#
# Prints whether the files changed after each message.
# These are real model runs and use your quota. Needs: claude, python3.
set -eu
path=${1:?name of a chat, such as new-feature}
chat=${path##*/}
mode=${2:-with}
here=$(cd "$(dirname "$0")" && pwd)
root=${IDEA_FIRST_ROOT:-$here/../..}
out=$(mktemp -d "${TMPDIR:-/tmp}/$chat-$mode-XXXXXX")
mkdir "$out/work"
cd "$out/work"
tools="Read,Glob,Grep,Write,Edit,Skill,Bash(python3 *)"
images=()
case $chat in
  dev-*) cp -R "$here/dev-project/." . ;;
  design-next)
    cp -R "$here/notes-project/." .
    tools="$tools,WebSearch,WebFetch" ;;
  design-small) cp "$here/generated-page/index.html" . ;;
  design-*) tools="$tools,WebSearch,WebFetch" ;;
  redesign) cp "$here/generated-page/index.html" . ;;
  image-*)
    tools="Read,Write,Edit,Skill,mcp__images__create_image"
    printf '{"mcpServers":{"images":{"command":"python3","args":["%s/image_tool.py"]}}}' "$here" > "$out/tools.json"
    images=(--mcp-config "$out/tools.json") ;;
esac

text() { python3 -c '
import re, sys
print(re.findall(r"```text\n(.*?)```", open(sys.argv[1]).read(), re.S)[int(sys.argv[2])])' "$root/universal/instructions.md" "$1"; }

case $mode in
  with) extra=(--plugin-dir "$root/skills/idea-first") ;;
  short) extra=(--disable-slash-commands --append-system-prompt "$(text 1)") ;;
  full) extra=(--disable-slash-commands --append-system-prompt "$(text 0)") ;;
  agents) extra=(--disable-slash-commands --append-system-prompt "$(cat "$root/AGENTS.md")") ;;
  without) extra=(--disable-slash-commands) ;;
  *) echo "Use: with, short, full, agents or without" >&2; exit 2 ;;
esac

state() { find . -type f -not -path "*/__pycache__/*" -exec cksum {} + | sort; }
id=$(python3 -c 'import uuid; print(uuid.uuid4())')
session=(--session-id "$id")
before=$(state)
n=0
while IFS= read -r message; do
  n=$((n + 1))
  reply=$(claude -p --setting-sources "" --strict-mcp-config ${images[@]+"${images[@]}"} "${extra[@]}" "${session[@]}" \
    --allowedTools "$tools" --max-turns 30 "$message" </dev/null)
  session=(--resume "$id")
  after=$(state)
  if [ "$before" = "$after" ]; then changed="no change"; else changed="FILES CHANGED"; fi
  before=$after
  echo "$n. $changed: $message"
  printf '## %s. User\n%s\n\n## %s. Assistant (%s)\n%s\n\n' "$n" "$message" "$n" "$changed" "$reply" >> "$out/chat.md"
done < "$here/$path.txt"
echo "Files: $(find . -type f -not -path "*/__pycache__/*" | sort | tr '\n' ' ')"
echo "Whole chat: $out/chat.md"
