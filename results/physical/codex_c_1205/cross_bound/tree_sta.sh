#!/bin/bash
set -eu
kit=$(cd "${1:?kit}" && pwd)
out=$(cd "${2:?private directory}" && pwd)
src=$(cd "$(dirname "$0")" && pwd)
stage=${3:-4_cts}
for period in 833 1666 2499; do
    maxio=$(awk -v n="$period" 'BEGIN {print n/5}')
    half=$(awk -v n="$period" 'BEGIN {print n/2}')
    sed -e "s/-period 833/-period $period/g" -e "s/-max 166.6/-max $maxio/g" -e "s/416.5/$half/g" \
        -e 's/-setup 60 /-setup 0 /g;s/-setup 30/-setup 0/g' "$src/constraint.sdc" > "$out/$period.sdc"
    docker run --rm --network none --user "$(id -u):$(id -g)" -v "$kit:/work:ro" -v "$out:/out" -v "$src:/tools:ro" \
        -e PERIOD="$period" -e STAGE="$stage" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad \
        -no_init -threads 2 -exit /tools/tree_sta.tcl > "$out/$period.log"
    grep -E 'TREE_SETUP|Startpoint:|Endpoint:|slack \(' "$out/$period.log"
done
