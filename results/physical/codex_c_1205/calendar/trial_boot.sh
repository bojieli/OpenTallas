#!/bin/bash
set -euo pipefail
W=$PWD
B=$W/trial_boot
I=$W/B0F3/image/cmp_mu833
G=$W/coherent3/gate
mkdir -p "$B"
cd "$W/root"
export PYTHONDONTWRITEBYTECODE=1
v=$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator
"$v" --binary --timing -O2 -Wno-fatal -Wno-lint -Wno-style -Wno-MULTIDRIVEN -Wno-UNOPTFLAT -Wno-WIDTH -Wno-PINMISSING --top-module tb_mu_kv_boot -Mdir "$B/obj" -j 8 -o sim -f rtl/test/mu_qwen_1018/lists/tb_mu_kv_boot.f > "$B/build.log" 2>&1
python3 /srv/opentallas-scratch2/claude/KV-BOOT-R5F/wmu.py "$G/fs_in.pkl" "$G/cmp_su" "$B" "$I"
cd "$B"
args=("+NW=471" "+IMG2=$I/target2.hex" "+IMG3=$I/target3.hex" "+STARTS=$B/bench_starts.txt" "+EVENTS=$B/bench_events.txt")
"$B/obj/sim" "+IMG=$I/target1.hex" "${args[@]}" > pass.log
grep 'PASS MU_KV_BOOT' pass.log
"$B/obj/sim" "+IMG=$B/mut_u0gap.hex" "${args[@]}" > mut.log
grep 'FAIL MU_KV_BOOT: user 0 differs from MU 0' mut.log
