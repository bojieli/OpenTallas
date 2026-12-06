#!/bin/bash
set -euo pipefail
K=$(realpath "$1")
B=$(printf '%s\n' "$K"/run/results/asap7/*/base)
O=$(realpath -m "$2")
P=/OpenROAD-flow-scripts/flow/platforms/asap7
test -s "$B/6_final.odb"
mkdir -p "$O"
cp geometry.tcl odb_short_scan.py merged_audit.py "$O/"
python3 -I -B "$K/signoff.py" run --run-dir "$K/run" --kit "$K" --corners TT,FF   --out "$O/sta" --docker "$PWD/docker_user.sh" > "$O/sta.log" 2>&1 &
sta_pid=$!
if [ ! -s "$K/merged_gds_drc/verdict.json" ] && [ -s "$B/6_final.gds" ]; then
  core_packs=()
  for pack in /srv/opentallas-scratch/claude/COREGDS-PACK /srv/opentallas-scratch2/claude/COREGDS-PACK; do
    if [ -d "$pack" ]; then core_packs+=(-v "$pack:$pack:ro"); fi
  done
  docker run --rm --network none --user "$(id -u):$(id -g)" \
    -e HOME=/work -v "$K:/work" -v "$O:/out" "${core_packs[@]}" openroad/orfs:asap7lock bash -c \
    'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec python3 -I -B /out/merged_audit.py' \
    > "$O/merged.log" 2>&1 &
  merged_pid=$!
fi
docker run --rm --network none --user "$(id -u):$(id -g)"   -v "$B/6_final.odb:/input.odb:ro" -v "$O:/out" openroad/orfs:asap7lock bash -c   'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -threads 6 -exit /out/geometry.tcl'   > "$O/geometry.log" 2>&1 &
geom_pid=$!
docker run --rm --network none --user "$(id -u):$(id -g)"   -v "$B/6_final.odb:/input.odb:ro" -v "$O:/out"   -e OT_SHORT_SCAN_ARGS='/input.odb --out /out/short_scan.json --max-list 200'   openroad/orfs:asap7lock bash -c   'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -python -exit /out/odb_short_scan.py'   > "$O/short.log" 2>&1 &
scan_pid=$!
if [ -n "${merged_pid:-}" ]; then wait "$merged_pid" || true; fi
sta_rc=0; geom_rc=0; scan_rc=0
wait "$sta_pid" || sta_rc=$?
wait "$geom_pid" || geom_rc=$?
wait "$scan_pid" || scan_rc=$?
printf 'STA %s, geometry %s, short scan %s\n' "$sta_rc" "$geom_rc" "$scan_rc"
sha256sum "$B/6_final.odb" "$K/constraint.sdc" "$K/core_taps_ff.sdc" > "$O/sources.sha256"
test "$sta_rc" -eq 0 && test "$geom_rc" -eq 0 && test "$scan_rc" -eq 0
