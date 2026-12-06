#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
source_lane=/srv/opentallas-scratch2/claude/CODEX3-LEAFREP
source=epyc10:$source_lane
base=asap7/dp_ot_s81sl_leaf__t74/base
transfer=(rsync -a --compress --compress-choice=zstd --compress-level=1 -e "ssh -o ConnectTimeout=90")
"${transfer[@]}" "$source/clock-seat-t74/" "$PWD/"     --include /seat.tcl --include /reroute.sh --include /continue.sh     --include /clock_sites.py --include /audit_routed_clock.py --include /stage2.py     --include '/evidence/***' --include '/stage1-tools/***' --exclude '*'
mkdir -p "kit/run/results/$base" "kit/run/logs/$base" original
"${transfer[@]}" --exclude /run "$source/frozen-t74/kit/" "$PWD/kit/"
"${transfer[@]}" "$source/frozen-t74/kit/run/results/$base/5_1_grt.sdc" "$PWD/kit/run/results/$base/"
"${transfer[@]}" "$source/frozen-t74/kit/run/results/$base/5_2_route.odb" "$PWD/original/"
sed -i 's/epyc10/epyc13/g' continue.sh
# Core GDS is a separate Stage 3 input and must not slow the new route.
nohup bash "$PWD/continue.sh" > continue.log 2>&1 < /dev/null &
exec bash "$PWD/reroute.sh"
