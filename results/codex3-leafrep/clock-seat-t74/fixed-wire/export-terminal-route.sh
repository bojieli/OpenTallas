#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
arm=$PWD
host=epyc8
base=asap7/dp_ot_s81sl_leaf__t74/base
until grep -Eq '^ot-run: (RAN on|NOT RUN|OT-RUN-CANCEL)' reroute.otrun.log; do sleep 30; done
if grep -Eq '^ot-run: RAN on .*exit 0$' reroute.otrun.log; then exit 0; fi
if [[ -e stage1/manifest.json ]]; then exit 0; fi
test -s "kit/run/results/$base/5_2_route.odb"
test -s "kit/run/logs/$base/5_2_route.json"
bash "$arm/stage1-tools/export.sh" "$arm" "$base" "$host" > export-terminal.log 2>&1
test -s "$arm/stage1/manifest.json"
native="$(dirname "$arm")/clock-seat-fixed-native-rcx"
test ! -e "$native/stage1/manifest.json"
nohup bash "$native/run-native-rcx.sh" > "$native/stages-terminal-export.log" 2>&1 </dev/null &
