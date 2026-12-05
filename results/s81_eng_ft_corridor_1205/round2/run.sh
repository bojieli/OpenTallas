#!/bin/bash
set -eu
d=$(cd "$(dirname "$0")" && pwd)
exec > >(tee -a "$d/physical.log") 2>&1
docker run --rm --user "$(id -u):$(id -g)" -v "$d:/w" -w /w openroad/orfs:asap7lock bash -ec '
r=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
ARM=input "$r" -python -exit -no_splash seed.py
"$r" -threads 8 -no_splash -exit place.tcl
ARM=gp "$r" -python -exit -no_splash pathlegs.py'
