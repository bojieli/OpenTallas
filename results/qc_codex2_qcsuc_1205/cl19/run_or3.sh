#!/bin/bash
set -eu
exec docker run --rm --user "$(id -u):$(id -g)" -v "$PWD:/work" -w /work -e HOME=/tmp -e ODB=/work/channel_drive.odb -e OT_CTS_MULTISCENE=0 openroad/orfs:asap7lock-ot6 bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1 && exec openroad -no_init -exit -threads 8 /work/or3.tcl'
