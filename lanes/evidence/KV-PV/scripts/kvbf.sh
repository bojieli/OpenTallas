#!/bin/bash
# kvbf.sh TYPE HOSTALIAS : stage-1 record as soon as 6_final.odb exists (beside the abstract step); ends when the chain unit ends without one
t=$1; K=/srv/opentallas-scratch2/claude/KV-PV/s14c/$t/$t
while :; do f=$(ls $K/run/results/asap7/*/base/6_final.odb 2>/dev/null | head -1); [ -n "$f" ] && break; systemctl --user is-active -q pvc-$t || exit 1; sleep 60; done
sleep 90
rt=$(readlink -f /srv/opentallas-scratch2/claude/rt/current)
loc=; [ $2 = epyc14 ] && loc=--local
OT_LANE=KV-PV python3 -I $rt/tools/autopilot/stage1_backfill.py run $(dirname $f) $loc --mem 64 > $K/stage1_bf.log 2>&1
