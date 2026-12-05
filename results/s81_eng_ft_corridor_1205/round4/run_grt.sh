#!/bin/bash
set -eu
d=$(cd "$(dirname "$0")" && pwd)
cd "$d/$1"
docker run --rm --user "$(id -u):$(id -g)" -v "$PWD:/w" -v "$d/probe.tcl:/w/probe.tcl:ro" -v "$d/constraint.sdc:/w/constraint.sdc:ro" -w /w openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -threads 8 -no_splash -exit probe.tcl > route.log 2>&1
