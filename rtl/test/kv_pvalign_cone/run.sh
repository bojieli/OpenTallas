#!/usr/bin/env bash
# Usage: run.sh BIND BOOT_AGES_BOUND_PADDED_JSON REPO OUTPUT
set -euo pipefail
bind=$(realpath "$1")
boot=$(realpath "$2")
repo=$(realpath "$3")
out=$(realpath -m "$4")
test_dir=$(dirname "$(realpath "$0")")
mkdir -p "$out"
python3 "$test_dir/extract.py" --controller --boot-ages "$boot" "$bind" "$out/cone.sv"
sources=("$bind/rtl/bind_cells.sv"
         "$repo/rtl/common/ot_dp_clk_landing_ca.sv"
         "$repo/rtl/common/ot_dp_clk_landing.sv"
         "$repo/rtl/common/ot_meso_fifo.sv"
         "$repo/rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_ctl_tbf.sv"
         "$repo/rtl/lib/ot_rst_relay_bounded32.sv")
sha256sum "$bind/rtl/kv3_pv_v7_part.sv" "$bind/rtl/kv3_hub_C_part.sv" \
         "$bind/rtl/qwen_kvsys_bound_top.sv" "$boot" "${sources[@]}" > "$out/inputs.sha256"
iverilog -g2012 -s cone -o "$out/cone.vvp" "$out/cone.sv" "${sources[@]}"
vvp "$out/cone.vvp" | tee "$out/result.log"
