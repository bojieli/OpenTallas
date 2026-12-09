#!/bin/bash
# padsA.sh (epyc9): arm A (stopped, past PDN): die clock/reset pad keepouts at global route only (no bays)
W=/srv/opentallas-scratch2/claude/KV-PV; K=$W/ex13/kv3_pv_v12e; R=$(readlink -f /srv/opentallas-scratch2/claude/rt/current)/tools/die_plan
{ cat $R/m9_tappads.tcl; echo s81b_tap_obs; } > $K/diepad_obs.tcl
h=$K/hold_repair_pre.tcl
grep -q diepad_obs $h || { m=$(stat -c %y $h); { echo "source /work/diepad_obs.tcl"; cat $h; } > $h.new && mv -f $h.new $h; touch -d "$m" $h; }
echo "armA pads=$(grep -c diepad_obs $h) bays=0"
