#!/bin/bash
set -eu
k=$(realpath ../kit)
d=$(realpath ../fastseat/run/results/asap7/dp_svc_hi_dsdv_svc_rs__t4/base)
test -f "$d/3_5_place_dp.odb"
exec docker run --rm --user "$(id -u):$(id -g)" --name codex2-svc-wirefit --memory 24g --memory-swap 24g --cpus 4 -v "$k:/work:ro" -v "$d:/placed:ro" -v "$PWD:/arm" -e ECO_DB=/placed/3_5_place_dp.odb --entrypoint /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad openroad/orfs:asap7lock -threads 4 -no_init -exit /arm/path.tcl
