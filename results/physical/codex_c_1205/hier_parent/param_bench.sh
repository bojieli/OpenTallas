#!/bin/bash
set -eu
k=/dev/shm/CODEX-C/hier_parent
b="$k/bench_params"
g=/srv/opentallas-scratch2/claude/KV-GRID
d=/dev/shm/CODEX-C/west_broadcast/gen
cd "$b"
iverilog -g2012 -s tb -o params.vvp tb.sv "$k"/bench/{oracle,ring1560}.sv "$g/bench_w6/macro.sv" "$d/kv3_hgcol_ea/tb/stubs.sv" "$d/hgcol_o/tb/stubs.sv" "$k"/rtl/*.sv
vvp -n params.vvp
