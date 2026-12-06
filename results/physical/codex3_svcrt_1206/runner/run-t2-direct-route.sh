#!/bin/bash
set -euo pipefail
source ../require-fleet.sh
route=$(pwd -P)
root=$(realpath ..)
remote="epyc13:$root"
donor="$root/synth"
rel=asap7/dp_svc_hi_dsdv_svc_rs__t4/base
base="$donor/kit/run/results/$rel"
copy=(rsync -aH --protect-args -e 'ssh -o ConnectTimeout=90 -o BatchMode=yes')
test ! -e "$donor/kit/config.mk"
mkdir -p "$base" "$donor/provenance"
"${copy[@]}" --exclude=/run/ --exclude=/smell_review/ --exclude='/.*' \
    --exclude='/FAIL*' --exclude='/*.log' --exclude='/4_cts*' \
    "$remote/synth/kit/" "$donor/kit/"
"${copy[@]}" -- "$remote/synth/kit/run/objects" "$donor/kit/run/"
"${copy[@]}" --include='/1*' --exclude='*' -- "$remote/synth/kit/run/results/$rel/" "$base/"
"${copy[@]}" -- "$remote/synth/flow-scripts" "$remote/synth/input.json" "$donor/"
"${copy[@]}" -- "$remote/synth/provenance/" "$donor/provenance/"
for f in bin audit.sh audit-geometry.sh coverage.py fresh.tcl short_scan.py receipt.py clock_period.py tap_sink_receipt.py; do
    "${copy[@]}" -- "$remote/$f" "$root/"
done
# The full CTS result was separately hardlinked while the native T2 job was live.
seed="$root/route-first-t2/synth/provenance/native-t2-cts"
if ! ssh -o ConnectTimeout=90 -o BatchMode=yes epyc13 "test -s '$seed/4_1_cts.odb'"; then
    seed="$root/synth/kit/run/results/$rel"
fi
ssh -o ConnectTimeout=90 -o BatchMode=yes epyc13 \
    "cd '$seed' && sha256sum 4_1_cts.odb 4_cts.sdc" > "$donor/provenance/t2-complete-source.sha256"
"${copy[@]}" -- "epyc13:$seed/4_1_cts.odb" "epyc13:$seed/4_cts.sdc" "$base/"
(cd "$base" && sha256sum --check "$donor/provenance/t2-complete-source.sha256")
exec bash "$route/run-stage1.sh" t2-complete single-pass-coarse
