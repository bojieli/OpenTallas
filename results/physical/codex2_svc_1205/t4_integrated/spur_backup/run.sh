#!/bin/bash
set -eu
exec docker run --rm --user "$(id -u):$(id -g)" --name codex2-svc-guarded-spurs --memory 20g --memory-swap 20g --cpus 4 -v "$(realpath ../path_eco/kit):/work:ro" -v "$(realpath ../path_eco/runtime/short_hold):/placed:ro" -v "$PWD:/arm" --entrypoint /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad openroad/orfs:asap7lock -threads 4 -no_init -exit /arm/spur.tcl
