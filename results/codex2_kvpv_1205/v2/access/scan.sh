#!/bin/bash
set -eu
cd /srv/opentallas-scratch2/claude/CODEX2-KVPV/clock-access
test "$(id -u)" != 0
docker run --rm --user 1000:1000 --cpus=4 --memory=36g --memory-swap=36g -v "$PWD:/w" -v "$PWD/inputs/v2:/v2:ro" -e HOME=/tmp -e SS_DB=/w/routed.odb -e SS_OUT=/w/short_scan.json openroad/orfs:asap7lock-ot6 /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 4 -exit -python /v2/short_scan.py
