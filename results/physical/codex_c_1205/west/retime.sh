#!/bin/bash
set -eu
kit=$1 out=$2
p=$(cd "$(dirname "$0")" && pwd)
for c in tt ff; do
    libs=$(python3 - "$kit/signoff/$c/libraries.json" <<'PYLIB'
import json,sys
from pathlib import Path
receipt=json.loads(Path(sys.argv[1]).read_text())
assert receipt["status"]=="LOADED"
print(" ".join(item["path"] for item in receipt["libraries"]))
PYLIB
)
    test -n "$libs"
    docker run --rm --network none --user "$(id -u):$(id -g)" -v "$p:/tool:ro" -v "$kit:/work:ro" -v "$kit/nomcap_libs:/nomcap:ro" -v "$out:/out" -e OT_CORNER="$c" -e OT_LIBS="$libs" openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 4 -exit /tool/retime.tcl > "$out/retime_$c.log"
    grep "^RETIME " "$out/retime_$c.log"
done
