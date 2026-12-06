#!/bin/bash
set -euo pipefail
lane_dir=$(realpath "$1")
clock_dir=$lane_dir/clock
route_dir=$lane_dir/h_direct
base=$route_dir/kit/run/results/asap7/dp_hd_lep0N_h/base
until [ -s "$base/6_final.odb" ] && [ -s "$base/6_final.spef" ] && [ -s "$base/6_final.v" ]; do
  if ! systemctl --user is-active --quiet codex3-headclk-h-direct-e10.service; then
    printf 'H route ended without a final ODB, SPEF, and netlist\n' >&2
    exit 1
  fi
  sleep 30
done

ssh_cmd=(ssh -o ConnectTimeout=90)
while ! "${ssh_cmd[@]}" epyc9 test -s "$clock_dir/out/extracted.sha256"; do
  if ! "${ssh_cmd[@]}" epyc9 systemctl --user is-active --quiet codex3-headclk-clock-region5-e9.service; then
    printf 'Clock route ended without an extraction receipt\n' >&2
    exit 1
  fi
  sleep 30
done
mkdir -p "$clock_dir/out"
for name in combo_drt.odb combo_TT.spef combo_FF.spef tap_arrivals_TT.json tap_arrivals_FF.json extracted.sha256; do
  rsync -a -e 'ssh -o ConnectTimeout=90' "epyc9:$clock_dir/out/$name" "$clock_dir/out/$name"
done
cd "$clock_dir"
export OT_RUN_NO_SCRATCH2=1
exec /home/ubuntu/.local/bin/ot-run --hosts epyc10 --dir "$PWD" --mem 48 --threads 12 -- bash retime.sh lep0N_h "$route_dir/kit" "$route_dir/rebalanced"
