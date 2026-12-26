#!/usr/bin/env bash
# run_fault_stop.sh OUT on|off [DEFINE ..] : what a late memory word of the index scan does behind the selector, on dsdv_bk_sel_vmtx as bound
# (portfix178 dsdv_idx_l20s.sv) in a tree of 3 dies.  on = with OT_BKSEL_FLTSTOP: no position leaves, the fault pin rises, the parent stops
# too.  off = as built: the test expects the fault to pass unseen (that is its negative control).  About 3 GB and 4 minutes.
set -euo pipefail
OUT=$1; SW=$2; shift 2; D=""; for x in "$@"; do D="$D -D$x"; done; [ "$SW" = on ] && D="$D -DOT_BKSEL_FLTSTOP"
H=tools/s81_dv/layer_prog/bk; P=physical/die_plan/s81/bind/source_modules/portfix178; VL=${VL:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
[ -f $H/run_idx_tree.sh ] || { echo "run from the source root"; exit 2; }
mkdir -p "$OUT"; python3 $H/fault_stop_bench.py gen "$OUT"
SRC=$(sed -n '/^SRC="/,/"$/p' $H/run_idx_tree.sh | sed 's/^SRC="//; s/"$//' | grep -v tb_idx_tree.sv)
SRC=$(for f in $SRC; do g=$P/$(basename $f); [ -f $g ] && echo $g || echo $f; done)
$VL --binary --timing -j "${J:-8}" -fno-inline --unroll-count 16 --output-split 20000 -MAKEFLAGS "OPT_SLOW=-O0 OPT_FAST=-O1" -Wno-fatal -Wno-lint -Wno-style \
  -Wno-WIDTH -Wno-MULTIDRIVEN -Wno-UNOPTFLAT -Wno-PINMISSING -Wno-IMPLICIT -Wno-SELRANGE -DTREE_DIEM -DTX_MUT=0 -DTX_SRAM=1 $D --top-module tb_idx_tree $SRC \
  "$OUT/tb.sv" -Mdir "$OUT/obj" > "$OUT/build.log" 2>&1 || { tail -5 "$OUT/build.log"; echo "FAULT_STOP BUILD FAIL"; exit 2; }
for c in c0 c_root c_leaf; do "$OUT/obj/Vtb_idx_tree" +STIM="$OUT/$c/stim.txt" $(cat "$OUT/$c/args.txt") > "$OUT/run_$c.log" 2>&1; done
python3 $H/fault_stop_bench.py check "$OUT" "$SW"
