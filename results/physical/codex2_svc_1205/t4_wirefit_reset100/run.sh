#!/bin/bash
set -eu
k=$(realpath ../kit)
d=$(realpath ../wirefit_platform)
test -f "$d/fit.odb"
exec docker run --rm --user "$(id -u):$(id -g)" --name codex2-svc-wirefit-r100 --memory 24g --memory-swap 24g --cpus 4 -v "$k:/work:ro" -v "$d:/placed:ro" -v "$PWD:/arm" -e ECO_DB=/placed/fit.odb --entrypoint /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad openroad/orfs:asap7lock -threads 4 -no_init -exit /arm/path.tcl
