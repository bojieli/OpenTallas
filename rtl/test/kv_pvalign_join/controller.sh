#!/bin/bash
# Verify the private controller fix and both exact E-path parameter recipes.
set -eu
bind=$(realpath "$1")
out=$(realpath -m "$2")
tb=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$out"; cd "$out"
for p in rtl/lib/ot_rst_relay_bounded32.sv rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_ctl_tbf.sv rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_pair.sv rtl/hdc/ot_hdc_fp32_add_lat.sv rtl/hdc/ot_hdc_prefix.sv rtl/hdc/ot_hdc_fastfp.sv; do
    git -C "$tb" show "HEAD:$p" > "${p##*/}"
done
python3 - <<'PY'
from pathlib import Path
p=Path("ot_qwen_tp8_pv_wide_ctl_tbf.sv")
s=p.read_text()
assert s.count("reg[7:0] wage;")==1 and s.count("wage==8'(")==3
s=s.replace("reg[7:0] wage;", "localparam integer WAGE_W = COL_CHK < 255 ? 8 : $clog2(COL_CHK+2); reg[WAGE_W-1:0] wage;")
s=s.replace("wage==8'(", "wage==WAGE_W'(")
Path("candidate.sv").write_text(s)
PY
diff -u --label a/rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_ctl_tbf.sv --label b/rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_ctl_tbf.sv ot_qwen_tp8_pv_wide_ctl_tbf.sv candidate.sv > controller.patch || [ "$?" = 1 ]
rtl=(ot_rst_relay_bounded32.sv ot_qwen_tp8_pv_wide_pair.sv ot_hdc_{fp32_add_lat,prefix,fastfp}.sv "$bind/rtl/bind_cells.sv" "$tb/tb_controller.sv")
for d in 215 214 221 220; do
    iverilog -g2012 -s tb_controller -Ptb_controller.D="$d" -o "controller$d" candidate.sv "${rtl[@]}"
    vvp "controller$d"
done
iverilog -g2012 -s tb_controller -Ptb_controller.D=215 -o mutant ot_qwen_tp8_pv_wide_ctl_tbf.sv "${rtl[@]}"
if vvp mutant > mutant.log; then exit 1; fi
grep 'premature completion\|fault at' mutant.log
