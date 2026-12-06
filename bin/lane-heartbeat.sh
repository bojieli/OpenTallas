#!/bin/bash
# usage: lane-heartbeat.sh LANE     (LEDGER-INTEG 12-05) a RUNNING agent calls this every <= 30 min (any loop tick); it proves the agent process is alive.
# lanes/posts mtimes, templated monitor lines and ot-run job lines do not (dead Codex lanes kept posting them).  live_lanes.py reads lanes/heartbeat/<LANE> mtime.
set -e
C=${COORD_DIR:-/home/ubuntu/coord}; lane="$1"
[[ "$lane" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]] || { echo "usage: lane-heartbeat.sh LANE" >&2; exit 2; }
mkdir -p "$C/lanes/heartbeat"
printf "%s %s ppid=%s\n" "$(TZ=America/Los_Angeles date "+%F %H:%M:%S %Z")" "$(hostname)" "$PPID" > "$C/lanes/heartbeat/$lane.tmp.$$" && mv -f "$C/lanes/heartbeat/$lane.tmp.$$" "$C/lanes/heartbeat/$lane"
