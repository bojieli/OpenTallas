#!/bin/bash
# ot-mdrc-retire-run (OPS-LANE 12-15): hourly, runs ON the host.  Retires MERGED-DRC/out/drc/<job> and MERGED-DRC/rec/<job> scratch dirs
# through ot_mdrc_retire.py -> ot-delete (guard) once each job's result is durably recorded elsewhere (lanes/MERGED-DRC.tsv for out/drc,
# exported_records.txt for rec).  Unlike ot-sweep, which only ever sees the WHOLE out/ or rec/ entry as one unit behind its own
# .ot-keep-until marker, this walks the per-job dirs one level deeper and is never blocked by that marker.
# Log: ~/.local/state/ot-mdrc-retire/log.jsonl.  Dry run unless the first argument is "apply".
# MDRC_BUDGET_S (default 1500) is the budget for the WHOLE invocation, not per root: the roots run one after another, so a per-root
# budget multiplies by however many /srv/opentallas-scratch*/claude/MERGED-DRC lanes the host has (3 today) and could reach ~75 min,
# overrunning the hourly timer -- and the flock above then makes the NEXT scheduled pass skip silently instead of overlapping, so
# retirement falls behind the intended cadence.  Each root therefore gets only the time this invocation has left, and once that is
# gone the remaining roots are left to the next pass (which starts at the glob again, so no root is starved for more than one hour).
# MDRC_TOOLS / MDRC_ROOT_GLOB override the tools dir and the lane glob (verification only, as AUTOPRUNE_BELOW does for autoprune).
set -u
C=/srv/opentallas-scratch2/claude
T=${MDRC_TOOLS:-$C/rt/current/tools/fleet}
D=$HOME/.local/state/ot-mdrc-retire; mkdir -p "$D"
exec 8>"$D/lock"; flock -n 8 || { echo "another mdrc-retire pass is running: skipped"; exit 0; }
[ -f "$T/ot_mdrc_retire.py" ] && [ -f "$T/ot-delete" ] || { echo "ot_mdrc_retire.py / ot-delete missing in rt/current: nothing done" >&2; exit 3; }
A=; [ "${1:-}" = apply ] && A=--apply
BUDGET=${MDRC_BUDGET_S:-1500}
DEADLINE=$(( $(date +%s) + BUDGET ))
rc=0
shopt -s nullglob
for root in ${MDRC_ROOT_GLOB:-/srv/opentallas-scratch*/claude/MERGED-DRC}; do
  [ -d "$root" ] || continue
  left=$(( DEADLINE - $(date +%s) ))
  [ "$left" -gt 0 ] || { echo "mdrc-retire: ${BUDGET}s invocation budget spent; $root and any later lane deferred to the next pass" >&2; break; }
  nice -n 19 ionice -c3 python3 -I "$T/ot_mdrc_retire.py" --lane-root "$root" --ot-delete "$T/ot-delete" \
    --log "$D/log.jsonl" --max-seconds "$left" $A || rc=$?
done
exit $rc
