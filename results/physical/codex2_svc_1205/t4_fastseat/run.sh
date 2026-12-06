#!/bin/bash
set -eu
d=asap7/dp_svc_hi_dsdv_svc_rs__t4/base
test -s ../kit/before_dpl.odb
ln ../kit/before_dpl.odb "run/results/$d/3_4_place_resized.odb"
exec docker run --rm --user "$(id -u):$(id -g)" --name codex2-svc-fastseat --memory 38g --cpus 8 --memory-swap 38g -e HOME=/tmp -v "$(realpath ../kit):/work:ro" -v "$PWD:/arm" -v "$PWD/run:/work/run" openroad/orfs:asap7lock bash -ceu '
g++ -std=c++17 -O2 /arm/seat.cpp -o /arm/seat
cd /OpenROAD-flow-scripts/flow
make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=8 PRE_DETAIL_PLACE_TCL=/arm/seat.tcl do-3_5_place_dp'
