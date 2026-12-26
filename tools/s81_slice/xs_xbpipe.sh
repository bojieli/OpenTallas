#!/bin/bash
# xs_xbpipe.sh <outdir> <1..6> [mut] (cwd = repo root), lane IQ-LEPW 12-24: ot_s81sl_xs in its XBPIPE = A form against the default form of the
# same file fed A + 2 edges later (tb_s81sl_xs4_equiv.sv, XS_TB_XBPIPE): xw_v / xw_d / fault compared on every edge.
# Cases as xs4_equiv.sh: production L0 / L2 programs in near / far / random ring order, late-beat programs (must fault on the same
# edge), fault-injection classes, in-flight reset with restart.  Those programs never change a parity with beats in flight and never
# issue q and BF heads back to back, so three dense random runs (own controller stand-in, tb_s81sl_xs_ctl_rand.sv) are added; there the
# corner counters XS_COVER must all be nonzero.
# [mut] = xbwd | xbwpar | xbframe | xbra: negative control, at least one legal case must FAIL.  XS_DEF = further defines
# (e.g. "+define+OT_S81SL_XS_GFLOCAL", applied to both sides).  XS_REF / XS_SRC = other source file for the reference / the DUT.
# XB_H = 0..6 (env): RDHOP read-data stages, + H edges.  XB_ERR (env, default 0): the reference waits XB_ERR edges too many
# (wrong cycle count, negative control: every case must FAIL).  bank = swapped source bank.
# Final line XS_XBPIPE_BENCH PASS|FAIL.
set -u; O=$(realpath -m $1); A=${2:?1..6}; H=${XB_H:-0}; MUT=${3:-}; mkdir -p $O; rm -f $O/case_*.log
case $A$H in [1-6][0-6]) ;; *) echo "XBPIPE must be 1..6, XB_H 0..6"; exit 2;; esac
V=verilator; [ -x ~/.local/opentallas-tools/verilator-5.050/bin/verilator ] && V=~/.local/opentallas-tools/verilator-5.050/bin/verilator
$V --version | tee $O/verilator_version.log
D="+define+OT_S81SL_XS_XBPIPE$A +define+XS_TB_XBPIPE=$((A + 2 + H + ${XB_ERR:-0})) ${XS_DEF:-}"; [ $H = 0 ] || D="$D +define+OT_S81SL_XS_RDHOP$H"
case "$MUT" in "") ;; xbwd|xbwpar|xbframe|xbra|bank) D="$D +define+OT_S81SL_XS_MUT_${MUT^^}";; *) echo "unknown mutant $MUT"; exit 2;; esac
S=rtl/dsrom_sys/s81_dv/slice
CAT=results/rtl/dsrom_recovery_20261004/immutable_fullcatalog
MAC="physical/asap7_memory_macros_v2/ot_rom_4096x72_m8/ot_rom_4096x72_m8.v physical/asap7_memory_macros_v2/ot_sram_1r1w_128x256_m1_r2c2/ot_sram_1r1w_128x256_m1_r2c2.v physical/asap7_memory_macros_v2/ot_sram_1r1w2c_128x64_m1/ot_sram_1r1w2c_128x64_m1.v"
# the reference: current main ot_s81sl_xs renamed, mutant defines renamed away
mkdir -p $O/ref
sed -e 's/OT_S81SL_XS_MUT_/OT_S81SL_XS_REFNOMUT_/g' -e 's/OT_S81SL_XS_XBPIPE/OT_S81SL_XS_REFNOPIPE/g' -e 's/OT_S81SL_XS_RDHOP/OT_S81SL_XS_REFNOHOP/g' -e 's/OT_XS_/OT_XSREF_/g' -e 's/^module ot_s81sl_xs \([(#]\)/module ot_s81sl_xs_refm \1/' ${XS_REF:-$S/ot_s81sl_xs.sv} > $O/ref/ot_s81sl_xs_refm.sv
grep -q '^module ot_s81sl_xs_refm' $O/ref/ot_s81sl_xs_refm.sv || { echo "ref rename failed"; echo "XS4_EQUIV_BENCH FAIL"; exit 3; }
SRC="rtl/lib/ot_rst_relay.sv rtl/v41rom/ot_v41_kreg.sv rtl/common/ot_prefix.sv rtl/dsrom_sys/s81_static_control/ot_s81_pq_calendar_reader.sv rtl/dsrom_sys/s81_ph/pq/ot_s81_pq_stream_rom4_sel.sv rtl/dsrom_sys/s81_die_bind/dsfd_sp_pq_n.sv $MAC $S/ot_s81sl_xs_ctl.sv $O/ref/ot_s81sl_xs_refm.sv ${XS_SRC:-$S/ot_s81sl_xs.sv} $S/test/tb_s81sl_xs4_equiv.sv"
$V --cc --exe --build -j ${J:-8} -O2 -Wno-fatal -Wno-lint -Wno-style -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN --x-assign 0 --x-initial 0 \
  +define+DSFD_PQ_STATIC_X2 --prefix Vxs4eq --top-module tb_s81sl_xs4_equiv --Mdir $O/obj $D $SRC \
  $S/test/tb_s81sl_xs4_equiv.cpp -o tb > $O/build.log 2>&1 || { echo BUILD_FAILED; grep -i error $O/build.log | head -20; tail -5 $O/build.log; echo "XS4_EQUIV_BENCH FAIL"; exit 3; }
$V --cc --exe --build -j ${J:-8} -O2 -Wno-fatal -Wno-lint -Wno-style -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN --x-assign 0 --x-initial 0 \
  +define+DSFD_PQ_STATIC_X2 --prefix Vxs4eq --top-module tb_s81sl_xs4_equiv --Mdir $O/objd $D ${SRC/$S\/ot_s81sl_xs_ctl.sv/$S/test/tb_s81sl_xs_ctl_rand.sv} \
  $S/test/tb_s81sl_xs4_equiv.cpp -o tb > $O/build_dense.log 2>&1 || { echo BUILD_FAILED; grep -i error $O/build_dense.log | head -20; tail -5 $O/build_dense.log; echo "XS4_EQUIV_BENCH FAIL"; exit 3; }
ALL=1
prog() {  # name args...  -> $O/p_<name>/{prog.txt,meta.json,stim.txt,ROM images}
  local n=$1; shift; local w=$O/p_$n
  [ -f $w/stim.txt ] && return 0
  python3 tools/s81_slice/xs_program.py --out $w "$@" > $w.log 2>&1 || { echo "PROGRAM_FAILED $n"; tail -3 $w.log; return 1; }
  python3 - $w <<'PY'
import sys, json
w = sys.argv[1]
out = []
for l in open(w + "/prog.txt"):
    f = l.split()
    if f[1] == "XIS":
        out.append(f"{f[0]} 0 0 0 0 0 {f[2]}")
    elif f[1] == "XG":
        out.append(f"{f[0]} 1 {f[2]} {f[3]} {f[4]} {f[5]} 0")
open(w + "/stim.txt", "w").write("\n".join(out) + "\n")
m = json.load(open(w + "/meta.json"))
open(w + "/end.txt", "w").write(str(m["end_iter"]))
PY
}
run() {  # case program expect(PASS|FAIL) plusargs...
  local n=$1 p=$2 e=$3; shift 3; local w=$O/p_$p
  local end=$(cat $w/end.txt); local cyc=$((end + 40))
  local extra="$*"
  case "$extra" in *rstat=*) local rs=$(echo "$extra" | sed 's/.*rstat=\([0-9]*\).*/\1/'); cyc=$((rs + 24 + end + 40));; esac
  (cd $w && $O/obj/tb +stim=$w/stim.txt +OT_ROM_DIR=$w +cycles=$cyc "$@" > $O/case_$n.log 2>&1)
  local got=FAIL; grep -q '^XS4_EQUIV PASS' $O/case_$n.log && got=PASS
  local ok=0; [ $got = $e ] && ok=1; [ $ok = 1 ] || ALL=0
  echo "XS4_CASE $n $got expected=$e ok=$ok :: $(grep -h '^XS4_EQUIV cycles' $O/case_$n.log)"
  grep -h '^MISMATCH' $O/case_$n.log | head -3
}
L0="--stage-dir $CAT/stage0"; L2="--stage-dir $CAT/stage3"
prog L0n5  $L0 --order near --slice 5 || ALL=0
prog L2n9  $L2 --order near --slice 9 || ALL=0
prog L0f0  $L0 --order far --slice 0 --off 52 || ALL=0
prog L0r15 $L0 --order rand --slice 15 --seed 7 --off 29 || ALL=0
prog L2r3  $L2 --order rand --slice 3 --seed 11 --off 44 || ALL=0
prog L2f12 $L2 --order far --slice 12 --off 61 || ALL=0
prog L0r8  $L0 --order rand --slice 8 --seed 3 --off 40 || ALL=0
prog L0m1  $L0 --order near --slice 5 --off-load 36 || ALL=0
prog L2m1  $L2 --order rand --slice 3 --seed 11 --off 44 --off-load 43 || ALL=0
[ $ALL = 1 ] || { echo "program generation failed"; echo "XS_XBPIPE_BENCH FAIL"; exit 3; }
run L0_near_s5   L0n5  PASS +legal=1
run L0_far_s0    L0f0  PASS +legal=1
run L0_rand_s15  L0r15 PASS +legal=1
run L2_near_s9   L2n9  PASS +legal=1
run L2_rand_s3   L2r3  PASS +legal=1
run L2_far_s12   L2f12 PASS +legal=1
run L0_rand_s8   L0r8  PASS +legal=1 +seed=5
dense() {  # seed: random run, stimulus file only for the format; own XS_COVER line
  local w=$O/p_L0n5
  (cd $w && $O/objd/tb +stim=$w/stim.txt +OT_ROM_DIR=$w +cycles=6000 +seed=$1 +dense=1 > $O/case_dense$1.log 2>&1)
  local got=FAIL; grep -q '^XS4_EQUIV PASS' $O/case_dense$1.log && got=PASS; [ $got = PASS ] || ALL=0
  echo "XS4_CASE dense$1 $got :: $(grep -h '^XS4_EQUIV cycles' $O/case_dense$1.log)"; grep -h '^MISMATCH' $O/case_dense$1.log | head -2
}
for k in 1 2 3; do dense $k; done
if [ -n "$MUT" ]; then
  n=$(grep -L '^XS4_EQUIV PASS' $O/case_*.log | wc -l); r=$(grep -l '^XS4_EQUIV FAIL' $O/case_*.log | wc -l)
  echo "mutant $MUT: $r of 10 cases red"
  [ $r -gt 0 ] && [ $n = $r ] && { echo "XS_XBPIPE_BENCH PASS (mutant caught)"; exit 0; }
  echo "XS_XBPIPE_BENCH FAIL (mutant survived)"; exit 1
fi
run L0_offm1     L0m1  PASS +expfault=1
run L2_offm1     L2m1  PASS +expfault=1
for k in 1 2 3 4 5 6 7; do run L0_inj$k L0n5 PASS +inj=$k +injt=$((430 + 13 * k)); done
for k in 1 2 7; do run L2_inj$k L2n9 PASS +inj=$k +injt=$((440 + 17 * k)); done
run L2_reset     L2n9  PASS +legal=1 +rstat=500
run L0_reset     L0n5  PASS +legal=1 +rstat=900
cat $O/case_dense?.log | awk '/^XS_COVER/ {for (i = 2; i <= NF; i++) {split($i, a, "="); s[a[1]] += a[2]; o[i] = a[1]}; m = NF}
  END {if (!m) exit 1; bad = 0; printf "XS_COVER total"; for (i = 2; i <= m; i++) {printf " %s=%d", o[i], s[o[i]]; if (!s[o[i]]) bad = 1}; print ""; exit bad}' || { echo "corner coverage missing"; ALL=0; }
[ $ALL = 1 ] && { echo "XS_XBPIPE_BENCH PASS"; exit 0; }; echo "XS_XBPIPE_BENCH FAIL"; exit 1
