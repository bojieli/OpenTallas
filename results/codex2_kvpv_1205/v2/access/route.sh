#!/bin/bash
set -euo pipefail
cd /srv/opentallas-scratch2/claude/CODEX2-KVPV/clock-access
test "$(id -u)" != 0
docker run --rm --user 1000:1000 --cpus=8 --memory=48g --memory-swap=48g -v "$PWD:/w" -v "$PWD/../v2:/v2:ro" -v "$PWD/../v2/kit:/kit:ro" -e HOME=/tmp -e SS_DB=/w/routed.odb -e SS_OUT=/w/short_scan.json openroad/orfs:asap7lock-ot6 bash -c '
set -e
cd /w
for attempt in {1..180}; do if tail -c 40 source.def 2>/dev/null | grep -q "END DESIGN"; then break; fi; sleep 5; done
python3 make_fixture.py
OR=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
"$OR" -no_init -threads 8 -exit -metrics /w/fixture_route.json /w/fixture.tcl > /w/route.log 2>&1
"$OR" -no_init -threads 8 -exit /w/fresh_readback.tcl > /w/fresh_readback.log 2>&1
"$OR" -no_init -threads 8 -exit -python /v2/short_scan.py > /w/short_scan.log 2>&1
'
