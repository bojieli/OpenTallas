#!/bin/bash
set -euo pipefail
D=$(realpath "$1")
host=$2
part=$3
route_name=$4
route_unit=$5
export_unit=$6
R=$D/$route_name
K=$R/kit
base=("$K"/run/results/asap7/*/base)
clock_unit=codex3-headclk-clock-local7-summary-e9.service
wait_for() {
  local file=$1 unit=$2
  until test -s "$file"; do
    if ! systemctl --user is-active --quiet "$unit"; then
      test -s "$file" || { echo "$unit ended without $file" >&2; return 1; }
    fi
    sleep 30
  done
}
wait_for "$R/routed_export/routed.sha256" "$export_unit"
for suffix in odb v spef; do
  wait_for "${base[0]}/6_final.$suffix" "$route_unit"
done

cd "$D/clock"
if [ "$host" = epyc9 ]; then
  wait_for "$PWD/local7/local_summary.json" "$clock_unit"
else
  clock_ssh=(ssh -n -o ConnectTimeout=90 epyc9)
  remote_receipt="$PWD/local7/local_summary.json"
  until "${clock_ssh[@]}" test -s "$remote_receipt"; do
    if ! "${clock_ssh[@]}" systemctl --user is-active --quiet "$clock_unit"; then
      "${clock_ssh[@]}" test -s "$remote_receipt" ||
        { echo "Local clock route ended without its complete receipt" >&2; exit 1; }
    fi
    sleep 30
  done
  mkdir -p local7 kit/clock
  (
    flock -x 8
    if [ ! -s local7/local_summary.json ]; then
      ssh_transport='ssh -o ConnectTimeout=90'
      rsync -a -e "$ssh_transport" "epyc9:$PWD/kit/clock/tree.json" kit/clock/
      rsync -a -e "$ssh_transport" --include='combo_drt.odb' --include='combo_drc.rpt' \
        --include='combo_*.spef' --include='tap_arrivals_*.json' --include='obstruction_coverage.json' \
        --include='local_extracted.sha256' --exclude='*' "epyc9:$PWD/local7/" local7/
      rsync -a -e "$ssh_transport" "epyc9:$PWD/local7/local_summary.json" local7/
    fi
  ) 8>local7/copy.lock
fi
mkdir -p "$R/rebalanced_local"
export OT_RUN_NO_SCRATCH2=1
exec /home/ubuntu/.local/bin/ot-run --hosts "$host" --dir "$PWD" --mem 48 --threads 12 \
  -- bash retime_local7.sh "$part" "$K" "$R/rebalanced_local"
