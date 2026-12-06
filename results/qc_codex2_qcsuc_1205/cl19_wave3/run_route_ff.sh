#!/bin/bash
set -eu
exec docker run --rm --user "$(id -u):$(id -g)" --workdir /work -v "$PWD:/work" -e HOME=/tmp -e OT_CORNER=FF -e OT_POSTCTS_GRT=1 -e OT_POSTCTS_PATHS=0 -e ODB=/work/direct.odb openroad/orfs:asap7lock-ot6 bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null && exec openroad -no_init -exit -threads 12 /work/ff_route.tcl'
