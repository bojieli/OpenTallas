#!/bin/bash
set -eu
d=$(cd "$(dirname "$0")" && pwd)
docker run --rm --user "$(id -u):$(id -g)" -v "$d:/w" -w /w openroad/orfs:asap7lock bash -ec '
r=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
"$r" -no_splash -exit -python reposition.py
"$r" -no_splash -exit -threads 8 reseat.tcl
"$r" -no_splash -exit -python seed.py
"$r" -no_splash -exit -threads 8 place.tcl
ARM=gp "$r" -no_splash -exit -python pathlegs.py' > "$d/physical.log" 2>&1
