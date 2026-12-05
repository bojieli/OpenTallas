#!/bin/bash
# Run through ot-run after ORFS has written final DEF and ODB.
set -euo pipefail
k=$(realpath "$1")
out=$(realpath "$2")
core=$3
res=$(echo "$k"/run/results/asap7/*/base)
l=$(echo "$k"/run/logs/asap7/*/base)
test -s "$res/6_final.odb" && test -s "$res/6_final.def"
test -s "$l/5_2_route.json"
test ! -e "$out/fresh.rpt"
sha256sum "$res/6_final.odb" "$res/6_final.def" "$l/5_2_route.json" "$core" > "$out/input.sha256"
cat > "$out/fresh.tcl" <<'TCL'
read_db /in/6_final.odb
drt::check_drc -output_file /out/fresh.rpt
TCL
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$res:/in:ro" -v "$out:/out" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 8 -exit /out/fresh.tcl > "$out/fresh.log"
python3 - "$l/5_2_route.json" "$out" <<'PY'
import json, sys
from pathlib import Path
metric, out = map(Path,sys.argv[1:])
with (out/"fresh.rpt").open() as f:
    fresh=sum(line.startswith("violation type:") for line in f)
(out/"drc.json").write_text(json.dumps({"router_drc":json.loads(metric.read_text())["detailedroute__route__drc_errors"],
                                        "fresh_final_drc":fresh},indent=2)+"\n")
PY
python3 -I "$k/merged_gds_drc.py" run --parent-def "$res/6_final.def" --design kv3_hgland_w --core "kv_cland_w1057_ew_94a44=$core" --lef "$k/macros/kv_cland_w1057_ew_94a44.lef" --mem-gb 48 --out "$out/merged"
