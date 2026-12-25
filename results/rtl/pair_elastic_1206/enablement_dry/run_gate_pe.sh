#!/bin/bash
# PAIR-ELASTIC: kv3_sys_c-scoped KV row gate of C-PAIR-ELASTIC on the m5 rows (strip + start settle), PRIVATE derived source
# src_pe (kv_r6_refloor_1204 + OT_PAIR_ELASTIC RTL).  Private prototype, no push, no apply.  usage: TAG
set -euo pipefail
export OT_ROW_GATE_CACHE=0 OT_LANE=PAIR-ELASTIC PYTHONDONTWRITEBYTECODE=1 OT_WIREPIPE=0
W=/srv/opentallas-scratch2/claude/PAIR-ELASTIC; S=$W/src_pe; P=physical/die_plan/qwen_kvsys/plan_of_record
M=/srv/opentallas-scratch2/claude/KV-DIEPLAN/merge5; T=$M/rtdev; tag=${1:?tag}; O=$W/$tag; test ! -e $O
exec python3 -I -B $T/tools/die_plan/row_gate.py gate --local --cow --no-pair-regen --die qwen_kvsys --src $S \
  --base $P/plan_row_REFLOOR-KV.json --asbuilt $P/asbuilt_C3_ROW6.json \
  --row "script:$M/rows/rows_kv_hgstrip.py::{in} {out} {report} --asbuilt $P/asbuilt_C3_ROW6.json" \
  --row "script:$T/tools/die_plan/rows_start_settle.py::{in} {out} {report} --asbuilt $P/asbuilt_C3_ROW6.json" \
  --row "script:$W/rows_pair_elastic.py::{in} {out} {report} --asbuilt $P/asbuilt_C3_ROW6.json" \
  --out $O --types kv3_sys_c --rt $T --lane PAIR-ELASTIC \
  --plan-name plan_row_PAIR-ELASTIC.json --mem 120 --bind-mem 84 --env OT_WIREPIPE=0 --env OT_RST_COPIES_MAX=64 \
  --env OT_KVS_TOOLS=$T/tools/die_plan --env KV_HGSTRIP_W=112.32 --env KV_HGSTRIP_WW=112.32 --env KV_HGSTRIP_WE=103.68 \
  --env "OT_BIND_YOSYS=$HOME/.local/opentallas-tools/yosys-0.68/bin/yosys" --env "OT_SIGNED_VIEW_SHA=$S/$P/signed_view_sha_kv.json"
