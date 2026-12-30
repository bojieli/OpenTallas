#!/usr/bin/env bash
# run_pl_land_rvld_bench.sh OUTDIR [NETLIST.v RTLIL]...: lockstep of the landing reader with and without OT_S81_LPL_RVLD (tb_s81_pl_land_rvld).
# PASS iff the lockstep passes, the mutant LPLC_MUT_RVLD fails, the reset-order checker's controls pass, and every
# NETLIST (1_2_yosys.v) / RTLIL (1_1_yosys_canonicalize.rtlil) pair given passes the reset-order check with its controls.  Verilator; run on the fleet, never on localhost.
set -u
out=${1:?outdir}; mkdir -p "$out"; R=$(cd "$(dirname "$0")/../.." && pwd)
run() { n=$1; shift
  verilator --binary --timing -j ${J:-8} -Wno-fatal -Wno-WIDTH -Wno-lint -Wno-style "$@" --top-module tb_s81_pl_land_rvld --Mdir "$out/$n" -o tb \
    "$R/rtl/common/landed_parent/ot_pl_land.sv" "$R/rtl/dsrom_sys/s81_link/tb_s81_pl_land_rvld.sv" > "$out/build_$n.log" 2>&1 || { echo "$n BUILD_FAIL"; return 2; }
  "$out/$n/tb" +verilator+seed+7 > "$out/run_$n.log" 2>&1
  grep '^TB_S81_PL_LAND_RVLD' "$out/run_$n.log" | tail -2; }
a=$(run dut); echo "$a"
m=$(run mut -DLPLC_MUT_RVLD); echo "$m"
case "$a" in *"RVLD PASS"*) ;; *) echo "PL_LAND_RVLD FAIL"; exit 1;; esac
case "$m" in *"RVLD FAIL"*) ;; *) echo "PL_LAND_RVLD FAIL (mutant passed)"; exit 1;; esac
python3 -m pytest -q -p no:cacheprovider "$R/tools/s81_link/test_check_pl_land_reset_order.py" > "$out/reset_order_test.log" 2>&1 \
  || { echo "PL_LAND_RVLD FAIL (reset-order checker controls)"; tail -5 "$out/reset_order_test.log"; exit 1; }
shift
[ $(($# % 2)) -eq 0 ] || { echo "PL_LAND_RVLD FAIL (netlist / rtlil arguments must come in pairs)"; exit 1; }
while [ $# -ge 2 ]; do
  python3 -I "$R/tools/s81_link/check_pl_land_reset_order.py" "$1" "$2" --control || { echo "PL_LAND_RVLD FAIL (reset order: $1)"; exit 1; }
  shift 2
done
echo "PL_LAND_RVLD PASS"
