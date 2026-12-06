#!/bin/bash
set -eu
candidate=$1
test -s "$candidate.odb"
docker run --rm --user "$(id -u):$(id -g)" --cpus=8 -v "$PWD":/work -e ODB="/work/$candidate.odb" -e FF_REPORT="$candidate.ff_paths.txt" opentallas/orfs:asap7lock-grtoff /bin/bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /work; exec openroad -exit -no_init -threads 8 ff_eval.tcl'
