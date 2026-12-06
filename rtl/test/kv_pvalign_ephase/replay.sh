#!/bin/bash
set -eu
out=$(realpath "$1")
bind=$2
image=$3
rtl=$4
here=$(cd "$(dirname "$0")" && pwd)
flags=$(python3 "$here/extract.py" "$bind" "$image")
echo "$flags"
# shellcheck disable=SC2086
iverilog -g2012 -s tb -o "$out/tb.vvp" $flags "$here/tb.sv" "$rtl/lib/ot_rst_relay_bounded32.sv" "$rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_ctl_tbf.sv" "$rtl/qwen_sys/split_20261014/qkd_astk_er_owner_st.sv"
vvp "$out/tb.vvp"
