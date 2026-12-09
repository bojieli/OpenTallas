#!/bin/bash
# stage-1 record for the ex13 example as soon as 6_final.odb exists
K=/srv/opentallas-scratch2/claude/KV-PV/ex13b/kv3_pv_v12e
while :; do f=$(ls $K/run/results/asap7/*/base/6_final.odb 2>/dev/null | head -1); [ -n "$f" ] && break; systemctl --user is-active -q kvpv-ex13i || exit 1; sleep 60; done
sleep 90; rt=$(readlink -f /srv/opentallas-scratch2/claude/rt/current)
OT_LANE=KV-PV python3 -I $rt/tools/autopilot/stage1_backfill.py run $(dirname $f) --local --mem 64 > $K/stage1_bf.log 2>&1
