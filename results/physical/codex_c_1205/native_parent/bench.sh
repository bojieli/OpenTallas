#!/bin/bash
set -eu
k=/dev/shm/CODEX-C/native_parent
g=/srv/opentallas-scratch2/claude/KV-GRID
d=/dev/shm/CODEX-C/west_broadcast/gen
cd "$k/bench"
iverilog -g2012 -s tb -o compare.vvp tb.sv oracle.sv ring1560.sv "$g/bench_w6/macro.sv" "$d/kv3_hgcol_ea/tb/stubs.sv" "$d/hgcol_o/tb/stubs.sv" "$k"/rtl/*.sv
vvp -n compare.vvp
