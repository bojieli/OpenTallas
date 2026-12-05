#!/bin/bash
set -eu
kit=$(realpath "$1")
testsrc=$(cd "$(dirname "$0")" && pwd)
head=/dev/shm/CODEX-C/west_broadcast/gen
for inst in hgi_ES_0 hgi_WS_0; do
    out="$kit/$inst"
    mkdir -p "$out"
    python3 "$testsrc/instance_bench.py" "$kit/bench" "$inst" "$out/tb.sv"
    iverilog -g2012 -s tb -o "$out/compare.vvp" "$out/tb.sv" "$kit/bench/oracle.sv" "$kit/bench/ring1560.sv" /srv/opentallas-scratch2/claude/KV-GRID/bench_w6/macro.sv "$head/kv3_hgcol_ea/tb/stubs.sv" "$head/hgcol_o/tb/stubs.sv" "$kit"/rtl/*.sv
    vvp -n "$out/compare.vvp" > "$out/comparison.log"
    grep -E 'COVER|TOTAL' "$out/comparison.log"
done
