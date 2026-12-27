#!/bin/bash
# run_lanes_eq.sh <outdir>   (cwd = repo root)   RTL-RSTOP4 12-27
# Sequential equivalence, monolithic ring stop (default) vs the 4-lane form (bare define OT_S81SL_RSTOP_LANES4), full W = 1104,
# of ot_s81sl_rstopt and ot_s81sl_rstopt_xo, at the default parameters, at XMID1 and (xo only) at XOUT1.
# Method (as run_eq.sh): proc, drop keep / keep_hierarchy, flatten, opt, async2sync, equiv_make, equiv_simple, equiv_induct,
# equiv_status -assert.  Register duplication mapping: the per-lane copies of the fragment / assembly state and of the V header
# that opt_merge cannot merge (they feed themselves) are tied to their masters with equiv_add, so each pair is itself a proof
# obligation, not an assumption about reachable states.
# Negative control: the same comparison with OT_S81SL_RSTOP_MUT_LANE2 (one lane's forward select broken) must be UNPROVEN.
# Not proven here: timing, and behaviour from a power-up state outside equiv_induct's induction (same caveat as any k-induction
# with $equiv cells).  Needs yosys >= 0.68 ($YOSYS overrides).  Exit 0 = every expected verdict.
set -eu; O=$(realpath -m "${1:?outdir}"); mkdir -p "$O"; R=$PWD; S=$R/rtl/dsrom_sys/s81_dv/slice
Y=${YOSYS:-}; [ -x "$Y" ] || Y=~/.local/opentallas-tools/yosys-0.68/bin/yosys; [ -x "$Y" ] || Y=$(command -v yosys || true)
[[ -x "$Y" ]] || { echo "REFUSE: yosys not found"; exit 2; }
"$Y" -V
L="-DOT_S81SL_RSTOP_LANES4"
gen() { # name top common-defines gate-defines
  local n=$1 t=$2 c=$3 g=$4
  {
    for side in "gold|" "gate|$L $g"; do
      cat <<EOS
design -reset
read_verilog -sv -DSYNTHESIS $c ${side#*|} $R/rtl/lib/ot_rst_relay.sv $S/$t.sv
hierarchy -top $t
proc; setattr -mod -unset keep_hierarchy; setattr -unset keep; setattr -mod -unset keep; flatten; memory; memory_map; opt -full; opt_clean; async2sync; opt_clean
rename $t ${side%|*}
design -stash d_${side%|*}
EOS
    done
    cat <<EOS
design -reset
design -copy-from d_gold -as gold gold
design -copy-from d_gate -as gate gate
equiv_make gold gate eq
hierarchy -top eq
cd eq
EOS
    for k in 0 1 2 3; do
      p="u_ln[$k].u_lane"
      for m in "on_n:on_n" "fr_n:fr_n" "fr_on:fr_on" "xfv_q:xfv_l" "xfs_q:xfs_l"; do echo "equiv_add ${m%:*}_gold $p.${m#*:}_gate"; done
      echo "equiv_add iv_gold[3:0] $p.ivh_gate"
    done
    cat <<EOS
cd ..
equiv_induct -seq 4
equiv_simple -seq 4
tee -o $O/$n.status equiv_status
equiv_status -assert
EOS
  } > "$O/$n.ys"
}
CASES=""
add() { gen "$@"; CASES="$CASES $1"; }
add rstopt_xo      ot_s81sl_rstopt_xo ""                          ""
add ctl_rstopt_xo  ot_s81sl_rstopt_xo ""                          "-DOT_S81SL_RSTOP_MUT_LANE2"
add rstopt         ot_s81sl_rstopt    ""                          ""
add ctl_rstopt     ot_s81sl_rstopt    ""                          "-DOT_S81SL_RSTOP_MUT_LANE2"
add rstopt_xmid    ot_s81sl_rstopt    "-DOT_S81SL_RSTOP_XMID1"    ""
add rstopt_xo_xmid ot_s81sl_rstopt_xo "-DOT_S81SL_RSTOP_XMID1"    ""
add rstopt_xo_xout1 ot_s81sl_rstopt_xo "-DOT_S81SL_RSTOP_XOUT1"   ""
J=${J:-4}
printf '%s\n' $CASES | xargs -P $J -I{} sh -c 'rc=0; "$0" -q -l "$1/{}.log" "$1/{}.ys" > "$1/{}.out" 2>&1 || rc=$?; echo $rc > "$1/{}.rc"' "$Y" "$O"
bad=0
for n in $CASES; do
  rc=$(cat "$O/$n.rc"); s=$(grep -h "Of those cells" "$O/$n.status" 2>/dev/null | sed 's/^ *//' || true)
  case $n in
    ctl_*) if [ "$rc" != 0 ] && grep -q "unproven \$equiv cells" "$O/$n.out"; then echo "$n: UNPROVEN (expected) | $s"
           else echo "$n: rc=$rc (control must be UNPROVEN) -> FAIL | $s"; bad=1; fi;;
    *)     if [ "$rc" = 0 ] && grep -q "Equivalence successfully proven" "$O/$n.status"; then echo "$n: PROVEN (expected) | $s"
           else echo "$n: NOT PROVEN rc=$rc -> FAIL | $s"; bad=1; fi;;
  esac
done
[ $bad = 0 ] && echo "RSTOP_LANES_EQ PASS" || echo "RSTOP_LANES_EQ FAIL"
exit $bad
