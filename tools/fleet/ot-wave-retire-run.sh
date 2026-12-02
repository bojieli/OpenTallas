#!/bin/bash
# ot-wave-retire-run (DISK-R2, OWNER 12-01 standing rule: aggressive cleanup automatic on every build host): hourly, runs ON the host.
# Retires finished kit-wave item / private-kit dirs through ot_wave_retire.py -> ot-delete (guard).  Inputs from the hub, fail closed:
#   refs  = item paths named in lane files / private_specs touched in the last 24 h (hub-coord)
#   index = AGIdock INDEX record column (read through the hub, which holds the AGIdock key; never on build hosts); stale cache <= 6 h is reused
# Log: ~/.local/state/ot-wave-retire/log.jsonl.  Dry run unless the first argument is "apply".
set -u
C=/srv/opentallas-scratch2/claude
T=$C/rt/current/tools/fleet
D=$HOME/.local/state/ot-wave-retire; mkdir -p "$D"
exec 8>"$D/lock"; flock -n 8 || { echo "another wave-retire pass is running: skipped"; exit 0; }
[ -f "$T/ot_wave_retire.py" ] && [ -f "$T/ot-delete" ] || { echo "ot_wave_retire.py / ot-delete missing in rt/current: nothing done" >&2; exit 3; }
SSH="ssh -o BatchMode=yes -o ConnectTimeout=20 -o ControlPath=none"; HUB=ubuntu@185.8.106.226; HC=$C/hub-coord
fresh() { [ -s "$1" ] && [ $(( $(date +%s) - $(stat -c %Y "$1") )) -lt "$2" ]; }
if ! fresh "$D/refs.txt" 3000; then
  $SSH $HUB "cd $HC; { find lanes autopilot/private_specs -type f -mtime -1 2>/dev/null | head -5000 | xargs grep -ohE 'kw[0-9]+-wave-[0-9a-z]+/runs/[A-Za-z0-9_./-]+' 2>/dev/null; } | sed -E 's#^(.*/items/[^/]+).*#\\1#; s#^(.*/private/[^/]+/[^/]+).*#\\1#' | sort -u" > "$D/refs.new" 2>/dev/null && [ -s "$D/refs.new" ] && mv -f "$D/refs.new" "$D/refs.txt"
fi
if ! fresh "$D/index.txt" 21600; then
  $SSH $HUB "ssh -i ~/.ssh/agidock_ot -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20 ubuntu@155.103.253.53 'cut -f4 /archive/opentallas-signed-*/INDEX.tsv | sort -u'" > "$D/index.new" 2>/dev/null && [ -s "$D/index.new" ] && mv -f "$D/index.new" "$D/index.txt"
fi
[ -s "$D/refs.txt" ] || { echo "no hub refs list: nothing done" >&2; exit 3; }
[ -s "$D/index.txt" ] || : > "$D/index.txt"      # no INDEX: signed items are all kept, unsigned ones still go
ROOTS=$(ls -d /srv/opentallas-scratch*/claude/kw[0-9]*-wave-*/runs 2>/dev/null | paste -sd,)
[ -n "$ROOTS" ] || { echo "no wave roots"; exit 0; }
A=; [ "${1:-}" = apply ] && A=--apply
exec nice -n 19 ionice -c3 python3 -I "$T/ot_wave_retire.py" --roots "$ROOTS" --index "$D/index.txt" --refs "$D/refs.txt" --ot-delete "$T/ot-delete" --log "$D/log.jsonl" --max-seconds 3000 $A
