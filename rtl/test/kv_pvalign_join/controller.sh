#!/bin/bash
# PV pair control tile: the column check slot (31 + TRUNK_D + FLAG_D) must fit the JOIN counter.
#   controller.sh OUT [BIND]   OUT = scratch folder; BIND = bind record whose rtl/bind_cells.sv replaces the local ot_dp_dly
# Runs the production FSM of ot_qwen_tp8_pv_wide_ctl_tbf and _tbfw through a whole reduction with real lane depths.
# Controls: MUT 5 (the old 8-bit counter) must fail as soon as the slot passes 255; oversized parameters must stop elaboration.
set -eu
out=$(realpath -m "$1"); tb=$(cd "$(dirname "$0")" && pwd); r=$(cd "$tb/../../.." && pwd); n=$r/rtl/hdc/nearhbm
cells=$tb/dp_dly.sv; [ $# -lt 2 ] || cells=$(realpath "$2")/rtl/bind_cells.sv
mkdir -p "$out"; cd "$out"; bad=0
one() { # want(pass|fail|stop) tile TRUNK_D FLAG_D MUT [first input age bound [JOIN_GO]]
    local w=$1 m=$2 log=$2.$3.$4.$5.${6:-255}.${7:-2}.log fia=${6:-255} jg=${7:-2} got rc=0
    sed "s/ot_qwen_tp8_pv_wide_ctl_tbf #(/$m #(/" "$tb/tb_controller.sv" > "tb_$m.sv"
    iverilog -g2012 -s tb_controller -Ptb_controller.D="$3" -Ptb_controller.F="$4" -Ptb_controller.MUT="$5" -Ptb_controller.FIA="$fia" -Ptb_controller.JG="$jg" -o sim "tb_$m.sv" \
        "$n/$m.sv" "$n/ot_qwen_tp8_pv_wide_pair.sv" "$r"/rtl/lib/ot_rst_relay_bounded32.sv "$r"/rtl/hdc/ot_hdc_{fp32_add_lat,prefix,fastfp}.sv "$cells" > "$log" 2>&1 || { echo "BUILD FAIL $log"; bad=1; return; }
    vvp sim >> "$log" 2>&1 || rc=$?
    if [ $rc = 0 ] && grep -q '^PASS' "$log"; then got=pass
    elif grep -qE 'check slot|FIRST_INPUT_AGE bound' "$log"; then got=stop
    elif grep -qE 'premature completion|fault at' "$log"; then got=fail; else got=unknown; fi
    [ $got = "$w" ] || bad=1
    echo "$([ $got = "$w" ] && echo ok || echo WRONG) want=$w got=$got $m TRUNK_D=$3 FLAG_D=$4 JOIN_GO=$jg slot=$((29+jg+$3+$4)) MUT=$5 FIA=$fia | $(grep -hE 'PASS|FATAL|fault at|premature' "$log" | head -1)"
}
for m in ot_qwen_tp8_pv_wide_ctl_tbf ot_qwen_tp8_pv_wide_ctl_tbfw; do
    one pass $m 54 58 0; one pass $m 54 58 5                     # slot 143: both widths work
    one pass $m 111 113 0; one pass $m 111 113 5                 # slot 255: the last one 8 bits can hold
    one pass $m 111 114 0; one fail $m 111 114 5                 # slot 256
    one pass $m 111 116 0; one fail $m 111 116 5                 # slot 258: lanes of the counted kv3_hub_C
    one pass $m 111 160 0; one pass $m 215 87 0; one pass $m 221 87 0; one fail $m 215 87 5
    one pass $m 111 116 0 255 3; one pass $m 111 123 0 255 3; one pass $m 113 180 0 255 3; one fail $m 111 116 5 255 3   # join one edge later
    one stop $m 54 58 0 255 1
    one stop $m 900 93 0                                         # slot 1024
done
one stop ot_qwen_tp8_pv_wide_ctl_tbf 54 58 0 256; one stop ot_qwen_tp8_pv_wide_ctl_tbfw 54 58 0 512; one pass ot_qwen_tp8_pv_wide_ctl_tbfw 54 58 0 511
[ $bad = 0 ] && echo CONTROLLER PASS || { echo CONTROLLER FAIL; exit 1; }
