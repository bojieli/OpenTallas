#!/bin/bash
set -eu
mkdir -p ff
exec docker run --rm --user "$(id -u):$(id -g)" --memory 24g --memory-swap 24g --cpus 4 --name codex2-svc-guarded-spurs-ff -e ECO_DB=/in/guarded_spurs.odb -e LEGAL_INPUT=1 -e ECO_SDC=/work/run/results/asap7/dp_svc_hi_dsdv_svc_rs__t4/base/2_floorplan.sdc -v "$(realpath ../path_eco/kit):/work:ro" -v "$PWD:/in:ro" -v "$(realpath ../path_eco/runtime):/code:ro" -v "$PWD/ff:/out" --entrypoint /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad openroad/orfs:asap7lock -threads 4 -no_init -exit /code/ff.tcl
