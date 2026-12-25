#!/bin/bash
# clk_rebal_ffredo.sh [PAR] -- census redo in the SIGN-OFF FRAME for every census/<type>/ with a dump: FF-only re-dump with OT_VCLK_FF from the kit config,
# the kit's core_taps_ff.sdc overlay and the boundary-hold overlay (input min -40 / output min 0), TT dump reused; result in census/<type>_sf/.
T=/srv/opentallas-scratch2/claude/CLK-REBAL; H=$(hostname -s)
one() {
  d=$1; t=$(basename $d); O=$T/census/${t}_sf; . $d/spec 2>/dev/null || return
  K0=$K; vf=$(sed -n 's/^export OT_VCLK_FF = //p' $K0/config.mk | head -1); vt=$(sed -n 's/^export OT_VCLK_TT = //p' $K0/config.mk | head -1)
  [ -f $d/pairs_TT_max.tsv ] || return
  [ -n "$vf" ] || { echo "$t NO-OT_VCLK_FF"; return; }
  mkdir -p $O; cp $d/pairs_TT_max.tsv $d/sinks_TT.tsv $O/ 2>/dev/null
  ov=; [ -f $K0/core_taps_ff.sdc ] && ov=core_taps_ff.sdc
  { sed '/^OUT=/d;/^CR_/d' $d/spec; echo OUT=$O; echo CR_SMAX_S=300; echo CR_SMAX_H=300; echo CR_VCLK_TT=$vt; echo CR_VCLK_FF=$vf; echo CR_ONLY=FF; echo CR_OVERLAY=$ov; } > $O/spec
  ot-run --mem 32 --threads 4 --hosts $H --dir $T -- bash $T/tool/clk_rebal_run.sh $O/spec > $O/otrun.log 2>&1
  [ -s $O/pairs_FF_min.tsv ] && python3 -I $T/tool/clk_rebal.py census $O > $O/census.tsv 2> $O/census.err
  echo "$t vclk_ff=$vf overlay=${ov:-none} $(head -c 300 $O/census.tsv 2>/dev/null)"
}
export -f one; export T H
ls -d $T/census/*/ | sed 's#/$##' | grep -v '_sf$' | xargs -P ${1:-3} -I{} bash -c 'one {}'
