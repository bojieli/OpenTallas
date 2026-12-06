#!/bin/bash
set -euo pipefail
D=/srv/opentallas-scratch2/claude/CODEX3-HEADCLK
path=kit/run/results/asap7/dp_hd_lep0N/base
docker run --rm --network none --user "$(id -u):$(id -g)" \
  -v "$D/r_drt3/$path/5_1_grt.odb:/in/initial.odb:ro" \
  -v "$PWD/$path:/out" -v "$PWD/shift_guide.py:/code/shift_guide.py:ro" \
  openroad/orfs:asap7lock bash -c \
  'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; exec openroad -no_init -python -exit /code/shift_guide.py'
test -s "$path/guide_shift.json"
exec bash run.sh
