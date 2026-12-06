#!/bin/bash
set -euo pipefail
base=kit/run/results/asap7/dp_hd_lep0N_h/base
test -s cts_input.odb
docker run --rm --network none --user "$(id -u):$(id -g)" \
  -v "$PWD/cts_input.odb:/input.odb:ro" -v "$PWD/$base:/out" \
  -v "$PWD/default_clock.py:/code/default_clock.py:ro" openroad/orfs:asap7lock bash -c \
  'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -python -exit /code/default_clock.py'
test -s "$base/4_cts.odb"
exec bash run_fast.sh
