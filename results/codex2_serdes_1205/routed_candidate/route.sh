set -euo pipefail
d=/srv/opentallas-scratch2/claude/CODEX2-SERDES
o=$d/combined
test -s "$o/guided.odb"
test -s "$o/route_eco.tcl"
docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -v "$o:/out" -v "$d/drc:/d:ro" -e X_IN=/out/guided.odb -e X_OUT=/out/5_2_route.odb -e X_DIR=/out -e X_THREADS=12 openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 12 -metrics /out/5_2_route.json -exit /out/route_eco.tcl > "$o/route.log" 2>&1
test -s "$o/5_2_route.odb"
test -e "$o/unrouted.txt"
test ! -s "$o/unrouted.txt"
