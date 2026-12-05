#!/bin/bash
# usage: milestone.sh LANE "problem | MEASURED result vs milestone | host:path"     (TABLE-HYGIENE 12-05, FABLE-REVIEW P23)
# Appends one line to lanes/posts/MILESTONES.md stamped with the hub clock (PST/PDT), never the caller's host clock (epyc hosts are UTC), and commits it.
set -e
C=${COORD_DIR:-/home/ubuntu/coord}
lane="$1"; text="$2"
[[ "$lane" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]] && [ -n "$text" ] || { echo 'usage: milestone.sh LANE "problem | result | where"' >&2; exit 2; }
printf '%s' "$text" | python3 -I "$C/bin/utf8_guard.py" --text || { echo "milestone.sh: refused, invalid UTF-8" >&2; exit 1; }
printf '%s | %s | %s\n' "$(TZ=America/Los_Angeles date '+%Y-%m-%d %H:%M %Z')" "$lane" "$(printf '%s' "$text" | tr '\n' ' ')" >> "$C/lanes/posts/MILESTONES.md"
exec /bin/bash "$C/bin/coord-commit.sh" "$lane: MILESTONE" lanes/posts/MILESTONES.md
