#!/usr/bin/env bash
# run_pl_land_rvld_bench.sh OUTDIR: lockstep of the landing reader with and without OT_S81_LPL_RVLD (tb_s81_pl_land_rvld).
# PASS iff the lockstep passes and the mutant LPLC_MUT_RVLD fails.  Verilator; run on the fleet, never on localhost.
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
case "$m" in *"RVLD FAIL"*) echo "PL_LAND_RVLD PASS";; *) echo "PL_LAND_RVLD FAIL (mutant passed)"; exit 1;; esac
