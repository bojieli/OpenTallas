#!/bin/bash
set -eu
h=/srv/opentallas-scratch2/claude/CODEX2-DSDV/nh
exec docker run --rm --user "$(id -u):$(id -g)" -e OT_NOMCAP_DIR=/nomcap -v "$h/kit:/work:ro" -v "$h/kit/nomcap:/nomcap:ro" -v "$h/base:/base:ro" -v "$h/sdc:/sdc:ro" -v "$h/eco:/out" sha256:16470cea1d346bfa245e402108995a4f04a1e54fe7c7bb7441774d7f6a2ece29 /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -threads 4 -no_init -exit /out/probe.tcl
