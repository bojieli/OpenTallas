#!/bin/bash
set -euo pipefail
arm=/srv/opentallas-scratch2/claude/CODEX2-DSDV/nh/route
kit=$arm/kit
suffix=asap7/dp_dsdv_slice_lepe_nh_mus_LP__t1/base
img=sha256:16470cea1d346bfa245e402108995a4f04a1e54fe7c7bb7441774d7f6a2ece29
opts=(--rm --user "$(id -u):$(id -g)")
test -s "$arm/vt_moves.tcl"
docker run "${opts[@]}" -v "$arm:/arm:ro" -v "$arm/seed:/seed:ro" -v "$kit/run/results/$suffix:/out" "$img" /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -threads 4 -no_init -exit /arm/prepare.tcl
docker run "${opts[@]}" -v "$kit:/work" -w /OpenROAD-flow-scripts/flow "$img" bash -ec '
source /OpenROAD-flow-scripts/env.sh
make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=8 do-5_2_route'
