#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD
b=$root/etile_final_checked/run/results/asap7/dp_ot_s81_etile__t1/base
corner=$1
source_dir=$root/etile_final_checked/signoff/$corner
output=$root/combined_paths_$corner
mkdir -p "$output"
python3 - "$source_dir" "$output" "$root/etile_seed/signoff/ff/ep_ff.tsv" <<'PY'
import csv, pathlib, sys
source, out, ff = map(pathlib.Path, sys.argv[1:])
with ff.open() as handle:
    rows = [r for r in csv.DictReader(handle, delimiter="\t") if r["start_kind"] != "port" and r["end_kind"] != "port"]
(out / "ends.txt").write_text("".join(r["endpoint"]+"\n" for r in rows))
text = (source / "session.tcl").read_text()
marker = "so PARASITICS spef\n"
assert text.count(marker) == 1
(out / "run.tcl").write_text(text.replace(marker, marker+"source /job/measure_seed.tcl\n", 1))
PY
sha256sum "$b"/6_final.{odb,spef} "$source_dir/sdcdir/golden.sdc" "$source_dir/sdcdir/core_taps_ff.sdc" > "$output/inputs.sha256"
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$b:/base:ro" \
  -v "$source_dir/sdcdir:/sdc:ro" -v "$root/etile_final_checked:/work:ro" -v "$root/etile_final_checked/nomcap:/nomcap:ro" \
  -v "$output:/out" -v "$root/jobs:/job:ro" -e OT_NOMCAP_DIR=/nomcap -e COLREP_CORNER="$corner" \
  --entrypoint /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad openroad/orfs:asap7lock -no_init -threads 4 -exit /out/run.tcl
sha256sum -c "$output/inputs.sha256"
