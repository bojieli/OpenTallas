#!/bin/bash
set -eu
p=$PWD/reference/results/rtl/kv_img_mu833_1203_onet
for d in B0F0 B4F0 B0F3 B4F3; do
    mkdir "$d/against_current_pair"
    ln -s "$p/price.json" "$p/link" "$p/kv_dcal.profile.json" "$d/against_current_pair/"
    ln -s ../image/img_bnd/d2d_cal_image.svh "$d/against_current_pair/d2d_cal_image.svh"
    rc=0
    python3 "$PWD/reference/tools/qwen_static_schedule/xdie_period_check.py" \
        --record "$PWD/$d/against_current_pair" --compute-image "$PWD/reference/rtl/qwen_sys/d2d_static_20261015/d2d_cal_image_qc_pair.svh" \
        --json "$PWD/$d/pair_check.json" > "$d/pair_check.log" || rc=$?
    echo "$d exit=$rc: $(tail -1 "$d/pair_check.log")"
done
