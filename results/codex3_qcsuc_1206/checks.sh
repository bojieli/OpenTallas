#!/bin/bash
set -euo pipefail
image=openroad/orfs:asap7lock-ot6
openroad=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$PWD":/work -e OT_SHORT_SCAN_ARGS="/work/final.odb --out /work/short.json" --entrypoint "$openroad" "$image" -no_init -python -exit /work/odb_short_scan.py >short.log 2>&1 &
scan=$!
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$PWD":/work --entrypoint "$openroad" "$image" -no_init -exit /work/fresh.tcl >fresh.log 2>&1 &
fresh=$!
set +e
wait "$scan"
scan_rc=$?
wait "$fresh"
fresh_rc=$?
printf 'scan_rc=%s fresh_rc=%s\n' "$scan_rc" "$fresh_rc" > checks.status
test "$scan_rc" -eq 0 && test "$fresh_rc" -eq 0
