#!/bin/bash
set -euo pipefail
out=$1
test -s "$out/5_2_route.odb" && test -s "$out/5_2_route.def"
test -s "$out/5_2_route.json"
design=$(awk '$1 == "DESIGN" {print $2; exit}' "$out/5_2_route.def")
[[ "$design" =~ ^[A-Za-z_][A-Za-z_0-9]*$ ]]
printf '%s\n' "read_db /work/$out/5_2_route.odb" \
  "write_verilog /work/$out/5_2_route.v" "write_lef /work/$out/from_db.lef" >"$out/export.tcl"
run=(docker run --rm --user "$(id -u):$(id -g)" --cpus 4 -v "$PWD:/work")
image=openroad/orfs:asap7lock-ot6
"${run[@]}" -e "OUT=$out" "$image" bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -threads 4 -exit "/work/$OUT/export.tcl"'
"${run[@]}" -e "OUT=$out" -e "DESIGN=$design" "$image" bash -lc '
  set -euo pipefail
  cd /OpenROAD-flow-scripts/flow
  files=(/OpenROAD-flow-scripts/flow/platforms/asap7/gds/*.gds)
  sed -e "s@<lef-files>[^<]*</lef-files>@<lef-files>/work/$OUT/from_db.lef</lef-files>@"     platforms/asap7/KLayout/asap7.lyt >"/work/$OUT/route.lyt"
  klayout -b -r util/def2stream.py     -rd "tech_file=/work/$OUT/route.lyt" -rd "layer_map="     -rd "in_def=/work/$OUT/5_2_route.def" -rd "design_name=$DESIGN"     -rd "in_files=${files[*]}" -rd "seal_file=" -rd "allow_empty="     -rd "out_file=/work/$OUT/5_2_route.gds"
'
sha256sum "$out"/5_2_route.{odb,def,v,gds,json} >"$out/export.sha256"
