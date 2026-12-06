#!/bin/bash
# P-N59-LAND-CONST-DRIFT (QC-R3-N59 11-29): reproducible recipe of rtl/qwen_sys/d2d_static_20261015/d2d_cal_image_qc_pair.svh
# (12-03 one-period image; the 11-29 image was sha256 14faef2260a2...), the pair image both QC and KV dies bind.  Run from the repo root: qc_pair_image_gen.sh OUTDIR.
# Verified byte-identical to main's file on 11-29 (needs results/rtl/qwen_layer_tput_1018 + results/arch in the checkout).
set -eu
export D2D_DIE_STAGES=7,7,7,8,8,8/97,97,95,95,95,77,77   # bound seam (qc_bind_consumer_ages d2d_seam_c) / KV stages
export D2D_MU=1 D2D_ROPE=1 D2D_EMB_WINDOW=1627 D2D_HEAD_PREPARE_EDGES=21 D2D_HOST_STAGES=161 D2D_EMB_STAGES=155
export D2D_PHY_EDGES=6   # PAIR-FDI 12-05: link PHY hop = PHY LAT 5 + the FDI stations of the bound pair (tools/diecomp/pair_link_latency.py)
export D2D_CAL_OFS=-7 D2D_ATTN_TX_SHIFT=1 D2D_STATUS_DELAY=213 D2D_COMPUTE_RECORD_TXD=18 D2D_ATTN_SERVICE_PAD=161
# KV-PERIOD 12-03: ONE token period = the frame T.  KV-PERIOD 12-05 co-bind: seams of the KV replan; link phy 6 / CAL_OFS -10 / pad 164 of results/rtl/kv_pair_m2_fdi_1205; KV-PAIR 12-06: package 0 edges -> CAL_OFS -7 / pad 161 (results/rtl/kv_pair_pkgcand_1206/ofs_7)
export D2D_TOKEN_PERIOD=293439 D2D_PERIOD_ALIGN=1
bash tools/qwen_split/d2d_cal_image_production.sh "$1"
cmp "$1/d2d_cal_image.svh" rtl/qwen_sys/d2d_static_20261015/d2d_cal_image_qc_pair.svh && echo "PAIR IMAGE IDENTICAL TO MAIN"
