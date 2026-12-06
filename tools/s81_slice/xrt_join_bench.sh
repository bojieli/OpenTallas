#!/bin/bash
# xrt_join_bench.sh <outdir> [base|dropv|group] [SEED] [N]  (cwd = repo root): LI-LEAFJOIN skew sweep of the 5-valid norm-partial
# join of ot_s81sl_xrt1 (+define+OT_S81SL_LI_NORM_JOIN).  base must PASS; dropv / group mutants must FAIL (exit 0 = expected verdict).
set -u; O=$1; M=${2:-base}; S=${3:-1}; N=${4:-8}; mkdir -p $O
V=verilator; [ -x ~/.local/opentallas-tools/verilator-5.050/bin/verilator ] && V=~/.local/opentallas-tools/verilator-5.050/bin/verilator
DEF="+define+OT_S81SL_LI_NORM_JOIN"; case $M in dropv) DEF="$DEF +define+OT_S81SL_LI_MUT_DROPV";; group) DEF="$DEF +define+OT_S81SL_LI_MUT_GROUP";; base) ;; *) echo "BAD_MODE $M"; exit 2;; esac
$V --binary --timing -O1 -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD $DEF -GSEED=$S -GN=$N --top-module tb_s81sl_xrt_join \
  -Mdir $O/obj rtl/lib/ot_rst_relay.sv rtl/dsrom_sys/s81_dv/slice/ot_s81sl_xrt.sv rtl/dsrom_sys/s81_dv/slice/test/tb_s81sl_xrt_join.sv \
  --build-jobs ${J:-4} -MAKEFLAGS "OPT_FAST=-O1 OPT_SLOW=-O0 OPT_GLOBAL=-O0" > $O/build.log 2>&1 || { echo "BUILD_FAILED"; tail -n 8 $O/build.log; exit 3; }
$O/obj/Vtb_s81sl_xrt_join > $O/run.log 2>&1
grep -E "JOINERR|JOINSUM|TIMEOUT" $O/run.log | head -6
if [ "$M" = base ]; then grep -q '^PASS' $O/run.log && { echo "PASS xrt join base N=$N seed=$S"; exit 0; }; echo "FAIL xrt join"; exit 1; fi
grep -q '^FAIL' $O/run.log && { echo "NEGATIVE_CONTROL_FAILED_AS_EXPECTED $M"; exit 0; }; echo "NEGATIVE_CONTROL_PASSED $M (bench blind)"; exit 1
