#!/bin/bash
set -euo pipefail
cd /srv/opentallas-scratch2/claude/CODEX3-HEADCLK/h
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$PWD/orfs-scripts:/out" openroad/orfs:asap7lock   cp -R /OpenROAD-flow-scripts/flow/scripts/. /out/
exec bash run_kit2.sh hd_lep0N_h route 48 12
