#!/usr/bin/env bash
# run_smh_srlo.sh OUTDIR : lock-step of OT_SVC_SRLO in the softmax cluster (tb_smh_srlo_lockstep.sv).  Env: SRL (16), SRLO (5), SEEDS.
set -euo pipefail
O=$(realpath -m "$1"); SRL=${SRL:-16}; N=${SRLO:-5}; SEEDS=${SEEDS:-"1 2 3"}; mkdir -p "$O"
VL=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
source tools/s81_dv/svc_rs/rs_files.sh; D=rtl/dsrom_sys/s81_dv/su_sm
{ echo '`define OT_SVC_SRL '$SRL
  sed 's/^module ot_s81_su_smh_fold2 /module ot_s81_su_smh_fold2_f /' $D/ot_s81_su_smh_fold2.sv
  echo '`define OT_SVC_SRLO '$N;     sed 's/^module ot_s81_su_smh_fold2 /module ot_s81_su_smh_fold2_m /' $D/ot_s81_su_smh_fold2.sv
  echo '`define OT_SVC_SRLO_MUT';    sed 's/^module ot_s81_su_smh_fold2 /module ot_s81_su_smh_fold2_x /' $D/ot_s81_su_smh_fold2.sv; } > "$O/three.sv"
SRC=(); for f in "${RS_SRC[@]}"; do [ "$f" = "$D/ot_s81_su_smh_fold2.sv" ] || SRC+=("$f"); done
"$VL" --binary --top-module tb_smh_srlo_lockstep -Mdir "$O/obj" -j ${J:-8} -Wno-fatal -Wno-lint -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN -Irtl/dsrom_sys/s81_dv/svc_rs -DT_SRL=$SRL "${RS_DEF[@]}" \
  "$O/three.sv" "${SRC[@]}" "${RS_LIB[@]}" $D/test/tb_smh_srlo_lockstep.sv > "$O/build.log" 2>&1 || { grep -E "%Error" "$O/build.log" | head; echo "BUILD FAILED"; exit 1; }
rc=0; for s in $SEEDS; do "$O/obj/Vtb_smh_srlo_lockstep" +seed=$s | tee "$O/run_s$s.log" | tail -n 2; grep -q "SRLO_LOCKSTEP PASS" "$O/run_s$s.log" || rc=1; done
echo "SMH_SRLO rc $rc"; exit $rc
