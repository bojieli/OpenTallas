#!/bin/bash
# run_eq.sh <outdir> [BEFORE_REF]   (cwd = repo root)   S81-DSDV-OUTLINE 12-17 (PR #152 follow-up F5 / F6)
# Default-form identity proof, BEFORE_REF vs the working tree, of the two modules the XOUT relay change touched:
#   ring stop  ot_s81sl_rstopt_xo   (XOUT = 0)     expected: every $equiv cell proven
#   x streamer ot_s81sl_xs4         (XOUT = 0)     expected: every $equiv cell proven
# and their NEGATIVE CONTROLS (the after side built with the bare define XOUT1: the relay stage is real logic, so the comparison must NOT be
# proven; a control that comes out PROVEN fails this script, so a vacuous proof cannot pass).
# BEFORE_REF is a git ref (default: the commit before the XOUT squash on main, 6ce99f7f130^) or dir:PATH holding the two before files.
# The working tree is the after side.
# Method: read both sides, hierarchy, proc, drop keep_hierarchy, flatten, memory_map, opt, async2sync, equiv_make, equiv_simple -seq 3,
# equiv_induct -seq 3, equiv_status -assert.  The three hard memory macros of ot_s81sl_xs4 are replaced on BOTH sides by the
# combinational stand-ins of gen_stubs.py. The XOR abstraction can mask input permutations.
# It does not prove macro behavior, timing, or equivalence with XOUT enabled.
# REQUIRES yosys >= 0.68 (yosys 0.9 cannot parse the 3'(push) casts in ot_s81_pq_calendar_reader.sv); $YOSYS overrides the binary.
# Runtime: about 10 min (ring stop) and 20 min (xs4) per run, jobs run in parallel.  Exit 0 = every expected verdict.
set -eu; O=$(realpath -m "${1:?outdir}"); REF=${2:-6ce99f7f130^}
# Never accept a stale source copy or a stale control log after an interrupted run.
mkdir -p "$O"
mkdir "$O/.eq-run" || { echo "REFUSE: use a fresh output directory"; exit 3; }
for old in "$O"/{lib,stubs,before,after,rstop.*,rstop_ctl.*,xs4.*,xs4_ctl.*}; do
  if [[ -e "$old" || -L "$old" ]]; then echo "REFUSE: stale proof artifact $old"; exit 3; fi
done
Y=${YOSYS:-}; [ -x "$Y" ] || Y=~/.local/opentallas-tools/yosys-0.68/bin/yosys; [ -x "$Y" ] || Y=$(command -v yosys || true)
[[ -x "$Y" ]] || { echo "REFUSE: yosys not found"; exit 2; }
Y=$(realpath "$Y")
ver=$("$Y" -V 2>&1 | head -1); echo "yosys: $ver"
vn=$(echo "$ver" | sed -n 's/^Yosys \([0-9]*\)\.\([0-9]*\).*/\1 \2/p'); set -- $vn
[ -n "${1:-}" ] && { [ "$1" -gt 0 ] || [ "$2" -ge 68 ]; } || { echo "REFUSE: yosys >= 0.68 required (got: $ver)"; exit 2; }
S=rtl/dsrom_sys/s81_dv/slice; HERE=$(dirname "$0"); mkdir -p "$O"/{lib,stubs,before,after}
cp rtl/lib/ot_rst_relay.sv rtl/v41rom/ot_v41_kreg.sv rtl/common/ot_prefix.sv rtl/dsrom_sys/s81_static_control/ot_s81_pq_calendar_reader.sv \
   rtl/dsrom_sys/s81_ph/pq/ot_s81_pq_stream_rom4_sel.sv $S/ot_s81sl_xs_ctl.sv "$O/lib/"
python3 -I "$HERE/gen_stubs.py" physical/asap7_memory_macros_v2 "$O/stubs" || exit 3
for f in ot_s81sl_xs4.sv ot_s81sl_rstopt_xo.sv; do
  case "$REF" in
    dir:*) cp "${REF#dir:}/$f" "$O/before/$f" || { echo "REFUSE: cannot read ${REF#dir:}/$f"; exit 3; };;
    *) git show "$REF:$S/$f" > "$O/before/$f" || { echo "REFUSE: cannot read $REF:$S/$f"; exit 3; };;
  esac
  cp "$S/$f" "$O/after/$f"
done
STUBS="stubs/ot_rom_4096x72_m8.v stubs/ot_sram_1r1w_128x256_m1_r2c2.v stubs/ot_sram_1r1w2c_128x64_m1.v"
gen() { # name top "files before" "files after" "after defines"
  local n=$1 t=$2 fb=$3 fa=$4 da=$5
  cat > "$O/$n.ys" <<EOF
read_verilog -sv -DSYNTHESIS -DOT_S81SL_XS4_RHOP=0 -DOT_S81SL_XS4_PHOP=0 $fb
hierarchy -top $t
proc; setattr -mod -unset keep_hierarchy; flatten; memory; memory_map; opt -full; opt_clean -purge; async2sync; opt_clean -purge
rename $t gold
design -stash g
read_verilog -sv -DSYNTHESIS -DOT_S81SL_XS4_RHOP=0 -DOT_S81SL_XS4_PHOP=0 $da $fa
hierarchy -top $t
proc; setattr -mod -unset keep_hierarchy; flatten; memory; memory_map; opt -full; opt_clean -purge; async2sync; opt_clean -purge
rename $t gate
design -stash a
design -copy-from g -as gold gold
design -copy-from a -as gate gate
equiv_make gold gate eq
hierarchy -top eq
equiv_simple -seq 3
equiv_induct -seq 3
tee -o $n.status equiv_status
equiv_status -assert
EOF
}
RS_B="lib/ot_rst_relay.sv before/ot_s81sl_rstopt_xo.sv"; RS_A="lib/ot_rst_relay.sv after/ot_s81sl_rstopt_xo.sv"
XS_L="lib/ot_rst_relay.sv lib/ot_v41_kreg.sv lib/ot_prefix.sv lib/ot_s81_pq_calendar_reader.sv lib/ot_s81_pq_stream_rom4_sel.sv lib/ot_s81sl_xs_ctl.sv"
XS_B="$STUBS $XS_L before/ot_s81sl_xs4.sv"; XS_A="$STUBS $XS_L after/ot_s81sl_xs4.sv"
gen rstop     ot_s81sl_rstopt_xo "$RS_B" "$RS_A" ""
gen rstop_ctl ot_s81sl_rstopt_xo "$RS_B" "$RS_A" "-DOT_S81SL_RSTOP_XOUT1"
gen xs4       ot_s81sl_xs4       "$XS_B" "$XS_A" ""
gen xs4_ctl   ot_s81sl_xs4       "$XS_B" "$XS_A" "-DOT_S81SL_XS4_XOUT1"
cd "$O"
for n in rstop rstop_ctl xs4 xs4_ctl; do ( rc=0; "$Y" -q -l $n.log $n.ys > $n.out 2>&1 || rc=$?; echo "$rc" > $n.rc ) & done
wait
bad=0
for n in rstop xs4; do
  rc=$(cat $n.rc); p=$(sed -n 's/.*Of those cells \([0-9]*\) are proven and \([0-9]*\) are unproven.*/proven=\1 unproven=\2/p' $n.status 2>/dev/null || true)
  if [ "$rc" = 0 ] && [[ "$p" =~ ^proven=[1-9][0-9]*" unproven=0"$ ]] && grep -q "Equivalence successfully proven" $n.status 2>/dev/null; then echo "$n: PROVEN ($p)  (expected PROVEN)"
  else echo "$n: NOT PROVEN rc=$rc ($p)  (expected PROVEN)"; bad=1; fi
done
for n in rstop_ctl xs4_ctl; do
  rc=$(cat "$n.rc")
  # The pre-assert status and the fatal assertion must report the same nonzero count.
  u=$(sed -n 's/^  Of those cells [0-9][0-9]* are proven and \([1-9][0-9]*\) are unproven\.$/\1/p' "$n.status" 2>/dev/null || true)
  if [ "$rc" = 0 ] || grep -q "Equivalence successfully proven" $n.status 2>/dev/null; then echo "$n: PROVEN  (negative control must be UNPROVEN) -> FAIL"; bad=1
  elif [ "$rc" = 1 ] && [[ "$u" =~ ^[1-9][0-9]*$ ]] &&
       grep -Fxq "ERROR: Found $u unproven \$equiv cells in 'equiv_status -assert'." "$n.out"; then echo "$n: UNPROVEN ($u unproven cells)  (expected UNPROVEN)"
  else echo "$n: yosys rc=$rc without an unproven-cell count: the control did not run to the verdict -> FAIL"; bad=1; fi
done
[ $bad = 0 ] && echo "YOSYS_EQ_GATE PASS" || echo "YOSYS_EQ_GATE FAIL"
exit $bad
