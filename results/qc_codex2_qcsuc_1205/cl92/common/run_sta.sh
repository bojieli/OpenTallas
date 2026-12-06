#!/bin/bash
set -eu
input=$1
script=$2
docker run --rm --user "$(id -u):$(id -g)" --cpus=8 -v "$PWD":/work -e "ODB=/work/$input" -e OT_TT_SETUP_MEASURE=1 opentallas/orfs:asap7lock-grtoff /bin/bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /work; exec openroad -exit -no_init -threads 8 "$1"' bash "$script"
