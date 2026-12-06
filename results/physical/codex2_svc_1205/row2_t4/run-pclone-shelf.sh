#!/bin/bash
set -eu
dbdir=/work/run/results/asap7/dp_svc_hi_dsdv_svc_rs__t4/base
exec docker run --rm --name codex2-svc-pclone --user "$(id -u):$(id -g)" --cpus=4 --memory=32g --memory-swap=32g -v "$PWD/row2:/work:ro" -v "$PWD/pclone:/out" -v "$PWD/pclone.tcl:/pclone.tcl:ro" -v "$PWD/select2:/vt:ro" -e ECO_DB=/vt/selected.odb -e ECO_SDC=$dbdir/3_place.sdc --entrypoint /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad openroad/orfs:asap7lock -threads 4 -no_init -exit /pclone.tcl
