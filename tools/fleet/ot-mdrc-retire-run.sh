#!/bin/bash
# ot-mdrc-retire-run (OPS-LANE 12-15): hourly, runs ON the host.  Retires MERGED-DRC/out/drc/<job> and MERGED-DRC/rec/<job> scratch dirs
# through ot_mdrc_retire.py -> ot-delete (guard) once each job's result is durably recorded elsewhere (lanes/MERGED-DRC.tsv for out/drc,
# exported_records.txt for rec).  Unlike ot-sweep, which only ever sees the WHOLE out/ or rec/ entry as one unit behind its own
# .ot-keep-until marker, this walks the per-job dirs one level deeper and is never blocked by that marker.
# Log: ~/.local/state/ot-mdrc-retire/log.jsonl.  Dry run unless the first argument is "apply".
set -u
C=/srv/opentallas-scratch2/claude
T=$C/rt/current/tools/fleet
D=$HOME/.local/state/ot-mdrc-retire; mkdir -p "$D"
exec 8>"$D/lock"; flock -n 8 || { echo "another mdrc-retire pass is running: skipped"; exit 0; }
[ -f "$T/ot_mdrc_retire.py" ] && [ -f "$T/ot-delete" ] || { echo "ot_mdrc_retire.py / ot-delete missing in rt/current: nothing done" >&2; exit 3; }
A=; [ "${1:-}" = apply ] && A=--apply
rc=0
shopt -s nullglob
for root in /srv/opentallas-scratch*/claude/MERGED-DRC; do
  [ -d "$root" ] || continue
  nice -n 19 ionice -c3 python3 -I "$T/ot_mdrc_retire.py" --lane-root "$root" --ot-delete "$T/ot-delete" \
    --log "$D/log.jsonl" --max-seconds 1500 $A || rc=$?
done
exit $rc
