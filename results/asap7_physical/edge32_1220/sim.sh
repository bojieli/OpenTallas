#!/bin/bash
set -euo pipefail
# Icarus ignores specify timing checks and leaves the delayed inputs undriven.
# Bypass those wires and preserve the cell UDP tables and logic.
sed -E '/^[[:space:]]*specify/,/^[[:space:]]*endspecify/d
         /^[[:space:]]*wire delayed_.*delayed_CLK;/d
         s/\bdelayed_(CLK|D|RESETN|SETN|SE|SI|ENA)\b/\1/g' *SEQ*RVT_TT*.v > seq-functional.v
for kind in candidate mapped;do
  iverilog -g2012 -DOT_MEM_NO_INIT -s tb -o "$kind.sim" seq-functional.v *{AO,OA,INVBUF,SIMPLE}_RVT_TT*.v "$kind.v" gold.v test.sv
  vvp "$kind.sim" | tee "$kind.out"
  grep -q '^PASS ' "$kind.out"
done
