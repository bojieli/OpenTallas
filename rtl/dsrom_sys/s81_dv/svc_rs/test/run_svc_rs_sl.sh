#!/usr/bin/env bash
# RD-SVC-LO-RS: tree tile benches (iverilog).  Usage (repo root): run_svc_rs_sl.sh OUTDIR.  Exit 0 = every clean run
# PASSes and every planted fault FAILs.
set -u
O=$1; mkdir -p "$O"; D=rtl/dsrom_sys/s81_dv/svc_rs; bad=0
run() { # expect name params...
  local want=$1 name=$2; shift 2; local P=()
  for a in "$@"; do P+=("-Ptb_dsdv_svc_rs_sl.$a"); done
  iverilog -g2012 -DOT_RD_SLICE -I$D "${P[@]}" -s tb_dsdv_svc_rs_sl -o "$O/$name.vvp" rtl/common/ot_rd_link.sv \
    $D/dsdv_svc_rs_sl.sv $D/test/tb_dsdv_svc_rs_sl.sv >"$O/$name.build" 2>&1 || { echo "$name BUILD FAIL"; bad=1; return; }
  vvp "$O/$name.vvp" >"$O/$name.log" 2>&1
  local got; got=$(grep -xE 'PASS|FAIL' "$O/$name.log" | tail -1)
  echo "$name want=$want got=$got :: $(grep '^N=' "$O/$name.log")"
  [ "$got" = "$want" ] || bad=1
}
run PASS n2 N=2; run PASS n4 N=4; run PASS n8 N=8
run PASS n4hw N=4 HWB=8; run FAIL hwover N=4 HWB=14; run FAIL hwshallow N=4 HD=2
run FAIL flip FLIP=1; run FAIL drop DROP=1; run FAIL fast FAST=1; run FAIL noqueue MUTQ=1
exit $bad
