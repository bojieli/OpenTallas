#!/bin/bash
# From the repo, run under fleet admission. Build output and logs live in OUT.
set -eu
out=$(realpath "$1")
here=$(cd "$(dirname "$0")" && pwd)
repo=$(git -C "$here" rev-parse --show-toplevel)
files=(rtl/hdc/nearhbm/{ot_qwen_tp8_pv_wide_pair,ot_qwen_tp8_pv16_slice_gen,ot_qwen_tp8_pv_slice_lc_gen,ot_qwen_nearhbm_prod}.sv
       rtl/hdc/{ot_hdc_fp32_add_lat,ot_hdc_fastfp,ot_hdc_prefix}.sv
       physical/asap7_memory_macros/ot_sram_1r1w_32x128_m1/ot_sram_1r1w_32x128_m1.v)
for src in "${files[@]}"; do git -C "$repo" show "HEAD:$src" > "$out/${src##*/}"; done
cd "$out"
iverilog -g2012 -s tb -o bank.vvp "${files[@]##*/}" "$here/tb.sv"
shift
vvp bank.vvp "$@"
