#!/bin/bash
set -euo pipefail
out=$2
docker run --rm --user "$(id -u):$(id -g)" --cpus 2 -e HOME=/tmp -v "$1:/script:ro" -v "$out:/routed:ro" -v "$out:/export" openroad/orfs:asap7lock bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -threads 2 -no_init -exit /script/route_view.tcl'
python3 "$1/manifest.py" "$out"
