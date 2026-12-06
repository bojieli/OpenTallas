#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD
odb=$(realpath "$1")
seam=$(realpath "$2")
name=$3
[[ $odb = "$root"/* && $seam = "$root"/* && "$name" =~ ^[a-zA-Z0-9_-]+$ ]]
out=$root/$name
hold_nets=()
if [ $# -eq 4 ]; then
  selected=$(realpath "$4")
  [[ $selected = "$root"/* && -s $selected ]]
  hold_nets=(-v "$selected:/hold_nets:ro")
fi
mkdir -p "$out"
# Preserve the upstream source intact and record which geometry was consumed.
sha256sum "$odb" "$seam/obs.json" "$seam/obs.tcl" > "$out/inputs.sha256"
python3 - "$root" "$seam" "$out" <<'PY'
from collections import defaultdict
import json, pathlib, sys
root, seam, out = map(pathlib.Path,sys.argv[1:])
report = json.loads((seam/"obs.json").read_text())
source = (seam/"obs.tcl").read_text()
rips = set()
obstructions = set()
trim_nets = {line.split("{",1)[1].split("}",1)[0] for line in source.splitlines() if line.startswith("lappend ::seam_trim ")}
for row in report["rows"]:
    label = row["category"]
    layer = "V4" if label.startswith("V4.") else label.split(".")[0]
    for net, rect, kind in row["parent"]:
        if label.endswith(".S.5") and kind == "rect_patch" and net in trim_nets:
            continue
        rips.add(net)
        obstructions.add((layer,*rect))
with (out/"seam.tcl").open("w") as handle:
    handle.write("set ::seam_obs {}\nset ::seam_nets {}\nset ::seam_trim {}\n")
    for layer, *rect in sorted(obstructions):
        assert layer in ("M4","M5","M6","V4","V5","V6"), layer
        handle.write(f"lappend ::seam_obs [odb::dbObstruction_create [ord::get_db_block] [[ord::get_db_tech] findLayer {layer}] {' '.join(map(str,rect))}]\n")
    for net in sorted(rips):
        assert "{" not in net and "}" not in net
        handle.write("lappend ::seam_nets {"+net+"}\n")
    for line in source.splitlines():
        if line.startswith("lappend ::seam_trim ") and line.split("{",1)[1].split("}",1)[0] not in rips:
            handle.write(line+"\n")
tcl=(root/"source/tools/die_plan/eco2/eco2_session.tcl").read_text()
start = tcl.index("proc ot_eco2_seam_trim {} {")
end = tcl.index("# SEAM-TIP-FINAL",start)
(out/"trim.tcl").write_text(tcl[start:end])
PY
python3 jobs/cut_obstructions.py etile_seed/run/results/asap7/dp_ot_s81_etile__t1/base/6_final.def "$root/cut_views/macros" "$seam/obs.json" "$out"
docker run --rm --network none -e OT_ETILE_CLOCK_TRIM "${hold_nets[@]}" --user "$(id -u):$(id -g)" \
  -v "$odb:/seed.odb:ro" -v "$out:/out" -v "$root/etile_seed:/work:ro" -v "$root/etile_seed/nomcap:/nomcap:ro" \
  -v "$root/jobs:/job:ro" -v "$root/source/tools/die_plan:/tool:ro" -v "$root/hold_eco/ins/libs.txt:/libs.txt:ro" \
  --entrypoint /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad openroad/orfs:asap7lock \
  -no_init -threads 12 -metrics /out/5_2_route.json -exit /job/repair_seam.tcl
sha256sum -c "$out/inputs.sha256"
