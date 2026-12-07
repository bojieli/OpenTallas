#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
lane=$(dirname "$PWD")
source=epyc9:$lane/clock-seat-t74
base=asap7/dp_ot_s81sl_leaf__t74/base
mkdir -p "kit/run/results/$base" "kit/run/logs/$base" seed
transfer() {
    rsync -a --partial --compress --compress-choice=zstd --compress-level=1 -e "ssh -o ConnectTimeout=90" "$@"
}
transfer "$source/" "$PWD/" --include /continue.sh --include /audit_routed_clock.py \
    --include /clock_sites.py --include /stage2.py --include /academic_export.py \
    --include /deliver-academic.sh --include '/stage1-tools/***' --include '/evidence/***' \
    --exclude '*'
transfer --exclude /run "$source/kit/" "$PWD/kit/"
transfer "$source/kit/run/results/$base/5_1_grt.odb" "$PWD/seed/"
transfer "$source/kit/run/results/$base/5_1_grt.sdc" "$PWD/kit/run/results/$base/"
ssh -n -o ConnectTimeout=90 epyc10 "git -C '$lane/source-pinned-wt' show '281f6641a24:tools/die_plan/clk_freeze.tcl'" > clk_freeze.tcl
sed -i 's/epyc9/epyc8/g' continue.sh
test -s clk_freeze.tcl
