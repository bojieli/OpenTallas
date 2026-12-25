#!/bin/bash
# ot-wave-retire-run (DISK-R2, OWNER 12-01 standing rule: aggressive cleanup automatic on every build host): hourly, runs ON the host.
# Retires finished kit-wave item / private-kit dirs through ot_wave_retire.py -> ot-delete (guard).  Inputs from the hub, fail closed:
#   refs  = item paths named EXACTLY in lane posts / handoff / private_specs of the last 24 h (hub-coord; census tables and >200-path files never count)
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
: > "$D/refs.txt"; : > "$D/index.txt"      # OWNER 12-06: no hub refs, no archive index: only a running process / container protects a path
[ -e "$D/archive-shas.txt" ] || : > "$D/archive-shas.txt"   # TOOLFIX 12-23: a COUNTED unit goes only when every odb sha256 is listed here; empty = counted units are kept
ROOTS=$(ls -d /srv/opentallas-scratch*/claude/kw[0-9]*-wave-*/runs 2>/dev/null | paste -sd,)
[ -n "$ROOTS" ] || { echo "no wave roots"; exit 0; }
A=; [ "${1:-}" = apply ] && A=--apply
exec nice -n 19 ionice -c3 python3 -I "$T/ot_wave_retire.py" --roots "$ROOTS" --index "$D/index.txt" --refs "$D/refs.txt" --ot-delete "$T/ot-delete" --log "$D/log.jsonl" --manifest "$D/manifest.jsonl" --archive-shas "$D/archive-shas.txt" --max-seconds 3000 $A
