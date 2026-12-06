#!/usr/bin/env sh
# Link skills/korean-blog-voice into local agent skill folders (symlinks).
# Usage: sh scripts/install.sh [--force]
set -e
SRC="$(cd "$(dirname "$0")/../skills/korean-blog-voice" && pwd)"
for ROOT in "$HOME/.claude/skills" "$HOME/.codex/skills" "$HOME/.agents/skills"; do
  [ -d "$ROOT" ] || continue
  DST="$ROOT/korean-blog-voice"
  if [ -e "$DST" ] || [ -L "$DST" ]; then
    if [ "$(readlink "$DST" 2>/dev/null)" = "$SRC" ]; then echo "already linked: $DST"; continue; fi
    if [ "$1" != "--force" ]; then echo "skip (exists, use --force to replace): $DST"; continue; fi
    rm -rf "$DST"
  fi
  ln -s "$SRC" "$DST"
  echo "linked: $DST -> $SRC"
done
