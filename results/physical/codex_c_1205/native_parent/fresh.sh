#!/bin/bash
set -eu
kit=$(realpath "$1")
out=$(realpath "$2")
r=$(echo "$kit"/run/results/asap7/*/base)
log=$(echo "$kit"/run/logs/asap7/*/base)
cat > "$out/fresh.tcl" <<'TCL'
read_db /db/6_final.odb
drt::check_drc -output_file /out/fresh.rpt
TCL
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$r:/db:ro" -v "$out:/out" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 12 -exit /out/fresh.tcl > "$out/fresh.log"
sha256sum "$r/6_final.odb" "$log/5_2_route.json" "$out/fresh.rpt" > "$out/drc.sha256"
python3 - "$log/5_2_route.json" "$out" <<'PY'
import json,sys
from pathlib import Path
metrics,out=map(Path,sys.argv[1:])
with (out/"fresh.rpt").open() as f:
    fresh=sum(x.startswith("violation type:") for x in f)
doc=dict(router=json.loads(metrics.read_text())["detailedroute__route__drc_errors"],fresh_final=fresh)
(out/"drc.json").write_text(json.dumps(doc,indent=2)+"\n")
print(doc)
PY
