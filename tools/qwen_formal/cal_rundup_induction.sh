#!/bin/bash
# One-step induction that the RUNDUP copy of `running` always equals `running`
# (RUNDUP=1, NE=16), and that mutant MUT=7 (copy not cleared at program end) breaks it.
# usage: cal_rundup_induction.sh   (yosys on PATH; run from the repo root)
set -u
D=rtl/qwen_sys/d2d_static_20261015
for m in 0 7; do
  yosys -p "read_verilog -sv -DOT_FORMAL $D/ot_qwen_d2d_cal_sysface32.sv $D/ot_qwen_d2d_static.sv; hierarchy -top ot_qwen_d2d_cal_sysface32 -chparam NE 16 -chparam RUNDUP 1 -chparam MUT $m; proc; setattr -mod -unset keep_hierarchy *; flatten; async2sync; memory -nomap; memory_map; opt; sat -tempinduct -maxsteps 4 -prove-asserts -set-init-zero -verify" > /tmp/cal_rundup_ind_$m.log 2>&1
  rc=$?; echo "MUT=$m rc=$rc"
  if [ $m = 0 ]; then [ $rc = 0 ] && grep -q "Induction step proven" /tmp/cal_rundup_ind_$m.log || exit 1
  else [ $rc != 0 ] || exit 1; fi
done
echo CAL_RUNDUP_INDUCTION_PASS
