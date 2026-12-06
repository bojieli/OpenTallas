#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD
out=$root/column_truth_v2
mkdir -p "$out"
sha256sum -c seam_col_truth/inputs.sha256
python3 - "$root" "$out" <<'PY'
import json,pathlib,sys
r,o=map(pathlib.Path,sys.argv[1:])
seam=r/"seam_col_truth"
j=json.loads((seam/"obs.json").read_text())
assert j["markers"]==2 and j["trims"]==1 and all(row["category"]=="M4.S.5" for row in j["rows"]), j
tcl=(r/"source/tools/die_plan/eco2/eco2_session.tcl").read_text()
a=tcl.index("proc ot_eco2_seam_trim {} {")
b=tcl.index("# SEAM-TIP-FINAL",a)
(o/"trim.tcl").write_text(tcl[a:b])
lines=(seam/"obs.tcl").read_text().splitlines()
(o/"geometry.tcl").write_text("set ::seam_trim {}\n"+"\n".join(line for line in lines if line.startswith("lappend ::seam_trim "))+"\n")
PY
docker run --rm --network none --user "$(id -u):$(id -g)" \
 -v "$root/column_seed/inputs:/work:ro" -v "$root/column_seed/route:/in:ro" -v "$root/jobs:/job:ro" -v "$out:/out" \
 -v "$root/source/tools/die_plan:/tool:ro" --entrypoint /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad \
 openroad/orfs:asap7lock -no_init -threads 12 -metrics /out/5_2_route.json -exit /job/column_route.tcl
