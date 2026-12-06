#!/bin/bash
set -eu
exec docker run --rm --name codex2-svc-pg2 --user "$(id -u):$(id -g)" --cpus=6 --memory=36g --memory-swap=36g -v "$PWD/row2:/work:ro" -v "$PWD/macro3:/in:ro" -v "$PWD/pg:/out" -v "$PWD/pg.tcl:/pg.tcl:ro" --entrypoint /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad openroad/orfs:asap7lock -threads 6 -no_init -exit /pg.tcl
