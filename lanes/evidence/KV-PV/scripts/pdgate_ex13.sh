#!/bin/bash
# PD-LINT gap check on the ex13 floorplan, once
W=/srv/opentallas-scratch2/claude/KV-PV; K=$W/ex13/kv3_pv_v12e
until ls $K/run/results/asap7/*/base/2_floorplan.odb >/dev/null 2>&1; do systemctl --user is-active -q kvpv-ex13 || exit 1; sleep 60; done
sleep 30; bash $W/pdgate/pd_gate.sh $K > $W/ex13/pdgate.log 2>&1; echo "PD-GATE rc=$?" >> $W/ex13/STATE
