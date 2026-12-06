#!/bin/bash
set -euo pipefail
docker run --rm --cpus=8 --memory=38g --user "$(id -u):$(id -g)" -v "$PWD":/work -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -threads 8 -exit /work/hold85.tcl' >hold85.log 2>&1
grep -q CODEX_HOLD85_DONE hold85.log
bash finish_stage.sh >route-finish.log 2>&1
