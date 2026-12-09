#!/bin/bash
# KV-HGRR2 combined row (PREHIT + merged leaves + part B without kf): scoped row gate on the K3HGR base, 11 hg types.
# usage: run_gate.sh OUTNAME
set -euo pipefail
src=/srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_k3hgr_pub_1203
w=/srv/opentallas-scratch2/claude/KV-HGRR2/INT/${1:-g2}
rt=$(readlink -f /srv/opentallas-scratch2/claude/rt/current)
pd=physical/die_plan/qwen_kvsys/plan_of_record
types=kv3_hg_v1__r889141819,kv3_hg_v1__r88f4bfb40,kv3_hg_v1__r8dffc461a,kv3_hg_v1p2,kv3_hg_v1p3__r81da466fe,kv3_hg_v1p3__r838481cd7,kv3_hg_v1p3__r8c662a835,kv3_hg_v1p4,kv3_hg_v1p5,kv3_hg_v1p6,kv3_hg_v3
export OT_LANE=KV-HGRR2 PYTHONDONTWRITEBYTECODE=1 OT_WIREPIPE=0
exec python3 -I -B $rt/tools/die_plan/row_gate.py gate --local --cow --die qwen_kvsys --src $src \
  --base $pd/plan_row_KV-PUB-K3HGR.json --asbuilt $pd/asbuilt_C3_ROW6.json \
  --row "script:$w/rowsrc/tools/die_plan/rows_kv_hgrr2.py::{in} {out} {report} $pd/asbuilt_C3_ROW6.json --leaves $w/rowsrc/physical/die_plan/qwen_kvsys/hgrr2_1203/leaves --b bins,krsp,rls,si,soft,efault,leaf" \
  --out $w/gate --types $types --rt $rt --lane KV-HGRR2 --plan-name plan_row_KV-HGRR2-K3HGR.json --mem 120 --bind-mem 104 \
  --env OT_WIREPIPE=0 --env OT_RST_COPIES_MAX=64 --env OT_BIND_YOSYS=/home/ubuntu/.local/opentallas-tools/yosys-0.68/bin/yosys \
  --env "OT_SIGNED_VIEW_SHA=$src/$pd/signed_view_sha_kv.json"
