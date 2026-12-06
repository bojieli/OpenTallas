#!/usr/bin/env bash
# Q-KVFIX 0130: PINCAP slice wrapper bench (mut 0 exact, 1 lpc^1, 2 boot capture skipped, 3 ctrl_er capture dropped, 4 ctrl_es pin stage bypassed)
set -euo pipefail
out=${1:?fresh output directory}; mut=${2:-0}; mkdir -p "$out"
# OT_SLICE_BENCH_DEFS="-DCYCLES=250 -DOT_LI_RESET_ORIGIN ...": extra iverilog defines (LI-RESETORIGIN 12-06: short runs, LI form, BOOT_AT / HSKEW)
xdefs=(${OT_SLICE_BENCH_DEFS:-})
flags=(); if [[ $mut == 1 ]]; then flags+=(-DOT_SLICE_DIE_MUT); elif [[ $mut == 2 ]]; then flags+=(-DOT_SLICE_BOOT_MUT); elif [[ $mut == 3 ]]; then flags+=(-DOT_SLICE_ER_MUT); elif [[ $mut == 4 ]]; then flags+=(-DOT_SLICE_ES_MUT); fi
src=(rtl/qwen_sys/split_20261014/qkd_host_pc_slice_die.sv rtl/qwen_sys/split_20261014/qkd_host_pc_slice.sv rtl/qwen_sys/host_20261013/qkd_host_ingest_station.sv rtl/qwen_sys/host_20261013/qkd_host_static_pc_emback.sv rtl/qwen_sys/split_20261014/qkd_hbm_boot_static_completion.sv rtl/qwen_sys/split_20261014/qkd_hbm_boot_static.sv rtl/qwen_sys/split_20261014/qkd_hbm_boot_pc.sv rtl/qwen_sys/split_20261014/qkd_static_completion_ownerdemux.sv)
iverilog -g2012 -s tb_host_pc_slice_die_pinreg "${flags[@]}" "${xdefs[@]}" -o "$out/sim.vvp" rtl/test/qwen_split/tb_host_pc_slice_die_pinreg.sv "${src[@]}" > "$out/build.log" 2>&1
vvp "$out/sim.vvp" | tee "$out/result.log"
