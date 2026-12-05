#!/bin/bash
set -eu
k=/dev/shm/CODEX-C/hier_reset
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$k:/work" -v /dev/shm/CODEX-C/hier_bound:/base:ro -e HOME=/work openroad/orfs:asap7lock bash -lc '
set -eu
source /OpenROAD-flow-scripts/env.sh >/dev/null
export RECORD=/work/restored.json
ODB=/base/probe.odb NEW_ODB=/work/restored.odb openroad -no_init -python -exit /work/restore_ft6_reset.py
AUDIT_ONLY=1 ODB=/work/restored.odb openroad -no_init -python -exit /work/restore_ft6_reset.py
'
