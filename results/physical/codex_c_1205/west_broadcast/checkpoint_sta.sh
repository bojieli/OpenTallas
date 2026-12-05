#!/bin/bash
set -euo pipefail
kit=$1
out=$2
odb=$3
mkdir -p "$out"
docker run -i --rm --network none --memory=24g --cpus=8 -e ODB="$odb" -v "$kit":/work:ro -v "$(dirname "$(readlink -f "$0")")":/src:ro -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -s <<'INNER' > "$out/sta.log" 2>&1
set -e
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
set -uo pipefail
for c in tt ff; do
    var=LIB_FILES
    if [ "$c" = ff ]; then var=BC_LIB_FILES; fi
    files=$(make -s DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base "print-$var" | sed -n "s/^$var[:=] *//p")
    test -n "$files"
    LIBRARIES="$files" CORNER_VIEW="$c" openroad -no_init -threads 8 -exit /src/checkpoint_sta.tcl
done
INNER
grep '^WEST_STA ' "$out/sta.log" > "$out/data.txt"
cat "$out/data.txt"
