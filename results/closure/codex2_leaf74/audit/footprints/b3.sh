#!/bin/bash
set -euo pipefail
d=$(dirname "$(realpath "$0")")
lane=$(dirname "$(dirname "$d")")
kit=$lane/b3_rcx/gen/ot_s81sl_leaf__t74
r=$kit/run/results/asap7/dp_ot_s81sl_leaf__t74/base
out=$(mktemp -d "$d/b3.XXXXXXXX")
echo "OUT=$out"
docker run --rm --user "$(id -u):$(id -g)" --cpus=2 -e HOME=/tmp -v "$d:/audit:ro" -v "$kit:/kit:ro" -v "$r/6_final.odb:/db.odb:ro" -v "$out:/out" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -threads 2 -python -exit /audit/read_parent.py
python3 "$d/footprints.py" --kit "$kit" --def "$r/6_final.def" --cells "$lane/core-pack/assembly_b3/out/parent_cells.json" --nested "$d/child_boxes/nested.json" --out "$out" --odb-reference "$out/odb-reference.json"
sha256sum "$r/6_final.odb" "$out/odb-reference.json" "$d/footprints.py" >"$out/sha256"
