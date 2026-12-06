#!/bin/bash
set -euo pipefail
test "$(id -u)" != 0
cd /srv/opentallas-scratch2/claude/CODEX2-KVPV/clock-access
d=/srv/opentallas-scratch2/claude/CODEX2-KVPV
mkdir -p inputs/v2/kit input-transfer
rsync -a --relative --files-from=- "epyc13:$d/" inputs/ <<'FILES'
v2/kit/run/results/asap7/dp_kv3_pv_v2/base/4_cts.odb
v2/kit/budget.json
v2/kit/macros/kv3_pv_pair.lef
v2/kit/pv_clock_v5.tcl
v2/short_scan.py
FILES
rsync -a "epyc13:$d/clock-access/"{export.tcl,make_fixture.py,fixture.tcl,fresh_readback.tcl,clock_windows.py,deck_helpers.py,deck.sh,route.sh} ./
cmd=(docker run --rm --user 1000:1000 --cpus=8 --memory=48g --memory-swap=48g -v "$PWD:/w" -v "$PWD/inputs/v2:/v2:ro" -v "$PWD/inputs/v2/kit:/kit:ro" -e HOME=/tmp -e SS_DB=/w/routed.odb -e SS_OUT=/w/short_scan.json -w /w openroad/orfs:asap7lock-ot6)
"${cmd[@]}" bash -c '
set -e
OR=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
"$OR" -no_init -threads 8 -exit /w/export.tcl > export.log 2>&1
python3 make_fixture.py
"$OR" -no_init -threads 8 -exit -metrics /w/fixture_route.json /w/fixture.tcl > route.log 2>&1
"$OR" -no_init -threads 8 -exit /w/fresh_readback.tcl > fresh_readback.log 2>&1
"$OR" -no_init -threads 8 -exit -python /v2/short_scan.py > short_scan.log 2>&1'
