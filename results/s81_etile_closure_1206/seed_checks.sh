#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD
b=etile_seed/run/results/asap7/dp_ot_s81_etile__t1/base
mode=$1
out=$root/seed_$mode
mkdir -p "$out"
ora=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
image=openroad/orfs:asap7lock
args=(docker run --rm --user "$(id -u):$(id -g)" --network none -v "$root/$b:/in:ro" -v "$out:/out" -w /out --entrypoint "$ora")
case "$mode" in
fresh)
  printf '%s\n' 'read_db /in/6_final.odb' 'drt::check_drc -output_file /out/fresh.rpt' 'puts FRESH_COMPLETE' > "$out/check.tcl"
  "${args[@]}" "$image" -no_init -threads 8 -exit /out/check.tcl
  awk '/violation type/ { counts[$0]++; n++ } END { print "TOTAL",n+0; for(k in counts) print counts[k],k }' "$out/fresh.rpt" > "$out/counts.txt"
  ;;
short)
  "${args[@]}" -v "$root/source/tools/physloop/actions/short_scan.py:/job/short_scan.py:ro" -e SS_DB=/in/6_final.odb -e SS_OUT=/out/short_scan.json "$image" -no_init -threads 2 -python -exit /job/short_scan.py
  test -s "$out/short_scan.json"
  ;;
esac
sha256sum "$b/6_final.odb" > "$out/odb.sha256"
