#!/bin/bash
# tile_check.sh TILE: check a routed tile (read-only): router report count, standalone drt::check_drc, all-layer short scan and,
# when the standalone check has markers, drc_truth (class A-E artifact vs real) printed NEXT TO the standalone count (never replacing it).
# env: TILE_CHECK_ROOT (default the DIE-QC qc8r tree: tiles/<t>/routed.odb + drt_drc.rpt, results in tilecheck/<t>/scan.*)
#      TILE_CHECK_DOCKER_MEM (docker --memory of every container, default 60g: a repaired kit2h tile died with 'standalone DRC incomplete' at 12 g and 28 g, passed at 60 g)
#      ot-run does not pass env to the wrapped command: write  ot-run ... -- env TILE_CHECK_ROOT=... bash tile_check.sh <t>
set -euo pipefail
t=$1
root=${TILE_CHECK_ROOT:-/srv/opentallas-scratch2/claude/DIE-QC/qc8r}
tile=$root/tiles/$t
out=$root/tilecheck/$t
tool=$(readlink -f /srv/opentallas-scratch2/claude/rt/current/tools/die_plan)
here=$(cd "$(dirname "$(readlink -f "$0")")" && pwd)
image=openroad/orfs:asap7lock
openroad=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
docker_run=(docker run --rm --network none --memory "${TILE_CHECK_DOCKER_MEM:-60g}" -u "$(id -u):$(id -g)")
mkdir -p "$out"
fresh=$(mktemp -d "$out/scan.XXXXXXXX")
printf 'read_db /d/routed.odb\ndrt::check_drc -output_file /o/after.rpt\nputs CHK_DONE\n' > "$fresh/chk.tcl"

if ! "${docker_run[@]}" -v "$tile:/d:ro" -v "$fresh:/o" "$image" "$openroad" \
    -no_init -threads 4 -exit /o/chk.tcl > "$fresh/standalone.log" 2>&1 \
    || ! grep -qx CHK_DONE "$fresh/standalone.log"; then
    echo "TILECHECK_ERROR $t standalone DRC incomplete ($fresh)"
    exit 2
fi

scan_rc=0
"${docker_run[@]}" -e 'OT_SHORT_SCAN_ARGS=/d/routed.odb --out /o/short.json --min-wired-frac 0.5' \
    -v "$tile:/d:ro" -v "$fresh:/o" -v "$tool:/tool:ro" "$image" "$openroad" \
    -no_init -python -exit /tool/odb_short_scan.py > "$fresh/short.log" 2>&1 || scan_rc=$?

if grep -q "violation type" "$fresh/after.rpt"; then       # drc_truth only when there is something to classify
    python3 -I "$tool/drc_truth.py" --odb "$tile/routed.odb" --threads 4 --mem 12 --out "$fresh/drc_truth.json" > "$fresh/drc_truth.log" 2>&1 || true
fi

python3 -I "$here/tile_check_report.py" "$t" "$tile" "$fresh" "$scan_rc"
