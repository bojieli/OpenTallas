#!/bin/bash
# usage: station_run.sh OUTDIR : temporal induction of station_eq.sv; PASS = MUT=0 proven and MUT=1 refuted
set -euo pipefail
H=$(cd "$(dirname "$0")" && pwd); Y=${YOSYS:-$HOME/.local/opentallas-tools/yosys-0.68/bin/yosys}; mkdir -p "$1"; cd "$1"
for m in 0 1; do
  $Y -q -l st$m.log -p "read_verilog -sv -formal $H/station_eq.sv; chparam -set MUT $m station_eq; prep -top station_eq -flatten; async2sync; dffunmap; sat -tempinduct -prove-asserts -set-init-zero -maxsteps 20 -verify" >/dev/null 2>&1 && r=0 || r=1
  echo "MUT=$m rc=$r"; eval r$m=$r
done
[ $r0 -eq 0 ] && [ $r1 -ne 0 ] && grep -q "Induction step proven" st0.log && echo "PASS station: +1 cycle exact on both bits; bypass mutant refuted" || { echo FAIL; exit 1; }
