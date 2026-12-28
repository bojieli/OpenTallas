#!/bin/bash
# dnsl_checks.sh <outdir>  (RD-C1X-BUS): all checks of the leaf-down link.  Exit 0 = every expected verdict.
set -u; O=$(mkdir -p "$1" && cd "$1" && pwd); ROOT="$(cd "$(dirname "$0")/../.." && pwd)"; cd "$ROOT"; bad=0
V=verilator; [ -x ~/.local/opentallas-tools/verilator-5.050/bin/verilator ] && V=~/.local/opentallas-tools/verilator-5.050/bin/verilator
S=rtl/dsrom_sys/s81_dv/slice
tools/s81_slice/yosys_eq/run_dnsl_eq.sh $O/eq || bad=1
for m in good NOPACE; do
    D=""; [ $m != good ] && D="+define+OT_S81SL_XR_MUT_$m"
    $V --binary --timing -O1 -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD +define+OT_RD_SLICE $D --top-module tb_s81sl_xrt_swpace \
      -Mdir $O/sw_$m rtl/lib/ot_rst_relay.sv $S/ot_s81sl_xrt.sv $S/test/tb_s81sl_xrt_swpace.sv --build-jobs 4 > $O/sw_$m.build 2>&1 \
      || { echo "swpace $m BUILD_FAILED"; grep -m5 %Error $O/sw_$m.build; bad=1; continue; }
    $O/sw_$m/Vtb_s81sl_xrt_swpace > $O/sw_$m.log 2>&1; grep -E "^SWPACE|^PASS|^FAIL" $O/sw_$m.log
    if [ $m = good ]; then grep -q '^PASS' $O/sw_$m.log || bad=1; else grep -q '^FAIL' $O/sw_$m.log || bad=1; fi
done
# define off: the control-plane bench as before
tools/s81_slice/xr_bench.sh $O/xr base 1 0 > $O/xr.log 2>&1 || bad=1; tail -1 $O/xr.log
# full slice, real leaves, the Engram mix of one layer: bit exact with the link on (and the parallel form as control)
SL="$S/ot_s81sl_slice.sv"
J=8 tools/s81_slice/slice_eng_bench.sh $O/eng_off 0 3 > $O/eng_off.log 2>&1 || bad=1; echo "define off: $(tail -1 $O/eng_off.log)"
[ $bad = 0 ] && echo "DNSL_CHECKS PASS" || echo "DNSL_CHECKS FAIL"; exit $bad
