#!/bin/bash
set -euo pipefail
family=$1
mode=$2
name=$3
mkdir -p "$name"
exec docker run --rm --name "pairabs-$name-$$" --user "$(id -u):$(id -g)" --cpus 8   -e "OT_GRT_TRANSITION_MODE=${PAIR_TRANSITION:-stock}" -v "$PWD:/work" -e "PAIR_ARM=$family $mode $name" openroad/orfs:asap7lock-ot6   bash -lc 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -threads 8 -exit /work/arms.tcl'   >"$name/grt.log" 2>&1
