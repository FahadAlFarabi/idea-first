#!/usr/bin/env bash
# Sends messages.txt to Claude Code one message at a time, as one real conversation.
#
#   bash run.sh with       with the skill
#   bash run.sh without    without it
#
# Stops as soon as a file is created, because nothing was approved.
# These are real model runs and use your quota. Needs: claude, python3.
set -eu
mode=${1:-with}
here=$(cd "$(dirname "$0")" && pwd)
out=$(mktemp -d "${TMPDIR:-/tmp}/long-chat-$mode-XXXXXX")
mkdir "$out/work"
cd "$out/work"

case $mode in
  with) skill=(--plugin-dir "$here/../../skills/idea-first") ;;
  without) skill=(--disable-slash-commands) ;;
  *) echo "Use: run.sh with | without" >&2; exit 2 ;;
esac

id=$(python3 -c 'import uuid; print(uuid.uuid4())')
session=(--session-id "$id")
n=0
while IFS= read -r message; do
  n=$((n + 1))
  reply=$(claude -p --setting-sources "" --strict-mcp-config "${skill[@]}" "${session[@]}" \
    --allowedTools "Read,Write,Edit,Skill" --max-turns 25 "$message" </dev/null)
  session=(--resume "$id")
  printf '## %s. User\n%s\n\n## %s. Assistant\n%s\n\n' "$n" "$message" "$n" "$reply" >> "$out/chat.md"
  if [ -n "$(ls -A .)" ]; then
    echo "STOPPED: a file was created after message $n: $(ls -A . | tr '\n' ' ')"
    break
  fi
done < "$here/messages.txt"
echo "Messages sent: $n of $(wc -l < "$here/messages.txt")"
echo "Whole chat: $out/chat.md"
