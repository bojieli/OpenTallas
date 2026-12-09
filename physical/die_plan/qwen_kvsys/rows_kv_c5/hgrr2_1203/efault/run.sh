#!/bin/bash
# KV-HGRR2: staged-efault equivalence at the hg depths (iverilog).  usage: run.sh [OUTDIR]
set -u
H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../../../.." && pwd); OUT=${1:-/tmp/kvhgrr2_efault}; mkdir -p "$OUT"
python3 -I -c "import sys; sys.path.insert(0, sys.argv[1]); import bind_pad_tail_split as T; print(T.KEEP_CELL)" "$R/tools/die_plan" > "$OUT/ot_dp_dly_keep.sv" || exit 1
python3 -I "$H/mk_tb.py" "$R/rtl/test/kv_efault_stage_1120/tb_ot_dp_efault_stage.sv" "$OUT/tb_hg.sv" || exit 1
NF=0
for m in 0 1 2; do
  iverilog -g2012 -s tb_ot_dp_efault_stage -P tb_ot_dp_efault_stage.MUT=$m -o "$OUT/m$m.vvp" "$OUT/tb_hg.sv" "$R/rtl/lib/ot_dp_efault.sv" "$OUT/ot_dp_dly_keep.sv" > "$OUT/m$m.build.log" 2>&1 || { echo "BUILD_FAIL MUT $m"; head -5 "$OUT/m$m.build.log"; NF=$((NF+1)); continue; }
  vvp -n "$OUT/m$m.vvp" > "$OUT/m$m.log" 2>&1
  if [ $m = 0 ]; then grep -m1 "^PASS" "$OUT/m$m.log" || { echo "FAIL MUT 0"; head -5 "$OUT/m$m.log"; NF=$((NF+1)); }
  else if grep -q "^FAIL" "$OUT/m$m.log"; then grep -m1 "^FAIL" "$OUT/m$m.log" | sed 's/^/CAUGHT /'; else echo "MISSED MUT $m"; NF=$((NF+1)); fi; fi
done
echo "SUMMARY fail $NF"; [ $NF = 0 ]
