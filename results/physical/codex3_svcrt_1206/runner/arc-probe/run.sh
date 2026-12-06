#!/bin/bash
set -euo pipefail
r=$(dirname "$PWD")
source "$r/require-fleet.sh"
p="$r/synth/kit"
base="$p/run/results/asap7/dp_svc_hi_dsdv_svc_rs__t4/base"
exec docker run --rm --user "$(id -u):$(id -g)" --cpus=1 --memory=6g --memory-swap=6g \
    -v "$base:/base:ro" -v "$p:/work:ro" -v "$PWD/check.tcl:/check.tcl:ro" \
    openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -exit /check.tcl
