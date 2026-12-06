#!/bin/bash
set -euo pipefail
D=/srv/opentallas-scratch2/claude/CODEX3-HEADCLK
base=kit/run/results/asap7/dp_hd_lep0N/base
input=$D/r_capacity_route/$base/5_1_grt-failed.odb
test -s "$input"
docker run --rm --network none --user "$(id -u):$(id -g)" \
  -v "$input:/input.odb:ro" -v "$PWD/$base:/out" \
  -v "$PWD/normalize.py:/code/normalize.py:ro" openroad/orfs:asap7lock bash -c \
  'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -python -exit /code/normalize.py'
test -s "$base/5_1_grt.odb"
exec bash run.sh
