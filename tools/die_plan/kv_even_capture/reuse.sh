#!/usr/bin/env bash
set -euo pipefail
docker run --rm -i --user "$(id -u):$(id -g)" --cpus=4 -e HOME=/tmp \
  -v "$PWD:/work" -w /work openroad/orfs:asap7lock bash -s <<'CONTAINER'
set -eo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
set -u
openroad -threads 4 -python -exit /work/reuse.py
cat > /tmp/bind.tcl <<'TCL'
read_db /work/seed.odb
set_routing_layers -signal M2-M7 -clock M4-M7
read_guides /work/cor.guide
if {![grt::have_routes]} {error "candidate guides did not bind"}
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all reuse
ot_pg_require_bound reuse
write_db /work/native-guided.odb
TCL
openroad -threads 4 -exit /tmp/bind.tcl
CONTAINER
