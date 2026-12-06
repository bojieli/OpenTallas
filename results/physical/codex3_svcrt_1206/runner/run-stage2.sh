#!/bin/bash
set -euo pipefail
source ../require-fleet.sh
route=$(pwd -P)
out="$route/synth"
seed_record="$out/provenance/stage1-seed-kind"
seed_kind=stock-reset
if [[ -s "$seed_record" ]]; then read -r seed_kind < "$seed_record"; fi
case "$seed_kind" in
    stock-reset) parent=$(realpath ../stock-reset) ;;
    t2-subtree|t2-complete) parent=$(realpath ..) ;;
    *) echo "invalid stage-1 seed kind $seed_kind" >&2; exit 2 ;;
esac
kit="$out/kit"
rel=asap7/dp_svc_hi_dsdv_svc_rs__t4/base
base="$kit/run/results/$rel"
support="$parent"
if [[ -s "$out/provenance/followup-source" ]]; then support="$out"; fi
export PATH="$support/bin:$PATH" SIGNOFF_DOCKER="$support/bin/docker"
export SVC_ROUTE_SCRIPTS="$out/flow-scripts"
(cd "$route/export" && sha256sum --check SHA256SUMS)
image=$(head -1 "$out/provenance/stage1-image")
test "$(docker image inspect --format '{{.Id}}' "$image")" = "$(tail -1 "$out/provenance/stage1-image")"
test ! -e "$kit/signoff/signoff.json"
if [[ "$support" != "$out" ]]; then
    cp -p "$parent/synth/input.json" "$out/input.json"
    synthsrc="$parent/synth/kit/run/results/$rel"
    for f in "$synthsrc"/1*; do
        [[ -f "$f" ]] || continue
        if [[ ! -e "$base/${f##*/}" ]]; then ln "$f" "$base/${f##*/}"; fi
    done
    for f in audit.sh audit-geometry.sh coverage.py fresh.tcl short_scan.py receipt.py clock_period.py tap_sink_receipt.py; do
        cp -p "$parent/$f" "$out/$f"
    done
    cp -a "$parent/bin" "$out/bin"
fi
set +e
docker run --rm --cpus=16 --memory=64g --memory-swap=64g -v "$kit:/work" \
    -w /OpenROAD-flow-scripts/flow -e OT_DEFER_PARTITION_IR=1 "$image" bash -c '
set -euo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
m=(make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=16)
"${m[@]}" do-5_3_fillcell do-5_route do-5_route.sdc
"${m[@]}" do-finish
' > "$route/finish.log" 2>&1
finish_rc=$?
set -e
echo "SVCRT_STAGE2_FINISH_RC=$finish_rc"
for f in 6_final.odb 6_final.spef 6_final.sdc; do test -s "$base/$f"; done
sha256sum "$base/6_final.odb" "$base/6_final.spef" "$base/6_final.sdc" \
    "$kit/constraint.sdc" > "$out/provenance/stage2-inputs.sha256"
set +e
python3 -I "$kit/signoff.py" run --run-dir "$kit/run" --kit "$kit" --sdc "$kit/constraint.sdc" \
    --out "$kit/signoff" --corners tt,ff --image "$image" > "$route/timing.log" 2>&1
timing_rc=$?
set -e
echo "SVCRT_STAGE2_NATIVE_SIGNOFF_RC=$timing_rc"
sha256sum --check "$out/provenance/stage2-inputs.sha256"
test -s "$kit/signoff/signoff.json"
cp -p "$route/timing_witness.py" "$out/timing_witness.py"
python3 -I "$out/timing_witness.py" "$out"
# Geometry is run from the exact final ODB without changing its contents.
PATH="$out/bin:$PATH" bash "$out/audit-geometry.sh" "$out" "$image" 16 6_final.odb \
    > "$route/geometry.log" 2>&1
