#!/bin/bash
# exactness of a generated head-column tile (REP-KV): tile == flat R5f column wiring fed one hop later; MUT 1 (two bits
# swapped) and MUT 2 (hop register dropped on one bus) must FAIL.  usage: run_exact.sh hgcol_o
set -eu
cd "$(dirname "$0")/$1"; t=$(mktemp -d)
for m in 0 1 2; do
  iverilog -g2012 -Ptb.MUT=$m -o $t/tb$m.vvp -s tb rtl/*.sv tb/gold.sv tb/stubs.sv tb/tb.sv
  vvp -n $t/tb$m.vvp | grep -o 'HGCOL.*' | tee $t/r$m
done
grep -q PASS$ $t/r0 && grep -q FAIL$ $t/r1 && grep -q FAIL$ $t/r2 && echo EXACT-GATE PASS
