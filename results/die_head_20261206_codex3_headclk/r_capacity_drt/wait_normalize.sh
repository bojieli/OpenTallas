#!/bin/bash
set -euo pipefail
D=/srv/opentallas-scratch2/claude/CODEX3-HEADCLK
input=$D/r_capacity_route/kit/run/results/asap7/dp_hd_lep0N/base/5_1_grt-failed.odb
until [ -s "$input" ]; do
  if ! systemctl --user is-active --quiet codex3-headclk-r-capacity-e9.service; then
    test -s "$input" || { echo "GRT ended without a saved guide checkpoint" >&2; exit 1; }
  fi
  sleep 15
done
export OT_RUN_NO_SCRATCH2=1
exec /home/ubuntu/.local/bin/ot-run --hosts epyc9 --dir "$PWD" --mem 48 --threads 12 -- bash normalize_and_route.sh
