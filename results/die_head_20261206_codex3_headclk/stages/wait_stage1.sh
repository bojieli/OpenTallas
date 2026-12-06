#!/bin/bash
set -euo pipefail
route_unit=$1
host=$2
kit=$(realpath kit)
result_dir=("$kit"/run/results/asap7/*/base)
log_dir=("$kit"/run/logs/asap7/*/base)
while [ ! -s "${result_dir[0]}/5_2_route.odb" ] || [ ! -s "${log_dir[0]}/5_2_route.json" ]; do
  if ! systemctl --user is-active --quiet "$route_unit"; then
    echo "$route_unit ended without a detailed-route artifact and metrics" >&2
    exit 1
  fi
  sleep 30
done
export OT_RUN_NO_SCRATCH2=1
exec /home/ubuntu/.local/bin/ot-run --hosts "$host" --dir "$PWD" --mem 32 --threads 6 -- bash stage1.sh kit routed_export
