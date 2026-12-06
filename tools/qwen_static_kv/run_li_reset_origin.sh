#!/bin/bash
# run_li_reset_origin.sh OUT [N] [SEEDS]: LI-RESETORIGIN 12-06 bench of verilog define OT_LI_RESET_ORIGIN (opt-in, default off).
# Run from the repository root.  N = largest per-consumer release skew in cycles (default 32; 767 = every core/HBM phase),
# SEEDS = random all-consumer cases (default 64).  J = parallel simulations (default 8).  Icarus 12.
#   0  define off: comment-stripped preprocessed text of the four changed sources == the pinned pre-change text
#   PC (rtl/test/qwen_static_kv/tb_li_reset_origin.sv: phase_launch -> front_cal -> elastic front -> return ring <- landing_cal)
#   1  fixed-release form (define off): zero skew PASS (bench calibration), tight constant - 1 FAIL
#   2  fixed-release form with release skew 1..N on the landing calendar / the phase launch: reported (>= 1 must FAIL)
#   3  LI form: skew 0..N on each core consumer alone, any-edge starts, 0 % and 100 % in-window captures: all PASS
#   4  LI form: SEEDS random cases, skew 0..N on all 7 consumers, 50 % in-window captures, paced V, 2 physical phases: all PASS
#   5  mutants: early origin (MUT 1) FAIL; no in-window slack (MUT 2) FAIL with in-window captures;
#      stimulus: in-window start (start during a pass) must set the calendar fault; early start (start while the calendar
#      is in reset) must set the ring fault
#   HUB (rtl/test/qwen_static_kv/tb_li_boot_origin.sv: 3-slot qkd_host_pc_slice_die boot chain)
#   6  fixed-release form: zero skew PASS; skew 1..4N, 100, 200 per slot reported (>= 1 must FAIL)
#   7  LI form: skew 0..4N on each slot, SEEDS random (skew 0..4N, controller skew 0..40), sequencer TGO 160 and 4: all PASS
#   8  mutants: guard ignored (OT_LI_BOOT_MUT 1) FAIL on an in-window start; capture under the hbm reset (2) FAIL on an early start
# One RESULT line; exit 0 iff every expectation holds.
set -u
O=${1:?OUT}; N=${2:-32}; SEEDS=${3:-64}; J=${J:-8}; mkdir -p "$O"
K=rtl/qwen_sys/static_kv_20261014; P=rtl/qwen_sys/split_20261014; L=rtl/qwen_sys/kv_plan_leaves_1023; H=rtl/qwen_sys/host_20261013
T=rtl/test/qwen_static_kv
rc=0; : > "$O/summary.txt"; say(){ echo "$*" | tee -a "$O/summary.txt"; }
# ---- 0 define-off identity ----
norm(){ iverilog -g2012 -E -o - "$1" | sed 's://.*$::; s/[ \t]*$//' | grep -v '^$' | sha256sum | cut -c1-64; }
idok=1
while read -r f want; do
 got=$(norm "$f"); [ "$got" = "$want" ] || { idok=0; say "IDENTITY FAIL $f $got"; }
done <<PIN
$K/qkd_kv_landing_cal.sv a6bf79502326c2f318971377fec06732cdfb6d97bed0620b920a00e68af8f43a
$K/qkd_static_kv_phase_launch.sv a39e32330544f2522aaa5aaf4ce8ecc0eacecd68fbc48db6a02443058037aeb6
$P/qkd_host_pc_slice_die.sv 05134515a5d6d2dee7bc2f00f6ac4d31b1606bd22d6154ac01966d6f1af30b2a
$L/qkd_host_pc_slice_die_head.sv 2fcec5b166810345ae028a746cb654149bce7a7b54e7b7bd2d197978282e3578
PIN
say "0 define-off text identity (4 files): $([ $idok = 1 ] && echo PASS || echo FAIL)"; [ $idok = 1 ] || rc=1
# ---- builds ----
PS="$T/tb_li_reset_origin.sv $K/qkd_kv_landing_cal.sv $K/qkd_static_kv_phase_launch.sv $K/qkd_kv_front_cal.sv $K/qkd_kv_hbm_elastic_front.sv $K/qkd_static_kv_return_slots.sv"
HS="$T/tb_li_boot_origin.sv $P/qkd_host_pc_slice_die.sv $L/qkd_host_pc_slice_die_head.sv $P/qkd_host_pc_slice.sv $H/qkd_host_ingest_station.sv $H/qkd_host_static_pc_emback.sv $P/qkd_hbm_boot_static_completion.sv $P/qkd_hbm_boot_static.sv $P/qkd_hbm_boot_pc.sv $P/qkd_static_completion_ownerdemux.sv"
b(){ o=$1; shift; iverilog -g2012 "$@" -o "$O/$o.vvp" > "$O/$o.build.log" 2>&1 || { say "BUILD FAIL $o"; tail -3 "$O/$o.build.log"; rc=1; }; }
for ph in 0 300; do
 b ref_$ph -Ptb_li_reset_origin.PH0=$ph $PS
 b li_$ph -DOT_LI_RESET_ORIGIN -Ptb_li_reset_origin.PH0=$ph $PS
done
b lit0 -DOT_LI_RESET_ORIGIN -DOT_KVLCAL_T0_REG -DOT_KVPH_HELD_PIPE $PS        # with the other opt-in forms of the same leaves
b m1 -DOT_LI_RESET_ORIGIN -DOT_LI_RESET_ORIGIN_MUT=1 $PS
b m2 -DOT_LI_RESET_ORIGIN -DOT_LI_RESET_ORIGIN_MUT=2 $PS
b href $HS; b hli -DOT_LI_RESET_ORIGIN $HS
b hm1 -DOT_LI_RESET_ORIGIN -DOT_LI_BOOT_MUT=1 $HS; b hm2 -DOT_LI_RESET_ORIGIN -DOT_LI_BOOT_MUT=2 $HS
[ $rc = 0 ] || { say "RESULT FAIL li_reset_origin build"; exit 1; }
# ---- job list: group|bin|args ----
C="+HC=5 +RC=3"                                  # tight constants of the fixed-release form (calibrated in group 1)
JL="$O/jobs.txt"; : > "$JL"; j(){ echo "$1|$2|$3" >> "$JL"; }
j 1pass ref_0 "$C"; j 1pass ref_300 "$C"; j 1tight ref_0 "+HC=5 +RC=2"
for s in $(seq 1 "$N"); do j 2refL ref_0 "$C +SKL=$s"; j 2refP ref_0 "$C +SKP=$s"; done
for s in $(seq 0 "$N"); do for jit in 0 100; do
 j 3li li_0 "$C +WIN=0 +JIT=$jit +SKL=$s +SEED=$s"; j 3li li_0 "$C +WIN=0 +JIT=$jit +SKP=$s +SEED=$s"; j 3li li_0 "$C +WIN=0 +JIT=$jit +SKR=$s +SEED=$s"
done; done
for s in $(seq 1 "$SEEDS"); do
 j 4li li_0 "$C +WIN=0 +JIT=50 +SEED=$s +NMAX=$N"; j 4li li_300 "$C +WIN=0 +JIT=50 +SEED=$s +NMAX=$N +VP0=16 +VGAP=3"
 j 4li lit0 "$C +WIN=0 +JIT=50 +SEED=$s +NMAX=$N"; j 4li li_0 "$C +WIN=1 +JIT=100 +SEED=$s +NMAX=$N +ROUNDS=8"
done
for s in 1 2 3 4 5 6 7 8; do j 5m1 m1 "$C +WIN=0 +SEED=$s +NMAX=$N"; j 5m2 m2 "$C +WIN=0 +JIT=100 +SEED=$s +NMAX=$N"; done
j 5m2nojit m2 "$C +WIN=0"
j 5negwin li_0 "$C +NEG=1"; j 5negearly li_0 "$C +NEG=2"; j 5negwin ref_0 "$C +NEG=1"; j 5negearly ref_0 "$C +NEG=2"
N4=$((4 * N))
j 6pass href ""; j 6pass href "+D0=40 +D1=40 +D2=40"
for s in $(seq 1 "$N4"); do j 6ref href "+S1=$s"; done; j 6ref href "+S1=100"; j 6ref href "+S1=200 +S2=1"   # the sequencer count covers ~42
for s in $(seq 0 "$N4"); do j 7hli hli "+S0=$s"; j 7hli hli "+S1=$s +D1=40"; j 7hli hli "+S2=$s +TGO=4"; done
for s in $(seq 1 "$SEEDS"); do j 7hli hli "+SEED=$s +NMAX=$N4 +DMAX=40"; j 7hli hli "+SEED=$s +NMAX=$N4 +DMAX=40 +TGO=4"; done
j 8hm1 hm1 "+S1=100"; j 8hm1 hm1 "+TGO=4"; j 8hm2 hm2 "+S1=200"; j 8hm2 hm2 "+S0=300 +S2=500"
export O
xargs -a "$JL" -P "$J" -d '\n' -n 1 bash -c 'IFS="|" read -r g bin a <<< "$0"; l=$(timeout 300 vvp -n "$O/$bin.vvp" $a 2>&1 | grep "^RESULT" | tail -1); echo "$g|$bin|$a|${l:-RESULT NONE}"' > "$O/results.txt"
cnt(){ grep -c "^$1|.*|RESULT $2" "$O/results.txt"; }   # group verdict
tot(){ grep -c "^$1|" "$O/results.txt"; }
all(){ [ "$(cnt "$1" "$2")" = "$(tot "$1")" ] && [ "$(tot "$1")" != 0 ]; }   # every case of the group has the verdict
exp_all(){ if all "$1" "$2"; then say "$3: $(cnt "$1" "$2")/$(tot "$1") $2 (expected)"; else say "$3: $(cnt "$1" "$2")/$(tot "$1") $2  UNEXPECTED"; rc=1; fi; }
exp_some_fail(){ f=$(cnt "$1" FAIL); if [ "$f" -ge 1 ]; then say "$2: $f/$(tot "$1") FAIL (dependence on the release edge shown)"; else say "$2: 0 FAIL  UNEXPECTED"; rc=1; fi; }
exp_all 1pass PASS "1 PC fixed-release, zero skew"; exp_all 1tight FAIL "1 PC fixed-release, tight constant - 1"
exp_some_fail 2refL "2 PC fixed-release, landing-calendar release skew 1..$N"; exp_some_fail 2refP "2 PC fixed-release, phase-launch release skew 1..$N"
exp_all 3li PASS "3 PC LI, one consumer skew 0..$N, in-window 0/100 %"; exp_all 4li PASS "4 PC LI, random 7-consumer skew 0..$N"
exp_all 5m1 FAIL "5 PC mutant early origin"; exp_all 5m2 FAIL "5 PC mutant no in-window slack (in-window captures)"; exp_all 5m2nojit PASS "5 PC mutant no in-window slack, no in-window capture (control)"
exp_all 5negwin FAIL "5 PC stimulus in-window start"; exp_all 5negearly FAIL "5 PC stimulus early start"
# the two stimulus negatives must be DETECTED by the RTL: calendar fault (bit 2) / ring HBM fault (bit 1) of the fault vector
nd=$(grep "^5negwin|" "$O/results.txt" | grep -c -E "=[01]{6}1[01]{2} "); ne=$(grep "^5negearly|" "$O/results.txt" | grep -c -E "=[01]{7}1[01] ")
[ "$nd" = "$(tot 5negwin)" ] && [ "$ne" = "$(tot 5negearly)" ] && say "5 PC stimulus negatives raise the RTL fault (calendar / ring): yes" || { say "5 PC stimulus negatives raise the RTL fault: NO"; rc=1; }
exp_all 6pass PASS "6 HUB fixed-release, zero skew"; exp_some_fail 6ref "6 HUB fixed-release, slot release skew 1..$N4, 100, 200"
exp_all 7hli PASS "7 HUB LI, slot skew 0..$N4, controller skew 0..40, TGO 160 / 4"
exp_all 8hm1 FAIL "8 HUB mutant guard ignored"; exp_all 8hm2 FAIL "8 HUB mutant capture under hbm reset"
# measured envelope of the LI form (ps): pop-after-publication lag and ring occupancy
env=$(grep -E "^(3li|4li)\|" "$O/results.txt" | sed -E 's/.*occ_max ([0-9]+) pop-publish lag min (-?[0-9]+) max ([0-9]+).*/\1 \2 \3/' | awk 'BEGIN{o=0;mn=1e9;mx=0}{if($1>o)o=$1;if($2<mn)mn=$2;if($3>mx)mx=$3}END{print "ring occupancy max "o" of 8, pop-after-publication lag "mn" .. "mx" ps"}')
say "LI envelope (groups 3+4): $env"
say "RESULT $([ $rc = 0 ] && echo OK || echo FAIL) li_reset_origin N=$N seeds=$SEEDS cases=$(wc -l < "$O/results.txt")"
exit $rc
