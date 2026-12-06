#!/bin/bash
set -eu
dbdir=/work/run/results/asap7/dp_svc_hi_dsdv_svc_rs__t4/base
exec docker run --rm --name codex2-svc-select2 --user "$(id -u):$(id -g)" --cpus=4 --memory=24g --memory-swap=24g -v "$PWD/row2:/work:ro" -v "$PWD/select2:/out" -v "$PWD/select_v2.tcl:/select_v2.tcl:ro" -v "$PWD/pg:/vt:ro" -e ECO_DB=/vt/layout.odb -e ECO_SDC=$dbdir/3_place.sdc --entrypoint /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad openroad/orfs:asap7lock -threads 4 -no_init -exit /select_v2.tcl
