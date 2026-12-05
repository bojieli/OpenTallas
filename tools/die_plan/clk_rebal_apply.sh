#!/bin/bash
# clk_rebal_apply.sh SPEC -- apply a leaf-latency plan (TSV) to a CTS odb through ot-run.  spec: K= DB= SDC= PLAN= OUT= [CELL=] [TOL=] [NOMCAP=]; writes $OUT/4_cts_rebal.odb
. "$1"; HERE=$(cd "$(dirname "$0")" && pwd)
docker run --rm --memory=32g -u "$(id -u):$(id -g)" -e HOME=/tmp -v "$K":/work:ro -v "$OUT":/out -v "$HERE":/crtool:ro -v "$PLAN":/plan.tsv:ro ${NOMCAP:+-v $NOMCAP:/nomcap:ro -e OT_NOMCAP_DIR=/nomcap} \
  -e CR_DB=/work/$DB -e CR_SDC=/work/$SDC -e CR_OUTDB=/out/4_cts_rebal.odb -e CR_PLAN=/plan.tsv -e CR_REPO=/crtool -e CR_OUT=/out -e CR_CELL=${CELL:-BUFx4_ASAP7_75t_R} -e CR_TOL=${TOL:-8} \
  -w /OpenROAD-flow-scripts/flow ${OT_ORFS_IMAGE:-openroad/orfs:asap7lock} /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -exit /crtool/clk_rebal_apply.tcl > "$OUT/apply.log" 2>&1
echo "rc $?"; grep -E "OT_CR_APPLY|rror" "$OUT/apply.log" | tail -30
