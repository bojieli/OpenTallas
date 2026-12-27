#!/bin/bash
# xs4_lockstep.sh OUTDIR OLD_XS4_SV [form] (cwd = repo root): XS4-POR (12-27) old-vs-new lockstep of ot_s81sl_xs4 for a change that
# must be cycle identical: OLD_XS4_SV (e.g. git show <rev>:rtl/dsrom_sys/s81_dv/slice/ot_s81sl_xs4.sv > old.sv), its modules renamed
# ot_s81sl_xs4old*, and the tree's file get the SAME inputs on the same edge; xw_v / xw_d / fault are compared on EVERY edge (during
# reset and after a fault too).  Stimulus = xs4_equiv.sh's (tb_s81sl_xs4_equiv.sv patched): production L0 / L2 programs, late-beat
# offsets, fault injections, in-flight resets, plus dense random traffic (+dense=1, several seeds).
# form = default | narrow (NARROW + XOUT2, the dsdv C kit form) | rdq; MUT=<name> (env) adds +define+OT_S81SL_XS4_MUT_<name> to the
# NEW side only: the run must then FAIL.  Final line XS4_LOCKSTEP PASS|FAIL.
set -u; O=$(realpath -m $1); OLD=$(realpath $2); FORM=${3:-default}; mkdir -p $O
V=verilator; [ -x ~/.local/opentallas-tools/verilator-5.050/bin/verilator ] && V=~/.local/opentallas-tools/verilator-5.050/bin/verilator
$V --version > $O/verilator_version.log
case "$FORM" in
  default) D="";; rdq) D="+define+OT_S81SL_XS4_RDQ";; narrow) D="+define+OT_S81SL_XS4_NARROW +define+OT_S81SL_XS4_XOUT2";;
  *) echo "unknown form $FORM"; echo "XS4_LOCKSTEP FAIL"; exit 2;;
esac
S=rtl/dsrom_sys/s81_dv/slice
CAT=results/rtl/dsrom_recovery_20261004/immutable_fullcatalog
MAC="physical/asap7_memory_macros_v2/ot_rom_4096x72_m8/ot_rom_4096x72_m8.v physical/asap7_memory_macros_v2/ot_sram_1r1w_128x256_m1_r2c2/ot_sram_1r1w_128x256_m1_r2c2.v physical/asap7_memory_macros_v2/ot_sram_1r1w2c_128x64_m1/ot_sram_1r1w2c_128x64_m1.v"
# old side: every module of the old file renamed, its mutant defines renamed away
sed -e 's/ot_s81sl_xs4/ot_s81sl_xs4old/g' -e 's/OT_S81SL_XS4_MUT_/OT_S81SL_XS4_OLDNOMUT_/g' $OLD > $O/xs4old.sv
grep -q '^module ot_s81sl_xs4old ' $O/xs4old.sv || { echo "old rename failed"; echo "XS4_LOCKSTEP FAIL"; exit 3; }
python3 - $S/test/tb_s81sl_xs4_equiv.sv $O/tb.sv <<'PY' || { echo "XS4_LOCKSTEP FAIL"; exit 3; }
import re, sys
s = open(sys.argv[1]).read()
def sub(pat, rep, n):
    global s
    s, k = re.subn(pat, rep, s, flags=re.S)
    assert k == n, (pat, k)
sub(r"ot_s81sl_xs_refm u_a \(.*?\.fault\(a_f\)\);",
    "ot_s81sl_xs4old u_a (.clk(clk), .rst_n(rst_n), .g_v(g_v), .g_fam(g_fam), .g_idx(g_idx), .g_d(g_d),\n"
    "        .is_v(is_v), .is_d(is_d), .xw_v(a_xwv), .xw_d(a_xw), .fault(a_f));", 1)
# every edge, also in reset and after a fault
sub(r"`ifdef XS_TB_XBPIPE\n        // XBPIPE: same power-up.*?`endif\n            if \(a_f !== b_f\)", "        if (cyc >= 1) begin\n            if (a_f !== b_f)", 1)
sub(r"if \(dense != 0 \|\| a_fault_at < 0 \|\| cyc <= a_fault_at \+ 4\)", "if (1)", 1)
sub(r"rst_v == 0 && ", "", 1)
open(sys.argv[2], "w").write(s)
PY
SRC="rtl/lib/ot_rst_relay.sv rtl/v41rom/ot_v41_kreg.sv rtl/common/ot_prefix.sv rtl/dsrom_sys/s81_static_control/ot_s81_pq_calendar_reader.sv rtl/dsrom_sys/s81_ph/pq/ot_s81_pq_stream_rom4_sel.sv rtl/dsrom_sys/s81_die_bind/dsfd_sp_pq_n.sv $MAC $O/xs4old.sv $S/ot_s81sl_xs4.sv $O/tb.sv"
M=""; [ -n "${MUT:-}" ] && M="+define+OT_S81SL_XS4_MUT_$MUT"
$V --cc --exe --build -j ${J:-8} -O2 -Wno-fatal -Wno-lint -Wno-style -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN --x-assign 0 --x-initial 0 \
  +define+DSFD_PQ_STATIC_X2 --prefix Vxs4eq --top-module tb_s81sl_xs4_equiv --Mdir $O/obj $D $M $SRC \
  $S/test/tb_s81sl_xs4_equiv.cpp -o tb > $O/build.log 2>&1 || { echo BUILD_FAILED; grep -i error $O/build.log | head -20; echo "XS4_LOCKSTEP FAIL"; exit 3; }
ALL=1; N=0
prog() {  # name args...
  local n=$1; shift; local w=$O/p_$n
  python3 tools/s81_slice/xs_program.py --out $w "$@" > $w.log 2>&1 || { echo "PROGRAM_FAILED $n"; tail -3 $w.log; ALL=0; return 1; }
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
open(w + "/end.txt", "w").write(str(json.load(open(w + "/meta.json"))["end_iter"]))
PY
}
run() {  # case program plusargs...
  local n=$1 p=$2; shift 2; local w=$O/p_$p
  local end=$(cat $w/end.txt); local cyc=$((end + 40))
  case "$*" in *rstat=*) local rs=$(echo "$*" | sed 's/.*rstat=\([0-9]*\).*/\1/'); cyc=$((rs + 24 + end + 40));; esac
  (cd $w && $O/obj/tb +stim=$w/stim.txt +OT_ROM_DIR=$w +cycles=$cyc "$@" > $O/case_$n.log 2>&1)
  N=$((N + 1)); grep -q '^XS4_EQUIV PASS' $O/case_$n.log || ALL=0
  echo "XS4_CASE $n $(grep -ho '^XS4_EQUIV \(PASS\|FAIL\)' $O/case_$n.log) :: $(grep -h '^XS4_EQUIV cycles' $O/case_$n.log)"
  grep -h '^MISMATCH' $O/case_$n.log | head -2
}
L0="--stage-dir $CAT/stage0"; L2="--stage-dir $CAT/stage3"
prog L0n5  $L0 --order near --slice 5
prog L2n9  $L2 --order near --slice 9
prog L0f0  $L0 --order far --slice 0 --off 52
prog L0r15 $L0 --order rand --slice 15 --seed 7 --off 29
prog L2r3  $L2 --order rand --slice 3 --seed 11 --off 44
prog L2f12 $L2 --order far --slice 12 --off 61
prog L0r8  $L0 --order rand --slice 8 --seed 3 --off 40
prog L0m1  $L0 --order near --slice 5 --off-load 36
prog L2m1  $L2 --order rand --slice 3 --seed 11 --off 44 --off-load 43
run L0_near_s5  L0n5  +legal=1
run L0_far_s0   L0f0  +legal=1
run L0_rand_s15 L0r15 +legal=1
run L2_near_s9  L2n9  +legal=1
run L2_rand_s3  L2r3  +legal=1
run L2_far_s12  L2f12 +legal=1
run L0_rand_s8  L0r8  +legal=1 +seed=5
run L0_offm1    L0m1  +expfault=1
run L2_offm1    L2m1  +expfault=1
for k in 1 2 3 4 5 6 7; do run L0_inj$k L0n5 +inj=$k +injt=$((430 + 13 * k)); done
for k in 1 2 7; do run L2_inj$k L2n9 +inj=$k +injt=$((440 + 17 * k)); done
run L2_reset    L2n9  +legal=1 +rstat=500
run L0_reset    L0n5  +legal=1 +rstat=900
run L0_frst     L0n5  +inj=1 +injt=443 +rstat=520
for r in 37 61 333 701 1201; do run L0_reset_$r L0r8 +rstat=$r +seed=$r; done
for k in 1 2 3 4 5 6; do run dense_$k L0n5 +dense=1 +seed=$((100 + k)); run dense_reset_$k L2n9 +dense=1 +seed=$((200 + k)) +rstat=$((150 + 97 * k)); done
echo "XS4_LOCKSTEP cases=$N"
[ $ALL = 1 ] && { echo "XS4_LOCKSTEP PASS"; exit 0; }; echo "XS4_LOCKSTEP FAIL"; exit 1
