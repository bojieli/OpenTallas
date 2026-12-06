#!/bin/bash
# ot-sweep-run (RETIRE-FIX, OWNER 12-06): hourly, ON the host.  Deletes every job folder no running process / container uses (ot_sweep.py).  Log: ~/.local/state/ot-sweep/log.jsonl
set -u
D=$HOME/.local/state/ot-sweep; mkdir -p "$D"
exec 8>"$D/lock"; flock -n 8 || { echo "another sweep is running: skipped"; exit 0; }
T=/srv/opentallas-scratch2/claude/rt/current/tools/fleet
[ -f "$T/ot_sweep.py" ] || { echo "ot_sweep.py missing in rt/current" >&2; exit 3; }
exec nice -n 19 ionice -c3 python3 -I "$T/ot_sweep.py" --log "$D/log.jsonl" --max-seconds 3000 ${1:+--apply}
