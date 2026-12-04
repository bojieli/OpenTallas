#!/bin/bash
# exactness of the even head-column tiles: tile (inputs arriving as in the die) == flat R5f column, cycle for cycle.
# Must FAIL: MUT=1 (two front-bus bits swapped), broadcast one rank early/late (NBC), odd buses not delayed (KPD=0).
set -eu
cd "$(dirname "$0")/$1"; t=$(mktemp -d); far=$([ "$1" = kv3_hgcol_ea ] && echo 3 || echo 1)
run() { iverilog -g2012 -Ptb.MUT=$1 -Ptb.NBC=$2 -Ptb.KPD=$3 -o $t/tb.vvp -s tb rtl/*.sv tb/gold.sv tb/stubs.sv tb/tb.sv
        vvp -n $t/tb.vvp | grep -o 'KV3_.*' | tee $t/r$4; }
run 0 $far 1 ok; run 1 $far 1 swap; run 0 $((far-1)) 1 bc; run 0 $far 0 kp
grep -q PASS$ $t/rok && grep -q FAIL$ $t/rswap && grep -q FAIL$ $t/rbc && grep -q FAIL$ $t/rkp && echo EXACT-GATE PASS
