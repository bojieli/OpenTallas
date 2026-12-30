#!/bin/bash
# xs4_equiv.sh <outdir> [mut] (cwd = repo root): S81-XG4XS (10-20) cycle equivalence of ot_s81sl_xs4 (native-bounded
# x streamer leaf) against CURRENT MAIN ot_s81sl_xs + a one-edge testbench relay on every input
# (rtl/dsrom_sys/s81_dv/slice/test/tb_s81sl_xs4_equiv.sv): xw_v / xw_d / fault compared on every edge.
# Stimulus: the production L0 (stage0) / L2 (stage3) x-streamer programs of tools/s81_slice/xs_program.py (issuer
# words + ring all-gather beats in near / far / random ring order, four slice offsets), late-beat offset programs
# (must fault on the same edge), seven fault-injection classes, and an in-flight reset with program restart.
# [mut] = rdq | rdqw build the OT_S81SL_XS4_RDQ form (macro read landing pair; reference relay 3 / 4 edges; all cases must PASS), mutrdq its negative control.
# [mut] = wreg builds the OT_S81SL_XS4_WREG form (all cases must PASS); bank | off | qswap | wcopy | tpar | exp | bfpart | qpart builds that negative control (DUT only; the reference is a renamed
# copy whose mutant defines cannot be set) and its listed cases must FAIL.  Final line XS4_EQUIV_BENCH PASS|FAIL.
# BANKS=1 (env, default 0) adds +define+OT_S81SL_XS4_BANKS (the bank split, cycle identical: same relay) to any [mut] form except the
# NARROW and WREG ones, which the RTL refuses.  [mut] = blate0 | blate1 | blate2 (BANKS with that bank's read-mux lines one edge late)
# and bdrop (BANKS with bank 2 left out of the BF merge) set the define themselves and must FAIL.
set -u; O=$(realpath -m $1); MUT=${2:-}; mkdir -p $O
V=verilator; [ -x ~/.local/opentallas-tools/verilator-5.050/bin/verilator ] && V=~/.local/opentallas-tools/verilator-5.050/bin/verilator
$V --version | tee $O/verilator_version.log
D=""
case "$MUT" in
  "") ;;
  bank) D="+define+OT_S81SL_XS_MUT_BANK";;
  off) D="+define+OT_S81SL_XS_MUT_OFF";;
  qswap) D="+define+OT_S81SL_XS_MUT_QSWAP";;
  wcopy) D="+define+OT_S81SL_XS4_MUT_WCOPY";;
  tpar) D="+define+OT_S81SL_XS4_MUT_TPAR";;
  wreg) D="+define+OT_S81SL_XS4_WREG";;  # FAM-S81-SLICE 11-21: write-port register stage, must PASS every legal case
  exp) D="+define+OT_S81SL_XS4_MUT_EXP";;
  bfpart) D="+define+OT_S81SL_XS4_MUT_BFPART";;  # XS4-POR: BF table group 3 left out of the lookup valid OR
  qpart) D="+define+OT_S81SL_XS4_MUT_QPART";;  # XS4-POR: q table group 5 left out of the lookup valid OR
  rdq) D="+define+OT_S81SL_XS4_RDQ";;  # DSDV 12-05: macro read landing pair (+2 edges), must PASS every legal case
  rdqw) D="+define+OT_S81SL_XS4_RDQ +define+OT_S81SL_XS4_WREG";;  # both stages (+3 edges), must PASS every legal case
  blate0|blate1|blate2) D="+define+OT_S81SL_XS4_BANKS +define+OT_S81SL_XS4_MUT_BLATE=${MUT#blate}";;
  bdrop) D="+define+OT_S81SL_XS4_BANKS +define+OT_S81SL_XS4_MUT_BDROP";;
  mutrdq) D="+define+OT_S81SL_XS4_RDQ +define+OT_S81SL_XS4_MUT_RDQ";;  # negative control: read-mux lines 1 edge early
  # S81-STAGES 12-08: HOPS_R / HOPS_P (env, default 2 / 2) further read-data / macro-port flops; +2+R+P edges
  hops) D="+define+OT_S81SL_XS4_RDQ +define+OT_S81SL_XS4_RHOP=${HOPS_R:-2} +define+OT_S81SL_XS4_PHOP=${HOPS_P:-2}";;
  hopsw) D="+define+OT_S81SL_XS4_RDQ +define+OT_S81SL_XS4_WREG +define+OT_S81SL_XS4_RHOP=${HOPS_R:-2} +define+OT_S81SL_XS4_PHOP=${HOPS_P:-2}";;
  mutphop) D="+define+OT_S81SL_XS4_RDQ +define+OT_S81SL_XS4_RHOP=${HOPS_R:-2} +define+OT_S81SL_XS4_PHOP=${HOPS_P:-2} +define+OT_S81SL_XS4_MUT_PHOP";;  # negative control: macro reads one edge early
  # S81-XG-NARROW 12-08: column-node form (+10 edges, same rate), must PASS every case; mutnsel / mutnwr and
  # n_<bank|qswap|exp|tpar|off> are its negative controls
  narrow) D="+define+OT_S81SL_XS4_NARROW";;
  mutnsel) D="+define+OT_S81SL_XS4_NARROW +define+OT_S81SL_XS4_MUT_NSEL";;
  mutnwr) D="+define+OT_S81SL_XS4_NARROW +define+OT_S81SL_XS4_MUT_NWR";;
  # H / K = HOPS_R / HOPS_P (env, default 2 / 2): NARROW + RHOP + PHOP, +10+H+K edges; mutnphop = read ports K-1 flops, mutnselh = node 5 select early
  narrowh) D="+define+OT_S81SL_XS4_NARROW +define+OT_S81SL_XS4_RHOP=${HOPS_R:-2} +define+OT_S81SL_XS4_PHOP=${HOPS_P:-2}";;
  mutnphop) D="+define+OT_S81SL_XS4_NARROW +define+OT_S81SL_XS4_RHOP=${HOPS_R:-2} +define+OT_S81SL_XS4_PHOP=${HOPS_P:-2} +define+OT_S81SL_XS4_MUT_PHOP";;
  mutnselh) D="+define+OT_S81SL_XS4_NARROW +define+OT_S81SL_XS4_RHOP=${HOPS_R:-2} +define+OT_S81SL_XS4_PHOP=${HOPS_P:-2} +define+OT_S81SL_XS4_MUT_NSEL";;
  n_bank) D="+define+OT_S81SL_XS4_NARROW +define+OT_S81SL_XS_MUT_BANK";;
  n_qswap) D="+define+OT_S81SL_XS4_NARROW +define+OT_S81SL_XS_MUT_QSWAP";;
  n_off) D="+define+OT_S81SL_XS4_NARROW +define+OT_S81SL_XS_MUT_OFF";;
  n_tpar) D="+define+OT_S81SL_XS4_NARROW +define+OT_S81SL_XS4_MUT_TPAR";;
  n_exp) D="+define+OT_S81SL_XS4_NARROW +define+OT_S81SL_XS4_MUT_EXP";;
  # S81-DSDV-OUTLINE 12-17: XOUT x out-leg relay stages (xw_v / xw_d = main + 1 + K edges), must PASS every case;
  # mutxout4 (K - 1 stages) is its negative control: its two cases must FAIL, so the bench prints PASS when the mutant is detected
  xout1) D="+define+OT_S81SL_XS4_XOUT1 +define+OT_S81SL_XS4_XOUT_TB";;
  xout4) D="+define+OT_S81SL_XS4_XOUT4 +define+OT_S81SL_XS4_XOUT_TB";;
  # fault-chain reset: xout4 runs the L0_frst case (fault set at ~451, reset at 520); mutfrst4 (no reset on the fault chain stages) must FAIL it
  mutfrst4) D="+define+OT_S81SL_XS4_XOUT4 +define+OT_S81SL_XS4_XOUT_TB +define+OT_S81SL_XS4_MUT_FRST";;
  mutxout4) D="+define+OT_S81SL_XS4_XOUT4 +define+OT_S81SL_XS4_XOUT_TB +define+OT_S81SL_XS4_MUT_XOUT";;
  # XS4-RTL 12-25: NARROW with the output relay XOUT<n> (env XO, 1..4, default 2), +10+n edges counted here, not read back from the source.
  # Negative controls: mutnxout (data chain n-1 stages), mutnxerr (reference one edge too late).
  # No fault-reset case: in the NARROW form the sticky fault passes 10 plain stages first, so the 8-edge sample window of L0_frst stays empty.
  narrowx|mutnxout|mutnxerr)
     XO=${XO:-2}; case $XO in [1-4]) ;; *) echo "XO 1..4"; exit 2;; esac
     R=$((11 + XO)); D="+define+OT_S81SL_XS4_NARROW +define+OT_S81SL_XS4_XOUT$XO"
     case "$MUT" in mutnxout) D="$D +define+OT_S81SL_XS4_MUT_XOUT";; mutnxerr) R=$((R + 1));; esac
     D="$D +define+XS4_TB_RLY_FORCE=$R";;
  # XS4-RTL 12-25: the bare plan-row defines OT_S81SL_XS_XBPIPE<A> / RDHOP<H> (env XB_A 1..6, XB_H 0..6): +2 + A + H edges, counted here and
  # not read back from the source (XS4_TB_RLY_FORCE).  pipen = with NARROW (+10 + A + H).  Negative controls, all FAIL: pipeerr (reference one
  # edge too late = wrong cycle count), pipeshort (a macro read port stage dropped), pipebank (swapped source bank); pipenerr / pipenshort with NARROW
  pipe|pipeerr|pipeshort|pipebank|pipen|pipenerr|pipenshort)
     A=${XB_A:-2}; H=${XB_H:-0}; case $A$H in [1-6][0-6]) ;; *) echo "XB_A 1..6, XB_H 0..6"; exit 2;; esac
     B=2; D="+define+OT_S81SL_XS_XBPIPE$A"; [ $H = 0 ] || D="$D +define+OT_S81SL_XS_RDHOP$H"
     case "$MUT" in pipen*) B=10; D="$D +define+OT_S81SL_XS4_NARROW";; esac
     R=$((1 + B + A + H)); case "$MUT" in *err) R=$((R + 1));; *short) D="$D +define+OT_S81SL_XS4_MUT_PHOP";; *bank) D="$D +define+OT_S81SL_XS_MUT_BANK";; esac
     D="$D +define+XS4_TB_RLY_FORCE=$R";;
  # GREL (C1X 12-30): OT_S81SL_XS_GREL1 = one register on every input, +1 edge on top of the form; grel = default form, grelp = the pipe
  # form of XB_A / XB_H.  Negative controls: grelerr (reference one edge too late), grelbit (one data bit lost), grelskip (data not delayed)
  grel|grelp|grelerr|grelbit|grelskip)
     D="+define+OT_S81SL_XS_GREL1"; R=2
     case "$MUT" in grelp) A=${XB_A:-4}; H=${XB_H:-3}; case $A$H in [1-6][0-6]) ;; *) echo "XB_A 1..6, XB_H 0..6"; exit 2;; esac
       D="$D +define+OT_S81SL_XS_XBPIPE$A"; [ $H = 0 ] || D="$D +define+OT_S81SL_XS_RDHOP$H"; R=$((4 + A + H));;
     grelerr) R=3;; grelbit) D="$D +define+OT_S81SL_XS4_MUT_GREL";; grelskip) D="$D +define+OT_S81SL_XS4_MUT_GRELD";; esac
     D="$D +define+XS4_TB_RLY_FORCE=$R";;
  *) echo "unknown mutant $MUT"; echo "XS4_EQUIV_BENCH FAIL"; exit 2;;
esac
[ "${BANKS:-0}" = 1 ] && case "$D" in *OT_S81SL_XS4_BANKS*) ;; *) D="$D +define+OT_S81SL_XS4_BANKS";; esac
echo "XS4_DEFINES$D"
case "$D" in *RHOP*|*XBPIPE*) ;; *) D="$D +define+OT_S81SL_XS4_RHOP=0 +define+OT_S81SL_XS4_PHOP=0";; esac
S=rtl/dsrom_sys/s81_dv/slice
CAT=results/rtl/dsrom_recovery_20261004/immutable_fullcatalog
MAC="physical/asap7_memory_macros_v2/ot_rom_4096x72_m8/ot_rom_4096x72_m8.v physical/asap7_memory_macros_v2/ot_sram_1r1w_128x256_m1_r2c2/ot_sram_1r1w_128x256_m1_r2c2.v physical/asap7_memory_macros_v2/ot_sram_1r1w2c_128x64_m1/ot_sram_1r1w2c_128x64_m1.v"
# the reference: current main ot_s81sl_xs renamed, mutant defines renamed away
mkdir -p $O/ref
sed -e 's/OT_S81SL_XS_MUT_/OT_S81SL_XS_REFNOMUT_/g' -e 's/OT_S81SL_XS_XBPIPE/OT_S81SL_XS_REFNOPIPE/g' -e 's/OT_S81SL_XS_RDHOP/OT_S81SL_XS_REFNOHOP/g' -e 's/OT_XS_/OT_XSREF_/g' -e 's/^module ot_s81sl_xs \([(#]\)/module ot_s81sl_xs_refm \1/' $S/ot_s81sl_xs.sv > $O/ref/ot_s81sl_xs_refm.sv
grep -q '^module ot_s81sl_xs_refm' $O/ref/ot_s81sl_xs_refm.sv || { echo "ref rename failed"; echo "XS4_EQUIV_BENCH FAIL"; exit 3; }
SRC="rtl/lib/ot_rst_relay.sv rtl/v41rom/ot_v41_kreg.sv rtl/common/ot_prefix.sv rtl/dsrom_sys/s81_static_control/ot_s81_pq_calendar_reader.sv rtl/dsrom_sys/s81_ph/pq/ot_s81_pq_stream_rom4_sel.sv rtl/dsrom_sys/s81_die_bind/dsfd_sp_pq_n.sv $MAC $S/ot_s81sl_xs_ctl.sv $O/ref/ot_s81sl_xs_refm.sv ${XS4_SRC:-$S/ot_s81sl_xs4.sv} $S/test/tb_s81sl_xs4_equiv.sv"
$V --cc --exe --build -j ${J:-8} -O2 -Wno-fatal -Wno-lint -Wno-style -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN --x-assign 0 --x-initial 0 \
  +define+DSFD_PQ_STATIC_X2 --prefix Vxs4eq --top-module tb_s81sl_xs4_equiv --Mdir $O/obj $D $SRC \
  $S/test/tb_s81sl_xs4_equiv.cpp -o tb > $O/build.log 2>&1 || { echo BUILD_FAILED; grep -i error $O/build.log | head -20; tail -5 $O/build.log; echo "XS4_EQUIV_BENCH FAIL"; exit 3; }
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
  local got=FAIL; grep -q '^XS4_EQUIV cycles' $O/case_$n.log 2>/dev/null || got=NOT_RUN   # a negative control only counts when it was simulated
  grep -q '^XS4_EQUIV PASS' $O/case_$n.log 2>/dev/null && got=PASS
  local ok=0; [ $got = $e ] && ok=1; [ $ok = 1 ] || ALL=0
  echo "XS4_CASE $n $got expected=$e ok=$ok :: $(grep -h '^XS4_EQUIV cycles' $O/case_$n.log)"
  grep -h '^MISMATCH' $O/case_$n.log | head -3
}
L0="--stage-dir $CAT/stage0"; L2="--stage-dir $CAT/stage3"
prog L0n5  $L0 --order near --slice 5 || ALL=0
prog L2n9  $L2 --order near --slice 9 || ALL=0
if [ -z "$MUT" ] || [ "$MUT" = grel ] || [ "$MUT" = grelp ] || [ "$MUT" = wreg ] || [ "$MUT" = rdq ] || [ "$MUT" = rdqw ] || [ "$MUT" = hops ] || [ "$MUT" = hopsw ] || [ "$MUT" = narrow ] || [ "$MUT" = narrowh ] || [ "$MUT" = xout1 ] || [ "$MUT" = xout4 ] || [ "$MUT" = narrowx ] || [ "$MUT" = pipe ] || [ "$MUT" = pipen ]; then
  prog L0f0  $L0 --order far --slice 0 --off 52 || ALL=0
  prog L0r15 $L0 --order rand --slice 15 --seed 7 --off 29 || ALL=0
  prog L2r3  $L2 --order rand --slice 3 --seed 11 --off 44 || ALL=0
  prog L2f12 $L2 --order far --slice 12 --off 61 || ALL=0
  prog L0r8  $L0 --order rand --slice 8 --seed 3 --off 40 || ALL=0
  prog L0m1  $L0 --order near --slice 5 --off-load 36 || ALL=0
  prog L2m1  $L2 --order rand --slice 3 --seed 11 --off 44 --off-load 43 || ALL=0
  run L0_near_s5   L0n5  PASS +legal=1
  run L0_far_s0    L0f0  PASS +legal=1
  run L0_rand_s15  L0r15 PASS +legal=1
  run L2_near_s9   L2n9  PASS +legal=1
  run L2_rand_s3   L2r3  PASS +legal=1
  run L2_far_s12   L2f12 PASS +legal=1
  run L0_rand_s8   L0r8  PASS +legal=1 +seed=5
  run L0_offm1     L0m1  PASS +expfault=1
  run L2_offm1     L2m1  PASS +expfault=1
  for k in 1 2 3 4 5 6 7; do run L0_inj$k L0n5 PASS +inj=$k +injt=$((430 + 13 * k)); done
  for k in 1 2 7; do run L2_inj$k L2n9 PASS +inj=$k +injt=$((440 + 17 * k)); done
  run L2_reset     L2n9  PASS +legal=1 +rstat=500
  run L0_reset     L0n5  PASS +legal=1 +rstat=900
  case "$MUT" in ""|xout1|xout4) run L0_frst L0n5 PASS +inj=1 +injt=443 +rstat=520 +frst=1;; esac
elif [ "$MUT" = mutfrst4 ]; then
  run L0_frst L0n5 FAIL +inj=1 +injt=443 +rstat=520 +frst=1
else
  run L0_near_s5   L0n5  FAIL +legal=1
  run L2_near_s9   L2n9  FAIL +legal=1
fi
[ $ALL = 1 ] && { echo "XS4_EQUIV_BENCH PASS"; exit 0; }; echo "XS4_EQUIV_BENCH FAIL"; exit 1
