#!/bin/bash
# Check an exact routed ODB while merged DRC and the native STA can progress.
set -euo pipefail
route=$(cd "$(dirname "$0")" && pwd)
out=$(realpath "$1")
img=$2
threads=$3
db=$4
[ -n "${OT_HEAVY_UNIT:-}" ] && [ "$(id -u)" = 1000 ]
if [[ "$(command -v docker)" == /usr/local/lib/ot-heavy/bin/docker ]]; then
    export PATH="$route/bin:$PATH"
fi
[ "$(command -v docker)" = "$route/bin/docker" ]
case "$db" in 6_final.odb|5_route.odb|5_2_route.odb) ;; *) exit 2;; esac
base="$out/kit/run/results/asap7/dp_svc_hi_dsdv_svc_rs__t4/base"
audit="$out/audit"
test -s "$base/$db"
test ! -e "$base/$db.1"
mkdir -p "$audit"
exec 9>"$audit/geometry.lock"
flock 9
if [[ -s "$audit/geometry.sha256" && -s "$audit/database" &&
      "$(cat "$audit/database")" == "$db" && -s "$audit/fresh.rc" &&
      -s "$audit/short_scan.rc" ]] &&
    sha256sum --check --status "$audit/geometry.sha256"; then
    printf 'Reusing exact-ODB geometry results for %s\n' "$db"
    exit 0
fi
if [[ -e "$audit/database" ]]; then
    history=$(mktemp -d "$out/provenance/geometry-superseded.XXXXXX")
    for file in database geometry.sha256 geometry.pending.sha256 fresh.log fresh.rpt fresh.rc \
                short_scan.log short_scan.json short_scan.rc; do
        if [[ -e "$audit/$file" ]]; then mv -T "$audit/$file" "$history/$file"; fi
    done
fi
sha256sum "$base/$db" "$route/fresh.tcl" "$route/short_scan.py" > "$audit/geometry.pending.sha256"
echo "$db" > "$audit/database"
ord=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
mounts=(-v "$base:/db:ro" -v "$audit:/audit" -v "$route/fresh.tcl:/fresh.tcl:ro" -v "$route/short_scan.py:/short_scan.py:ro")
dr=0
docker run --rm "${mounts[@]}" -e SVC_ROUTE_DB="/db/$db" "$img" "$ord" -threads "$threads" -no_init -exit /fresh.tcl > "$audit/fresh.log" 2>&1 || dr=$?
ss=0
docker run --rm "${mounts[@]}" -e SS_DB="/db/$db" -e SS_OUT=/audit/short_scan.json "$img" "$ord" -threads "$threads" -python -exit /short_scan.py > "$audit/short_scan.log" 2>&1 || ss=$?
sha256sum --check "$audit/geometry.pending.sha256"
printf '%s\n' "$dr" > "$audit/fresh.rc"
printf '%s\n' "$ss" > "$audit/short_scan.rc"
mv -T "$audit/geometry.pending.sha256" "$audit/geometry.sha256"
