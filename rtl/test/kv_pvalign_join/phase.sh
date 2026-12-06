#!/bin/bash
# Run the last-reduction-to-join phase check with the production LC bank.
set -eu
tb=$(cd "$(dirname "$0")" && pwd)
out=$(realpath -m "$1")
mkdir -p "$out"
cd "$out"
for p in rtl/lib/ot_rst_relay_bounded32.sv rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_ctl_tbf.sv rtl/hdc/nearhbm/ot_qwen_tp8_pv_slice_lc_gen.sv rtl/hdc/nearhbm/ot_qwen_nearhbm_prod.sv rtl/hdc/ot_hdc_fp32_add_lat.sv rtl/hdc/ot_hdc_prefix.sv rtl/hdc/ot_hdc_fastfp.sv rtl/hdc/ot_hdc_fpu.sv physical/asap7_memory_macros/ot_sram_1r1w_32x128_m1/ot_sram_1r1w_32x128_m1.v; do
    git -C "$tb" show "HEAD:$p" > "${p##*/}"
done
iverilog -g2012 -s tb_sum_phase -o bank-phase ot_*.sv ot_sram_1r1w_32x128_m1.v "$tb/tb_sum_phase.sv"
vvp bank-phase
