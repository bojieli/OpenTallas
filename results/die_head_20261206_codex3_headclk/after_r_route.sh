#!/bin/bash
set -euo pipefail
lane_dir=$(realpath "$1")
clock_dir=$lane_dir/clock
route_dir=$lane_dir/${2:-r_drt3}
route_unit=${3:-codex3-headclk-r-drt-guides3-e9.service}
kit=$route_dir/kit
route_odb=$kit/run/results/asap7/dp_hd_lep0N/base/6_final.odb
wait_for_artifact() {
  local artifact=$1
  local unit=$2
  while [ ! -s "$artifact" ]; do
    if ! systemctl --user is-active --quiet "$unit"; then
      test -s "$artifact" || { printf 'Missing %s after %s ended\n' "$artifact" "$unit" >&2; return 1; }
    fi
    sleep 30
  done
}
wait_for_artifact "$route_odb" "$route_unit"
wait_for_artifact "${route_odb%.odb}.spef" "$route_unit"
wait_for_artifact "${route_odb%.odb}.v" "$route_unit"
wait_for_artifact "$clock_dir/out/extracted.sha256" codex3-headclk-clock-region5-e9.service
cd "$clock_dir"
export OT_RUN_NO_SCRATCH2=1
exec /home/ubuntu/.local/bin/ot-run --hosts "${4:-epyc9}" --dir "$PWD" --mem 36 --threads 8 -- bash retime.sh lep0N "$kit" "$route_dir/rebalanced"
