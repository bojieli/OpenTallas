#!/bin/bash
set -euo pipefail
lane=$(dirname "$(readlink -f "$0")")
cd "$lane/$1"
master=${1%__ax_*}
replay=$lane/../replay
test -s normalization.json
extra=()
while IFS= read -r lib; do
  extra+=(--lib "$lib")
done < <(awk '$1=="read_liberty" && $2 ~ /\/(mvt\/|std\/[^\/]+FAKE\.lib$)/ {print $2}' "$replay/TT/init.tcl")
if [[ $master == tt_ctlm ]]; then
  while IFS= read -r lib; do
    extra+=(--lib "$lib")
  done < <(awk '$1=="read_liberty" && $2 ~ /ot_(rom_4096x(266|72)_m8|sram_1r1w_(32x128_m1|64x512_m1_r2c2))_tt\.lib$/ {print $2}' "$replay/TT/init.tcl")
fi
export PYTHONDONTWRITEBYTECODE=1
python3 "$lane/tools/die_sta.py" ilm --netlist normalized/6_final.v --spef normalized/6_final.spef --sdc input/6_final.sdc --libdir "$replay/library/libs/std" "${extra[@]}" --out ilm2 > ilm2.log 2>&1
grep -q '"unknown_cells": \[\]' ilm2/ilm.json
python3 "$lane/verify.py" "$PWD" "$replay/missing_drivers.json" --view ilm2 > restored.json
