#!/bin/bash
set -euo pipefail
d=/srv/opentallas-scratch2/claude/CODEX2-SERDES
o=$d/m5
g=$d/native_guides/m5
test -s "$g/guided.odb" && test -e "$g/ready"
test ! -e "$o/5_2_route.odb" && test ! -e "$o/route.log"
[[ "${1:-}" == verified || "${1:-}" == recompute ]]
ord=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -v "$o:/out" -v "$g:/in:ro" -e REUSE_PA="$1" -e X_IN=/in/guided.odb -e X_OUT=/out/5_2_route.odb -e X_DIR=/out -e X_THREADS=16 openroad/orfs:asap7lock "$ord" -no_init -threads 16 -metrics /out/5_2_route.json -exit /out/route.tcl >"$o/route.log" 2>&1
test -s "$o/5_2_route.odb"
test -s "$o/5_2_route.json"
test -f "$o/unrouted.txt" && test ! -s "$o/unrouted.txt"
