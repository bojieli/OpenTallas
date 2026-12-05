#!/bin/bash
set -eu
p=/dev/shm/CODEX-C/hier_parent
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$p:/parent:ro" -v "$PWD:/result" -e OUT=/result -e IO_TCL=/parent/d1_canonical_from_plan.tcl -e ODB=/parent/run/results/asap7/codex_hier_parent/base/3_2_place_iop.odb openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 2 -python -exit /result/sites.py
