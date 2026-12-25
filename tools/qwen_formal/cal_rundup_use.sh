#!/bin/bash
# Proves `fire` and the `cnt` decrement really read the RUNDUP copy (run_c), not `running`.
# Method: stick the copy at 0 (its D input) and rebuild; the cycle-exact tb must FAIL.
#   A  stuck copy, source as is                       -> tb FAIL (the copy is used somewhere)
#   B  fire forced back to `running`, copy stuck      -> tb FAIL (so cnt reads the copy)
#   C  cnt decrement forced back to `running`, stuck  -> tb FAIL (so fire reads the copy)
# Control: unmodified source, RUNDUP=1, tb PASS. Run from the repo root, verilator on PATH.
set -u
D=rtl/qwen_sys/d2d_static_20261015; T=rtl/test/qwen_split/tb_qwen_syscal32.sv
W=$(mktemp -d /tmp/cal_rundup_use.XXXXXX); trap 'rm -rf $W' EXIT
run() { # name sedexpr expect(PASS|FAIL)
  mkdir -p $W/$1; cp $D/ot_qwen_d2d_static.sv $T $W/$1/
  sed -e "$2" $D/ot_qwen_d2d_cal_sysface32.sv > $W/$1/ot_qwen_d2d_cal_sysface32.sv
  if [ "$1" != control ] && cmp -s $W/$1/ot_qwen_d2d_cal_sysface32.sv $D/ot_qwen_d2d_cal_sysface32.sv; then echo "$1: sed changed nothing"; return 1; fi
  verilator --binary --timing -j 4 -Wno-fatal --top-module tb_qwen_syscal32 -GMUT=0 -GRUNDUP=1 --Mdir $W/$1/obj $W/$1/ot_qwen_d2d_static.sv $W/$1/ot_qwen_d2d_cal_sysface32.sv $W/$1/tb_qwen_syscal32.sv > $W/$1/build.log 2>&1 || { echo "$1: build failed"; return 1; }
  $W/$1/obj/Vtb_qwen_syscal32 > $W/$1/run.log 2>&1; trc=$?
  if grep -q SYSCAL32_PASS $W/$1/run.log && [ $trc = 0 ]; then got=PASS; else got=FAIL; fi
  echo "$1: tb $got (expected $3)"
  [ "$got" = "$3" ]
}
STUCK='s/\.d(run_d)/.d(1'"'"'b0)/'
rc=0
run control 's/^$/&/' PASS || rc=1
run A_stuck "$STUCK" FAIL || rc=1
run B_fire_running "$STUCK;s/wire fire=run_f&&/wire fire=running\&\&/" FAIL || rc=1
run C_cnt_running "$STUCK;s/else if(!halt_k\[4\]&&run_f&&cnt!=1)/else if(!halt_k[4]\&\&running\&\&cnt!=1)/" FAIL || rc=1
[ $rc = 0 ] && echo CAL_RUNDUP_USE_PASS || echo CAL_RUNDUP_USE_FAIL
exit $rc
