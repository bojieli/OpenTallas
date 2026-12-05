#!/bin/bash
# TOOL-ECO 2026-11-29: run eco2_session.tcl on a routed kit in the ORFS image (heavy: through ot-run).
#   eco2_run.sh KIT OUT [THREADS] [MEM_GB]
# KIT = routed kit dir (config.mk, run/results/asap7/<nick>/base/6_final.{odb,spef}, signoff/tt/sdcdir/golden.sdc)
# OUT = new dir; gets eco2.log, 5_2_route.odb, eco_changes.jsonl, eco2_result.json, clk_freeze_{pre,nets}.
# Libraries: the kit's own ORFS make TC_LIB_FILES / BC_LIB_FILES (the sign-off lists).  OT_ECO2_VT=lvt|lvt+slvt adds the
# same lists with RVT -> LVT (and SLVT) plus the matching cell LEFs.  Other OT_ECO2_* knobs pass through (eco2_session.tcl).
set -uo pipefail
KIT=$(cd "$1" && pwd -P); OUT=$2; TH=${3:-8}; MEM=${4:-48}
HERE=$(cd "$(dirname "$0")" && pwd)
# P-ECO-IMAGE-NOT-KIT-IMAGE 11-29 (COORD): OpenROAD runs in the image the kit's ORFS main run used, the run_kit.sh GIMAGE pick:
# env OT_KIT_ORFS_IMAGE or K/orfs_image (TOOL-ORPATCH image), else a GRT transition mode (env OT_GRT_TRANSITION_MODE or
# K/grt_transition_mode) -> OT_GRT_IMAGE or the grtoff image, else the stock image.  OT_ECO_IMAGE (eco_loop.py / eco2.py
# pass their eco_loop.kit_image pick) wins.  A DB written by a patched OpenROAD is never re-opened by the stock one.
kit_image() {
  local i=${OT_KIT_ORFS_IMAGE:-$(head -1 "$1/orfs_image" 2>/dev/null)} m=${OT_GRT_TRANSITION_MODE:-$(head -1 "$1/grt_transition_mode" 2>/dev/null)}
  if [ -n "$i" ]; then echo "$i"; elif [ -n "$m" ]; then echo "${OT_GRT_IMAGE:-opentallas/orfs:asap7lock-grtoff}"
  else echo "${OT_ORFS_IMAGE:-openroad/orfs:asap7lock}"; fi
}
IMAGE=${OT_ECO_IMAGE:-$(kit_image "$KIT")}
# TOOL-DRT0255 (patch 80): opt-in OT_ECO2_DRT_TOP_WRONGWAY=1 = this session runs in image ot6 (also over OT_ECO_IMAGE; override
# OT_ECO2_DRT_IMAGE) with OT_DRT_TOP_WRONGWAY=1; unset = the kit image, and a kit whose config.mk exports the knob keeps it.  DRT-9180
# in eco2.log is the witness.
[ "${OT_ECO2_DRT_TOP_WRONGWAY:-}" != 1 ] || IMAGE=${OT_ECO2_DRT_IMAGE:-openroad/orfs:asap7lock-ot6}
# ot7 includes the ot6 top-layer patch. Only the ECO routing session needs the new engine.
if [ "${OT_ECO2_PRESERVE_FIXED:-}" = 1 ]; then
  IMAGE=${OT_ECO2_DRT_IMAGE:-openroad/orfs:asap7lock-ot7}
fi
DK=docker; docker ps >/dev/null 2>&1 || DK="sudo docker"
B=$(ls -d $KIT/run/results/asap7/*/base | head -1)
SEED=${OT_ECO2_SEED:-6_final.odb}; SPEF=${OT_ECO2_SPEF_NAME:-6_final.spef}
SDCD=$KIT/signoff/tt/sdcdir; [ -f $SDCD/golden.sdc ] || SDCD=
test -f $B/$SEED -a -f $B/$SPEF || { echo "eco2_run: $B lacks $SEED / $SPEF"; exit 2; }
mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd -P); LOG=${OT_ECO2_LOG:-$OUT/eco2.log}
TOOLS=${OT_ECO2_TOOLDIR:-$OUT/eco2_tools}; mkdir -p $TOOLS; TOOLS=$(cd $TOOLS && pwd -P)
[ "$HERE" = "$TOOLS" ] || cp --remove-destination $HERE/eco2_session.tcl $HERE/eco_changes.tcl $TOOLS/
[ -f $HERE/../seam_tip_final.tcl ] && cp --remove-destination $HERE/../seam_tip_final.tcl $TOOLS/
CF=${OT_ECO2_CLK_FREEZE:-$HERE/../clk_freeze.tcl}; cp --remove-destination $CF $TOOLS/clk_freeze.tcl
PGCON=$HERE/pg_connect.tcl; [ -f $PGCON ] || PGCON=$HERE/../pg_connect.tcl
[ "$PGCON" -ef $TOOLS/pg_connect.tcl ] || cp --remove-destination $PGCON $TOOLS/pg_connect.tcl
SDCM=; SDCF=/base/4_cts.sdc
# the kit sign-off's own per-corner sessions (constraint blocks) + SDC dirs
SOM=(); for c in tt ff; do C=$(echo $c | tr a-z A-Z)
  if [ -f $KIT/signoff/$c/session.tcl ] && [ -d $KIT/signoff/$c/sdcdir ]; then
    SOM+=(-v $KIT/signoff/$c:/so_$c:ro -e OT_ECO2_SO_$C=/so_$c/session.tcl -e OT_ECO2_SO_${C}_SDC=/so_$c/sdcdir); fi; done
NCM=; [ -d $KIT/nomcap ] && [ "${OT_NOMCAP:-1}" != 0 ] && NCM="-v $KIT/nomcap:/nomcap:ro"
if [ -n "$SDCD" ]; then SDCM="-v $SDCD:/sdc:ro"; SDCF=/sdc/golden.sdc; fi
envs=(); for v in $(env | sed -n 's/^\(OT_ECO2_[A-Z_]*\)=.*/\1/p'); do envs+=(-e "$v=${!v}"); done
if [ "${OT_ECO2_PRESERVE_FIXED:-}" = 1 ]; then envs+=(-e OT_DRT_PRESERVE_FIXED=1); fi
$DK run --rm --name eco2-$(basename $OUT | cut -c1-40)-$$ --cpus=$TH --memory=${MEM}g --memory-swap=${MEM}g -u $(id -u):$(id -g) \
  -v $KIT:/work:ro -v $B:/base:ro $SDCM $NCM "${SOM[@]}" -v $OUT:/out -v $TOOLS:/tools:ro "${envs[@]}" \
  -e OT_ECO2_ODB=/base/$SEED -e OT_ECO2_SPEF=/base/$SPEF -e OT_ECO2_SDC=$SDCF -e OT_ECO2_OUT=/out -e OT_ECO2_TOOLS=/tools -e OT_ECO2_THREADS=$TH \
  $IMAGE bash -lc '
  source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
  pv() { make --no-print-directory -s -C /OpenROAD-flow-scripts/flow DESIGN_CONFIG=/work/config.mk print-$1 2>/dev/null | sed -n "s/^$1 *[:=] *//p" | tail -n 1; }
  export OT_ECO2_TT_LIBS="$(pv TC_LIB_FILES)" OT_ECO2_FF_LIBS="$(pv BC_LIB_FILES)" OT_ECO2_SETRC="$(pv SET_RC_TCL)"
  # the RCX rules the kit finish extracts with (in-session re-extraction after the incremental route)
  export OT_ECO2_RCX_RULES="$(pv RCX_RULES)"
  # the kit routing setup ORFS global_route.tcl / detail_route.tcl apply (layer range, FastRoute adjustments, DRT args)
  export OT_ECO2_FASTROUTE_TCL="$(pv FASTROUTE_TCL)" OT_ECO2_MIN_LAYER="$(pv MIN_ROUTING_LAYER)" OT_ECO2_MAX_LAYER="$(pv MAX_ROUTING_LAYER)"
  # the variables a platform FASTROUTE_TCL reads (asap7: layer range, clock layer floor, adjustment)
  export MIN_ROUTING_LAYER="$OT_ECO2_MIN_LAYER" MAX_ROUTING_LAYER="$OT_ECO2_MAX_LAYER" MIN_CLK_ROUTING_LAYER="$(pv MIN_CLK_ROUTING_LAYER)" \
    ROUTING_LAYER_ADJUSTMENT="$(pv ROUTING_LAYER_ADJUSTMENT)"
  [ -n "$MIN_CLK_ROUTING_LAYER" ] || MIN_CLK_ROUTING_LAYER=$MIN_ROUTING_LAYER
  da=; v=$(pv VIA_IN_PIN_MIN_LAYER); [ -n "$v" ] && da="$da -via_in_pin_bottom_layer $v"
  v=$(pv VIA_IN_PIN_MAX_LAYER); [ -n "$v" ] && da="$da -via_in_pin_top_layer $v"
  v=$(pv dbProcessNode); [ -n "$v" ] && da="$da -db_process_node $v"
  export OT_ECO2_DRT_ARGS="$da"
  ww=${OT_ECO2_DRT_TOP_WRONGWAY:-$(pv OT_DRT_TOP_WRONGWAY)}; if [ "$ww" = 1 ]; then export OT_DRT_TOP_WRONGWAY=1; fi
  test -n "$OT_ECO2_TT_LIBS" -a -n "$OT_ECO2_FF_LIBS" || { echo "OT_ECO2 cannot resolve TC/BC_LIB_FILES from the kit config"; exit 3; }
  # NOMCAP-1118 (as signoff.py ot_lib_nomcap): stock INVBUF/SEQ RVT libs -> the kit nomcap copy of the same base name
  nomcap() { out=; for f in $1; do t=$(basename $f); case $f in /OpenROAD-flow-scripts/*) ;; *) out="$out $f"; continue;; esac
      if [ -d /nomcap ] && echo $t | grep -Eq "^asap7sc7p5t_(INVBUF|SEQ)_RVT_(TT|FF|SS)_nldm_[0-9]+\.lib(\.gz)?$"; then
        c=/nomcap/${t%.gz}.gz; [ -f $c ] || { echo "OT_ECO2 nomcap copy $c missing" >&2; return 1; }; out="$out $c"; else out="$out $f"; fi; done; echo $out; }
  OT_ECO2_TT_LIBS=$(nomcap "$OT_ECO2_TT_LIBS") && OT_ECO2_FF_LIBS=$(nomcap "$OT_ECO2_FF_LIBS") || exit 3
  export OT_ECO2_TT_LIBS OT_ECO2_FF_LIBS
  echo "OT_ECO2 libs TT: $OT_ECO2_TT_LIBS"; echo "OT_ECO2 libs FF: $OT_ECO2_FF_LIBS"
  if [ -n "${OT_ECO2_VT:-}" ]; then
    vts="LVT"; [ "$OT_ECO2_VT" = "lvt+slvt" ] && vts="LVT SLVT"
    tt=; ff=; lefs=; P=/OpenROAD-flow-scripts/flow/platforms/asap7
    # the RVT list may name nomcap copies (INVBUF / SEQ): their VT twins are the platform libraries.  A family left without
    # its VT library makes swapMaster segfault (hd_lep0N_w 11-30: 6 of 10 libraries loaded), so a missing one stops here.
    vtlib() { g=${1/_RVT_/_${2}_}; [ -f $g ] || g=$P/lib/NLDM/$(basename $g); [ -f $g ] || g=${g%.gz}
      [ -f $g ] || { echo "OT_ECO2 no $2 library for $1" >&2; return 1; }; echo $g; }
    for v in $vts; do
      for f in $OT_ECO2_TT_LIBS; do case $f in *_RVT_*) g=$(vtlib $f $v) || exit 3; tt="$tt $g";; esac; done
      for f in $OT_ECO2_FF_LIBS; do case $f in *_RVT_*) g=$(vtlib $f $v) || exit 3; ff="$ff $g";; esac; done
      t=${v%VT}; lefs="$lefs $P/lef/asap7sc7p5t_28_${t}_1x_220121a.lef"
    done
    export OT_ECO2_VT_TT_LIBS="$tt" OT_ECO2_VT_FF_LIBS="$ff" OT_ECO2_VT_LEFS="$lefs"
  fi
  openroad -no_init -exit /tools/eco2_session.tcl' > $LOG 2>&1
rc=$?
echo "OT_ECO2_RC $rc" >> $LOG
grep "^OT_ECO2 .*MEASURE\|^OT_ECO2 .*changes\|^OT_ECO2 .*DRT\|^OT_ECO2_RC\|Error" $LOG | tail -n 20
exit $rc
