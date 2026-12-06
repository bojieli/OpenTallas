#!/bin/bash
set -euo pipefail
D=$(realpath "$1")
host=$2
part=$3
route_name=$4
route_unit=$5
export_unit=$6
route_dir=$D/$route_name
kit=$route_dir/kit
base=("$kit"/run/results/asap7/*/base)
wait_for() {
  local file=$1 unit=$2
  until test -s "$file"; do
    if ! systemctl --user is-active --quiet "$unit"; then
      test -s "$file" || { echo "$unit ended without $file" >&2; return 1; }
    fi
    sleep 30
  done
}
wait_for "$route_dir/routed_export/routed.sha256" "$export_unit"
for suffix in odb v spef; do
  wait_for "${base[0]}/6_final.$suffix" "$route_unit"
done

cd "$D/clock"
if [ "$host" = epyc10 ]; then
  wait_for "$PWD/out/extracted.sha256" codex3-headclk-clock-region6-e10.service
else
  clock_ssh=(ssh -n -o ConnectTimeout=90 epyc10)
  remote_receipt="$PWD/out/extracted.sha256"
  until "${clock_ssh[@]}" test -s "$remote_receipt"; do
    if ! "${clock_ssh[@]}" systemctl --user is-active --quiet codex3-headclk-clock-region6-e10.service; then
      "${clock_ssh[@]}" test -s "$remote_receipt" ||
        { echo "Clock route ended without a completed extraction receipt" >&2; exit 1; }
    fi
    sleep 30
  done

  mkdir -p out regional5 kit/clock
  (
    flock -x 8
    if [ ! -s out/extracted.sha256 ]; then
      ssh_transport='ssh -o ConnectTimeout=90'
      rsync -a -e "$ssh_transport" "epyc10:$PWD/kit/clock/tree.json" kit/clock/
      rsync -a -e "$ssh_transport" "epyc10:$PWD/regional5/obstruction_coverage.json" regional5/
      for f in combo_drt.odb combo_TT.spef combo_FF.spef tap_arrivals_TT.json tap_arrivals_FF.json extracted.sha256; do
        rsync -a -e "$ssh_transport" "epyc10:$PWD/out/$f" out/"$f"
      done
    fi
  ) 8>out/copy.lock
fi
test -s regional5/obstruction_coverage.json
export OT_RUN_NO_SCRATCH2=1
exec /home/ubuntu/.local/bin/ot-run --hosts "$host" --dir "$PWD" --mem 48 --threads 12 \
  -- bash retime.sh "$part" "$kit" "$route_dir/rebalanced"
