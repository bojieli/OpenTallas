#!/bin/bash
# KV-BOOT-R5F 12-03: R5f boot image at the one period 293439, mixed PC group-bus depth handled per group.
# Compiler = image-of-record overlay of results/rtl/kv_img_mu833_1203_onet + per-group pads; bind + plan = live R5f.
set -eu
S2=/srv/opentallas-scratch2/claude; D=$S2/KV-BOOT-R5F; R=$D/root; q=physical/die_plan/qwen_kvsys
B=$S2/KV-PUB-R5/combF/gateF/bind
PLAN=$S2/kv-int-r4/c2/gate_lockup_1130/kv_r5f_pub_1203/$q/plan_of_record/plan_row_KV-PUB-R5-F.json
sha256sum $PLAN | grep -q ^11ede0580d2c
[ -d $R ] || { cp -a $S2/KV-PERIOD/work/root $R; python3 $D/patch.py $R/tools/qwen_kv_die/kv_static_programme.py; }
export OT_KV_PLAN_JSON=$PLAN OT_KV_CORE_SPLITS=/srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_c3_pub_current_1201/physical/die_plan/qwen_kvsys/plan_of_record/asbuilt_a5t9_g6_static_io_pc_pv_1126_ace5b3.json OT_KV_MU_FRAME_F=5 OT_KV_MU_LINK_WINDOWS=1
export CST=7,7,7,8,8,8 OT_KV_HEAD_PREP_EDGES=21 OT_KV_CAL_OFS=-8 OT_KV_COMPUTE_RECORD_TXD=18
export PYTHONDONTWRITEBYTECODE=1 PATH=$HOME/.local/opentallas-tools/bin:$PATH
cd $R
echo "--- pad need of the R5f bind"
bash $q/boot_v36/run_mu833.sh $B $D/img_need 2>&1 | tail -6
NEED=$(python3 -c "import json;print(json.load(open('$D/img_need/service_pad.json'))['pad'])"); echo NEED $NEED
OT_KV_ATTN_SERVICE_PAD=$NEED bash $q/boot_v36/run_mu833.sh $B $D/img 2>&1 | tail -6
diff $D/img/img_bnd/d2d_cal_image.svh $S2/KV-PERIOD/B/rtl/qwen_sys/d2d_static_20261015/d2d_cal_image_qc_pair.svh && echo PAIR-IMAGE-IDENTICAL || echo PAIR-IMAGE-DIFFERS
cat $D/img/RECIPE
echo BUILD-DONE
