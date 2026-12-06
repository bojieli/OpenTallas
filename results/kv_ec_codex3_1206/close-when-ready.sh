#!/bin/bash
set -euo pipefail
unit=${1:?route scope}
base=$PWD/run/results/asap7/hc_kv3_hgcol_ec__319_68x1520_64/base
while [[ ! -s "$base/6_final.odb" || ! -s "$base/6_final.spef" ]] ||
    ! grep -q "\[INFO PSM-0040\] All shapes on net VDD are connected." route-finish.log; do
    systemctl --user is-active --quiet "$unit.scope" ||
        { echo "Route ended before its extracted netlist and SPEF were ready" >&2; exit 1; }
    sleep 15
done
bash ../quick-timing.sh
awk '$1=="SO" && $2=="STD_WNS_MAX" && $3>=-42 {pass=1} END {exit !pass}' quick-timing/tt/sta.log ||
    { echo "EXTRACTED setup outside the signoff window" >&2; exit 1; }
awk '$1=="SO" && $2=="STD_MIN_NONPORT" && $4==0 && $8==0 {pass=1} END {exit !pass}' quick-timing/ff/sta.log ||
    { echo "EXTRACTED internal FF hold violations" >&2; exit 1; }
bash ../qualify-when-ready.sh "$unit"
