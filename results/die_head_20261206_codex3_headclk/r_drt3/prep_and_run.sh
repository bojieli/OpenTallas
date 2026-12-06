#!/bin/bash
set -euo pipefail
B=$PWD/kit/run/results/asap7/dp_hd_lep0N/base
S=$PWD/../r_drt2/kit/run/results/asap7/dp_hd_lep0N/base/5_1_grt.odb
docker run --rm --network none --user "$(id -u):$(id -g)"   -v "$PWD/normalize/run.py:/normalize.py:ro" -v "$S:/input.odb:ro" -v "$B:/out"   openroad/orfs:asap7lock bash -c   'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -python -exit /normalize.py'   > normalize/receipt.log 2>&1
exec bash run.sh
