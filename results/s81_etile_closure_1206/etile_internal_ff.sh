#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD
kit=$root/etile_fixed_tips_timing
source=$kit/signoff/ff
out=$root/fixed_tips_internal_ff
base=$kit/run/results/asap7/dp_ot_s81_etile__t1/base
mkdir -p "$out"
sha256sum -c "$kit/routed_export.sha256"
python3 -I - "$source/session.tcl" "$out/run.tcl" <<'PY'
import sys
from pathlib import Path
f, run = map(Path, sys.argv[1:])
marker = "\nso_timing STD\n"
original = f.read_text()
assert original.count(marker) == 1
run.write_text(original.split(marker)[0] + marker + "source /job/etile_internal_ff.tcl\n")
PY
sha256sum "$base"/6_final.{odb,spef} "$source/sdcdir/"*.sdc > "$out/inputs.sha256"
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$base:/base:ro" \
  -v "$source/sdcdir:/sdc:ro" -v "$kit:/work:ro" -v "$kit/nomcap:/nomcap:ro" \
  -v "$out:/out" -v "$root/jobs:/job:ro" -e OT_NOMCAP_DIR=/nomcap \
  --entrypoint /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad openroad/orfs:asap7lock -no_init -threads 4 -exit /out/run.tcl
sha256sum -c "$out/inputs.sha256"
