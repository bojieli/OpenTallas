#!/bin/bash
# SVC-ARCH: lock-step bench of dsdv_sm_so_target with -DOT_SVC_SOW_STG (tools/s81_dv/svc_rs/apply_svcarch.py) against the
# unpatched text: every output every cycle, 400 random jobs a seed (tightest legal window, illegal config, bad row, short
# job, reset inside).  usage (cwd = repo root): sow_lock.sh OUTDIR ["seeds"]   last line SOW_LOCK PASS / FAIL
set -uo pipefail
O=$1; SEEDS=${2:-"1 2 3"}; mkdir -p "$O"
T=rtl/dsrom_sys/s81_dv/sm_target
sed 's/module dsdv_sm_so_target/module dsdv_sm_so_target_ref/' $T/dsdv_sm_so_target.sv > "$O/ref.sv"
cp $T/dsdv_sm_so_target.sv "$O/dut.sv"
grep -q OT_SVC_SOW_STG "$O/dut.sv" || python3 -I tools/s81_dv/svc_rs/apply_svcarch.py "$O/dut.sv" > "$O/apply.log"
grep -q OT_SVC_SOW_STG "$O/ref.sv" && sed -i 's/OT_SVC_SOW_STG/OT_SVC_SOW_STG_REF_NEVER/g' "$O/ref.sv"
SRC="rtl/hdc/v41x/ot_hdc_v41x_kreg.sv physical/asap7_memory_macros_v2/ot_sram_1r1w_32x64_m1/ot_sram_1r1w_32x64_m1.v $O/ref.sv $O/dut.sv $T/test/tb_sm_so_target_sow_lock.sv"
ok=1
for a in "on:-DOT_SVC_SOW_STG" "on_la:-DOT_SVC_SOW_STG -DOT_SVC_SMW_LA" "off:-DOT_SVC_SMW_LA" "mut:-DOT_SVC_SOW_STG -DOT_SVC_SOW_STG_MUT"; do
  n=${a%%:*}; d=${a#*:}
  for s in $SEEDS; do
    iverilog -g2012 $d -Ptb_sm_so_target_sow_lock.SEED=$s -o "$O/sim_$n" $SRC > "$O/build_$n.log" 2>&1 || { echo "BUILD_FAILED $n"; ok=0; continue; }
    vvp -n "$O/sim_$n" > "$O/run_${n}_s$s.log" 2>&1
    v=$(grep -o 'verdict=[A-Z]*' "$O/run_${n}_s$s.log" | tail -1); m=$(grep -c SOW_STG_MISMATCH "$O/run_${n}_s$s.log")
    echo "$n s$s $(grep SOWLOCK "$O/run_${n}_s$s.log" | tail -1) monitor_mismatch=$m"
    if [ $n = mut ]; then [ "$v" = verdict=FAIL ] || ok=0; else [ "$v" = verdict=PASS ] && [ "$m" = 0 ] || ok=0; fi
  done
done
[ $ok = 1 ] && echo "SOW_LOCK PASS" || { echo "SOW_LOCK FAIL"; exit 1; }
