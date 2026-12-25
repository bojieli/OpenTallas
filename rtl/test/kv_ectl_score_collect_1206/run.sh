#!/usr/bin/env bash
set -euo pipefail

test_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
repo=$(cd "$test_dir/../../.." && pwd)
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT

cd "$repo"
"${VERILATOR:-verilator}" --binary --timing -Wno-fatal -j "${OT_THREADS:-4}" \
    --top-module tb_score_collect --Mdir "$out/obj" \
    rtl/qwen_sys/kv_die_20261009/ot_qkvd_fifo.sv \
    rtl/hdc/nearhbm/ot_qkd_score_collect.sv \
    "$test_dir/tb_score_collect.sv"

test_binary=$out/obj/Vtb_score_collect
"$test_binary" > "$out/pass.log"
grep -F 'ECTL_SCORE_COLLECT PASS checked=144 overflow=1 orphan=1 context=1' "$out/pass.log"

ulimit -c 0
if "$test_binary" +mutate > "$out/mutant.log" 2>&1; then
    echo 'score mutation escaped the checker' >&2
    exit 1
fi
grep -F 'score mismatch row=7 head=2' "$out/mutant.log"
