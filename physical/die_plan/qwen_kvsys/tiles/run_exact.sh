#!/bin/bash
# exactness of a generated head-column tile (REP-KV): tile + the one remaining parent kst rank == the flat R5f column with
# both parent kst ranks, cycle for cycle (net 0 cycles).  Must FAIL: MUT 1 (two bits swapped), MUT 2 (tile-face register
# dropped on one bus), MUT 3 (reset release not delayed with the data), KD=0 (both parent ranks removed).
# usage: run_exact.sh hgcol_o
set -eu
cd "$(dirname "$0")/$1"; t=$(mktemp -d)
run() { iverilog -g2012 -Ptb.MUT=$1 -Ptb.KD=$2 -o $t/tb.vvp -s tb rtl/*.sv tb/kst.sv tb/gold.sv tb/stubs.sv tb/tb.sv
        vvp -n $t/tb.vvp | grep -o 'HGCOL.*' | tee $t/r$1$2; }
run 0 1; run 1 1; run 2 1; run 3 1; run 0 0
grep -q PASS$ $t/r01 && grep -q FAIL$ $t/r11 && grep -q FAIL$ $t/r21 && grep -q FAIL$ $t/r31 && grep -q FAIL$ $t/r00 && echo EXACT-GATE PASS
