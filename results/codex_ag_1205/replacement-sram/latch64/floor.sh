#!/bin/bash
set -eu
master="$1"
exec docker run --rm --network none --user "$(id -u):$(id -g)" -v "$PWD:/lane" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -c 'set -eu; export PATH="/OpenROAD-flow-scripts/tools/install/yosys/bin:/OpenROAD-flow-scripts/tools/install/OpenROAD/bin:$PATH"; exec make DESIGN_CONFIG="/lane/$1/physical.mk" WORK_HOME="/lane/$1/work" NUM_CORES=4 YOSYS_EXE=/OpenROAD-flow-scripts/tools/install/yosys/bin/yosys OPENROAD_EXE=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad do-2_1_floorplan' bash "$master"
