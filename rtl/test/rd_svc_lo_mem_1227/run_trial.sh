#!/usr/bin/env bash
# run_trial.sh KITDIR : ORFS synth floorplan place cts grt of a gen_trial.sh kit
W=$1
exec docker run --rm -u $(id -u):$(id -g) -e HOME=/work -v $W:/work openroad/orfs:asap7lock-ot6 bash -c \
  'cd /OpenROAD-flow-scripts/flow && make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/r2 NUM_CORES=8 synth floorplan place cts grt > /work/flow.log 2>&1; echo rc $?'
