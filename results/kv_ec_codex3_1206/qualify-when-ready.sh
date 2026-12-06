#!/bin/bash
set -euo pipefail
unit=${1:?route scope}
base=$PWD/run/results/asap7/hc_kv3_hgcol_ec__319_68x1520_64/base
while [[ ! -s "$base/6_final.def" ]] || ! tail -n 3 "$base/6_final.def" | grep -q "END DESIGN"; do
    systemctl --user is-active --quiet "$unit.scope" || { echo "Route ended before the final DEF" >&2; exit 1; }
    sleep 10
done
logs=$PWD/run/logs/asap7/hc_kv3_hgcol_ec__319_68x1520_64/base
jq -e '."detailedroute__route__drc_errors" == 0' "$logs/5_2_route.json" >/dev/null
bash merge-eco.sh >merged-drc.log 2>&1
while [[ ! -s "$base/6_final.gds" || ! -s "$base/kv3_hgcol_ec.lef" ]] ||
    ! grep -q "^AC_FRESH_DRC markers=" fresh_final.log; do
    systemctl --user is-active --quiet "$unit.scope" || { echo "Route ended before full export inputs" >&2; exit 1; }
    sleep 10
done
bash ../qualify.sh
