#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD
in=$root/combined_clock_trim/5_2_route.odb
seam=$root/seam_combined_residual
out=$root/etile_fixed_tips
mkdir -p "$out"
sha256sum -c "$seam/inputs.sha256"
python3 -I - "$root" "$seam" "$out" <<'PY'
import json,sys
from pathlib import Path
root,seam,out=map(Path,sys.argv[1:])
rows=json.loads((root/"etile_cap_bind/cap_bindings.json").read_text())
assert len(rows)==4 and all(x["covered_by"] for x in rows),rows
(out/"geometry.tcl").write_bytes((root/"etile_cap_bind/cap_bindings.tcl").read_bytes())
tcl=(root/"source/tools/die_plan/eco2/eco2_session.tcl").read_text()
a=tcl.index("proc ot_eco2_seam_trim {} {")
b=tcl.index("# SEAM-TIP-FINAL",a)
(out/"trim.tcl").write_text(tcl[a:b])
PY
docker run --rm --network none --user "$(id -u):$(id -g)" \
  -v "$in:/input.odb:ro" -v "$out:/out" -v "$root/jobs:/job:ro" -v "$root/source/tools/die_plan:/tool:ro" \
  -v "$root/etile_seed:/work:ro" -v "$root/etile_seed/nomcap:/nomcap:ro" -v "$root/hold_eco/ins/libs.txt:/libs.txt:ro" \
  --entrypoint /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad openroad/orfs:asap7lock \
  -no_init -threads 12 -metrics /out/5_2_route.json -exit /job/freeze_signal_tips.tcl
sha256sum "$out"/5_2_route.{odb,def,json} > "$out/routed.sha256"
