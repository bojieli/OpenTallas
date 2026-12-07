#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
base=asap7/dp_ot_s81sl_leaf__t74/base
source=epyc13:/srv/opentallas-scratch2/claude/CODEX3-LEAFREP/clock-seat-t74
transfer=(rsync -a --partial --compress --compress-choice=zstd --compress-level=1 -e "ssh -o ConnectTimeout=90")
mkdir -p "kit/run/results/$base" "kit/run/logs/$base"
"${transfer[@]}" "$source/" "$PWD/" \
    --include /clock-seat-detail-native-retry.sh --include /continue.sh --include /clock_sites.py \
    --include /audit_routed_clock.py --include /stage2.py --include /academic_export.py \
    --include /deliver-academic.sh --include /seat.tcl --include /prepare_route.log \
    --include '/evidence/***' --include '/stage1-tools/***' --exclude '*'
"${transfer[@]}" --exclude /run "$source/kit/" "$PWD/kit/"
"${transfer[@]}" "$source/kit/run/results/$base/5_1_grt.odb" "$source/kit/run/results/$base/5_1_grt.sdc" "$PWD/kit/run/results/$base/"
sed -i 's/epyc13/epyc9/g' continue.sh
bash -n clock-seat-detail-native-retry.sh continue.sh
test -s "kit/run/results/$base/5_1_grt.odb"
