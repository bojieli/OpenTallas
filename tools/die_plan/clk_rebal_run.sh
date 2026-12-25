#!/bin/bash
# clk_rebal_run.sh SPECFILE   -- report-only STA dump (TT setup + FF hold) for clk_rebal.py; run through ot-run (heavy).
# env: CR_SMAX_S / CR_SMAX_H (spec; default 300 ps: every near and far side of a pair is listed) CR_K (default 8) CR_VCLK_TT CR_VCLK_FF (ps, signoff-frame virtual clock latency) CR_MEM (default 24)
set -u
# kit-relative names ending .odb/.sdc as arguments make ot-run look for them as inputs: they travel in a spec file instead
# spec (sourced): CR_VCLK_TT= CR_VCLK_FF= (signoff-frame vclk latency, ps) K=<kit dir> DB=<odb rel to K> OUT=<out dir> [SDC=<sdc rel>] [SPEF=<spef rel>] [SPEF_TT=<spef rel> SPEF_FF=<spef rel>] [NOMCAP=<dir of r708 nominal-cap libs>]
. "$1"; CR_VCLK_TT=${CR_VCLK_TT:-}; CR_OVERLAY=${CR_OVERLAY:-}; CR_ONLY=${CR_ONLY:-}; CR_OUTMIN=${CR_OUTMIN:-}; CR_VCLK_FF=${CR_VCLK_FF:-}; K=$(cd "$K" && pwd); SDC=${SDC:-}; SPEF=${SPEF:-}; NOMCAP=${NOMCAP:-}
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd)
[ -n "$SDC" ] || SDC=$(echo "$DB" | sed 's/\.odb$/.sdc/')
IMG=${OT_ORFS_IMAGE:-openroad/orfs:asap7lock}
run() { # corner mode smax vclk
  local parasitics
  case "$1" in
    TT) parasitics=${SPEF_TT:-$SPEF} ;;
    FF) parasitics=${SPEF_FF:-$SPEF} ;;
  esac
  docker run --rm --memory="${CR_MEM:-24}g" -u "$(id -u):$(id -g)" -e HOME=/tmp -v "$K":/work:ro -v "$OUT":/out -v "$HERE":/crtool:ro ${NOMCAP:+-v $NOMCAP:/nomcap:ro -e OT_NOMCAP_DIR=/nomcap} \
    -e CR_CORNER=$1 -e CR_MODE=$2 -e CR_SMAX=$3 -e CR_K=${CR_K:-8} -e CR_VCLK=$4 -e CR_OUTMIN=$CR_OUTMIN -e CR_REPO=/crtool -e "CR_OVERLAY=${CR_OVERLAY:+/work/$CR_OVERLAY}" -e CR_OUT=/out \
    -e CR_DB=/work/$DB -e CR_SDC=/work/$SDC -e "CR_SPEF=${parasitics:+/work/$parasitics}" -w /OpenROAD-flow-scripts/flow "$IMG" \
    /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -exit /crtool/clk_rebal_dump.tcl > "$OUT/dump_$1_$2.log" 2>&1
  echo "rc $? $1 $2"; grep -E "OT_CR_|rror" "$OUT/dump_$1_$2.log" | head -5
}
[ -z "$CR_ONLY" ] || [ "$CR_ONLY" = TT ] && run TT max "$CR_SMAX_S" "${CR_VCLK_TT:-}" &
{ [ -z "$CR_ONLY" ] || [ "$CR_ONLY" = FF ]; } && run FF min "$CR_SMAX_H" "${CR_VCLK_FF:-}" &
wait
