#!/bin/bash
set -euo pipefail
source ../require-fleet.sh
route=$(pwd -P)
root=$(realpath ..)
upstream=/srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4/stock-reset
source="epyc9:$upstream"
route_seed="epyc9:${upstream%/stock-reset}/route-first/synth"
original="epyc13:${upstream%/stock-reset}/synth"
donor="$root/stock-reset/synth"
rel=asap7/dp_svc_hi_dsdv_svc_rs__t4/base
base="$donor/kit/run/results/$rel"
copy=(rsync -aH --protect-args -e 'ssh -o ConnectTimeout=90 -o BatchMode=yes')
mkdir -p "$base" "$donor/provenance"
if [[ ! -s "$donor/kit/config.mk" ]]; then
    "${copy[@]}" --exclude=/run/ --exclude=/macros/ --exclude='/.*' --exclude='/*.log' \
        "$route_seed/kit/" "$donor/kit/"
    "${copy[@]}" -- "$route_seed/kit/macros/" "$donor/kit/macros/"
fi
"${copy[@]}" -- "$route_seed/kit/run/objects" "$donor/kit/run/"
"${copy[@]}" --include='/1*' --exclude='*' -- "$original/kit/run/results/$rel/" "$base/"
"${copy[@]}" -- "$route_seed/flow-scripts" "$donor/"
"${copy[@]}" -- "$original/input.json" "$donor/"
"${copy[@]}" -- "$route_seed/provenance/" "$donor/provenance/"
for f in bin audit.sh audit-geometry.sh coverage.py fresh.tcl short_scan.py receipt.py clock_period.py tap_sink_receipt.py; do
    "${copy[@]}" -- "$source/$f" "$root/stock-reset/"
done
"${copy[@]}" -- "$route_seed/kit/run/results/$rel/4_cts.odb" "$base/4_1_cts.odb"
"${copy[@]}" -- "$route_seed/kit/run/results/$rel/4_cts.sdc" "$base/"
(
    cd "$base"
    sha256sum --check <<'CHECKPOINTS'
40a88eb227344b66c0a2dfb27d9140edb390defc908dbe7ab12ce3074a8581e4  4_1_cts.odb
55c35f0dded80382c454ee9f2fdabd9f77438661fd9e8f264275baf38871b7b2  4_cts.sdc
CHECKPOINTS
)
exec bash "$route/run-stage1.sh" stock-reset single-pass
