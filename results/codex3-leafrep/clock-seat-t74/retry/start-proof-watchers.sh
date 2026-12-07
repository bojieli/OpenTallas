#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
arm=$PWD
native=$(dirname "$PWD")/clock-seat-native-rcx
source=epyc13:/srv/opentallas-scratch2/claude/CODEX3-LEAFREP/clock-seat-native-rcx
rsync -a -e "ssh -o ConnectTimeout=90" "$source/" "$native/" \
    --include /bind_pins.py --include /extract.sh --include /extract.tcl --include /run-native-rcx.sh --exclude '*'
sed -i 's/epyc13/epyc9/g' "$native/run-native-rcx.sh"
bash -n "$native/run-native-rcx.sh"
nohup bash "$native/run-native-rcx.sh" > "$native/stages.log" 2>&1 </dev/null &
nohup bash "$arm/deliver-academic.sh" epyc9 > "$arm/deliver.log" 2>&1 </dev/null &
while [[ ! -s "$arm/stage1/manifest.json" ]]; do
    if grep -Eq '^ot-run: (NOT RUN|RAN on .*exit [1-9][0-9]*)' "$arm/reroute.otrun.log"; then
        exit 1
    fi
    sleep 30
done
export OT_LANE=CODEX3-LEAFREP OT_RUN_NO_SPILL=1
mkdir -p "$arm/core-pack"
ot-run --mem 12 --threads 3 --hosts epyc9 --dir "$arm" -- rsync -a --compress --compress-choice=zstd --compress-level=1 -e "ssh -o ConnectTimeout=90" "epyc10:/srv/opentallas-scratch2/claude/CODEX3-LEAFREP/frozen-t74/core-pack/" "$arm/core-pack/" > "$arm/stage3-inputs.otrun.log" 2>&1
