#!/bin/bash
set -euo pipefail
W=$PWD
D=$W/coherent3
I=$W/B0F3/image
export PYTHONDONTWRITEBYTECODE=1
mkdir -p "$D"
cd "$W/root"
script=/srv/opentallas-scratch2/claude/KV-BOOT-R5F/token_gate_local.sh
sed "s@H=/srv/opentallas-scratch2/claude/KV-PERIOD/B/results@H=$W/reference/results@;s@R=/srv/opentallas-scratch2/claude/KV-BOOT-R5F/root;@R=$PWD;@" "$script" > "$D/token_gate.sh"
bash "$D/token_gate.sh" "$I" "$D/gate" > "$D/gate.log" 2>&1 &
gatepid=$!
set -a
. "$I/compile.env"
set +a
export D2D_K_STAGES=95,95,93,93,93,77,77 D2D_HOST_STAGES=158 D2D_EMB_STAGES=152 D2D_DIE_STAGES=7,7,7,8,8,8/95,95,93,93,93,77,77 D2D_CAL_OFS=-8 D2D_MU=1 D2D_EMB_WINDOW=1627 D2D_ROPE=1 D2D_HEAD_PREPARE_EDGES=21 D2D_ATTN_SERVICE_PAD=$OT_KV_ATTN_SERVICE_PAD D2D_ATTN_TX_SHIFT=1 D2D_STATUS_DELAY=213 D2D_COMPUTE_RECORD_TXD=18 D2D_PERIOD_ALIGN=1 D2D_TOKEN_PERIOD=$OT_KV_TOKEN_PERIOD
bash tools/qwen_split/d2d_cal_image_production.sh "$D/compute" > "$D/compute.log" 2>&1
cmp "$I/img_bnd/d2d_cal_image.svh" "$D/compute/d2d_cal_image.svh"
python3 tools/mem_compiler/kv_dcal_profile.py --sv "$I/img_bnd/d2d_cal_image.svh" --out "$D/kvrom"
wait "$gatepid"
mkdir "$D/record"
ln -s "$I/img_bnd/d2d_cal_image.svh" "$D/gate/link" "$D/gate/link/image/price.json" "$D/kvrom/kv_dcal.profile.json" "$D/record/"
python3 "$W/reference/tools/qwen_static_schedule/xdie_period_check.py" --record "$D/record" --compute-image "$D/compute/d2d_cal_image.svh" --json "$D/check.json"
sha256sum "$D/compute/d2d_cal_image.svh" "$I/img_bnd/d2d_cal_image.svh" "$D/kvrom/"* "$D/gate/link/dv/"* > "$D/sha256"
