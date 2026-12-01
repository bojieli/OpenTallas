#!/bin/bash
# C-HC-XL-CORE-PATH OT_QC_HC_RDBANK column lockstep (real xhead3 + 2 x 8 real leaves).  Run from the repo root.
#   bash rtl/test/qwen_dv/hc_rdbank/run.sh OUT pass      8 runs (4 cid x 2 seeds, trail 0) via the define path, all PASS
# CONTRACT (measured by sweep): equal only when no x data word of an epoch follows that epoch's go (trail 0).  The die
# fill taps are the fixed STATIC_SCHEDULE builds (no attention queue; qfd_dv_s6_tap and its bounded netlist).  With a
# trailing word (trail >= 1) the flat leaf sees it in rows read early and the banked leaf does not: sweep trail >= 1 and
# +noise=1 are expected to FAIL.
#   bash rtl/test/qwen_dv/hc_rdbank/run.sh OUT sweep     trail 0..8 margin sweep with the parameter path (report only)
#   bash rtl/test/qwen_dv/hc_rdbank/run.sh OUT mut       +1 edge control, must FAIL (script exits 0 when it fails)
#   bash rtl/test/qwen_dv/hc_rdbank/run.sh OUT late      injected late x write (trail 1): the x-after-go assertion must
#                                                        fire and the run must FAIL (script exits 0 when it does)
# The programme-level order check is tools/qwen_layerbench/check_x_after_go.py (the real schedule does write x after go
# on some slices: see its header).
set -uo pipefail
O=$1; MODE=${2:-pass}; CYC=${CYC:-60000}; mkdir -p "$O"
V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
"$V" --version > "$O/verilator.version"
SRC=(rtl/lib/ot_rst_relay.sv rtl/lib/ot_rst_pipe.sv rtl/hdc/ot_hdc_delay.sv rtl/qwen_sys/dvm_20261014/ot_qfd_xslice.sv
     rtl/qwen_dv/s5/qfd_dv_s5_xhead3.sv rtl/test/qwen_dv/hc_rdbank/tb_hc_rdbank.sv)
D=()
case "$MODE" in
  pass) D=(-DOT_HC_TB_BY_DEFINE -DOT_QC_HC_RDBANK) ;;
  sweep) ;;
  late) D=(-DOT_HC_TB_BY_DEFINE -DOT_QC_HC_RDBANK) ;;
  mut) D=(-DOT_HC_TB_MUT_LAT) ;;
  *) echo "unknown mode $MODE"; exit 2 ;;
esac
"$V" --binary -O2 -j 16 --x-assign 0 --x-initial 0 -Wno-fatal -Wno-lint -Wno-style -Wno-MULTIDRIVEN "${D[@]}" \
  --top-module tb_hc_rdbank "${SRC[@]}" -Mdir "$O/obj_$MODE" > "$O/build_$MODE.log" 2>&1 || { tail -40 "$O/build_$MODE.log"; exit 3; }
B="$O/obj_$MODE/Vtb_hc_rdbank"
rc=0
case "$MODE" in
  pass)
    for cid in 0 5 22 63; do for seed in 1 2; do
      "$B" +seed=$seed +cid=$cid +trail=0 +cycles=$CYC > "$O/run_${cid}_s$seed.log" 2>&1 &
    done; done
    wait
    for f in "$O"/run_*_s*.log; do grep -E 'HC_RDBANK_(COVER|EQ|ASSERT)' "$f"; grep -q 'HC_RDBANK_EQ PASS' "$f" || rc=1; grep -q 'HC_RDBANK_ASSERT x_after_go 0$' "$f" || rc=1; done ;;
  sweep)
    for trail in 0 1 2 3 4 5 6 8; do "$B" +seed=11 +cid=22 +trail=$trail +cycles=$CYC > "$O/sweep_t$trail.log" 2>&1 & done
    "$B" +seed=11 +cid=22 +noise=1 +cycles=$CYC > "$O/sweep_noise.log" 2>&1 &
    wait
    for f in "$O"/sweep_*.log; do grep -E 'HC_RDBANK_(COVER|EQ)' "$f"; done ;;
  late)
    "$B" +seed=11 +cid=22 +trail=1 +cycles=$CYC > "$O/late.log" 2>&1; r=$?; grep -E 'ASSERT|MISMATCH|HC_RDBANK' "$O/late.log" | head -8
    if [ $r -ne 0 ] && grep -qE 'HC_RDBANK_ASSERT x_after_go [1-9]' "$O/late.log" && grep -q 'HC_RDBANK_EQ FAIL' "$O/late.log"; then echo "LATE WRITE CAUGHT AS REQUIRED"; else echo "LATE WRITE NOT CAUGHT"; rc=1; fi ;;
  mut)
    "$B" +seed=7 +cid=22 +cycles=$CYC > "$O/mut.log" 2>&1; r=$?; grep -E 'MISMATCH|HC_RDBANK' "$O/mut.log" | head -6
    if [ $r -ne 0 ] && grep -q 'HC_RDBANK_EQ FAIL' "$O/mut.log"; then echo "MUTANT FAILED AS REQUIRED"; else echo "MUTANT NOT DETECTED"; rc=1; fi ;;
esac
[ $rc -eq 0 ] && echo "HC_RDBANK $MODE OK" || echo "HC_RDBANK $MODE NOT OK"
exit $rc
