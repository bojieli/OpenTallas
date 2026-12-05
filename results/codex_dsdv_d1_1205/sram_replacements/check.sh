#!/bin/bash
set -euo pipefail
evidence=$(cd "$(dirname "$0")" && pwd)
repo=$(git -C "$evidence" rev-parse --show-toplevel)
out=${1:?Pass a writable scratch directory on the fleet}
mkdir -p "$out"
out=$(cd "$out" && pwd)
for mode in single_clock dual_clock; do
    if [[ $mode == single_clock ]]; then
        master=ot_sram_1r1w_128x256_m1_r2c2
    else
        master=ot_sram_1r1w2c_128x64_m1
    fi
    mkdir -p "$out/$mode"
    cd "$out/$mode"
    cp "$evidence/$mode"/{implementation.v,tb.sv} .
    git -C "$repo" show "HEAD:physical/asap7_memory_macros_v2/$master/$master.v" >reference.v
    sed "s/^module $master (/module reference (/" reference.v >ref_named.v
    for initial_state in unknown zero; do
        flags=()
        if [[ $initial_state == unknown ]]; then flags+=(-DOT_MEM_NO_INIT); fi
        iverilog -g2012 "${flags[@]}" -s tb -o simulation ref_named.v implementation.v tb.sv
        vvp simulation
    done
    if [[ $mode == single_clock ]]; then python3 "$evidence/$mode/row_proof.py"; fi
done
