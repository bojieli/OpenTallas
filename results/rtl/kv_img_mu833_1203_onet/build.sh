#!/bin/bash
# KV-PERIOD 12-03: KV boot image + pair image at ONE token period, on the profile of the pair image both dies bind
# (tools/qwen_split/qc_pair_image_gen.sh: compute seam 7,7,7,8,8,8, HEAD_PREP 21, CAL_OFS -8, COMPUTE_RECORD_TXD 18, pad 150).
# Same sealed source tree, bind and compiler overlay as results/rtl/kv_img_mu833_1203_f5link/build.sh.
set -eu
S2=/srv/opentallas-scratch2/claude; w=$S2/KV-PERIOD/work; W=$S2/KV-PERIOD/B; src=$S2/kv-int-r4/c2/gate_lockup_1130/kv_c3_pub_current_1201
R=$w/root; q=physical/die_plan/qwen_kvsys
[ -d $R ] || { echo "run build_repro.sh first"; exit 2; }
for f in d2d_link_calendar.py d2d_cal_image_production.sh qc_pair_image_gen.sh d2d_cal_seq_image.py; do rm -f $R/tools/qwen_split/$f; cp $W/tools/qwen_split/$f $R/tools/qwen_split/$f; done
grep -q ONE-PERIOD $R/$q/boot_v36/run_mu833.sh || python3 $S2/KV-PERIOD/edit_run.py $R/$q/boot_v36/run_mu833.sh
export OT_KV_CORE_SPLITS=$src/$q/plan_of_record/asbuilt_a5t9_g6_static_io_pc_pv_1126_ace5b3.json OT_KV_MU_FRAME_F=5
export PYTHONDONTWRITEBYTECODE=1 PATH=$HOME/.local/opentallas-tools/bin:$PATH
cd $R
echo "--- bound pair image recipe on this tree"
bash tools/qwen_split/qc_pair_image_gen.sh $w/qcpair_chk | tail -2
export CST=7,7,7,8,8,8 OT_KV_HEAD_PREP_EDGES=21 OT_KV_CAL_OFS=-8 OT_KV_COMPUTE_RECORD_TXD=18 OT_KV_MU_LINK_WINDOWS=1
echo "--- pad need of this bind on the bound profile"
( unset OT_KV_ATTN_SERVICE_PAD; bash $q/boot_v36/run_mu833.sh $w/bind $w/img_need ) 2>&1 | tail -4
NEED=$(python3 -c "import json;print(json.load(open('$w/img_need/service_pad.json'))['pad'])"); echo "NEED $NEED"
PAD=$NEED; echo "pad $PAD (the bound image has 150)"
echo "--- image at one period, pad of this bind"
OT_KV_ATTN_SERVICE_PAD=$PAD bash $q/boot_v36/run_mu833.sh $w/bind $w/img_oneT 2>&1 | tail -4
diff $w/img_oneT/img_bnd/d2d_cal_image.svh $W/rtl/qwen_sys/d2d_static_20261015/d2d_cal_image_qc_pair.svh | cut -c1-200 || true
python3 -c "
import json
for d in ('img_need','img_oneT'):
    r=json.load(open('$w/'+d+'/cmp_mu833/report.json')); print(d, r['mu_frame'].get('T'), r['mu_frame'].get('H'), r['link']['token_period'], r['link'].get('token_period_unpadded'), r['status'])
"
echo BUILD-ONET-DONE
