#!/usr/bin/env bash
# S81 T30 repeat command (OT_S81_SH_REPEAT).  Usage: run_seq_rpt.sh [outdir]
#  equiv  the compact calendar with the define against the same calendar written out, run by the unit built WITHOUT it
#         (a renamed copy of the same files), clock for clock; 200 random programmes, red control
#  large  30 programmes of up to 256 rows against the written-out command list
#  fault  a fifth open run, END before a run's last done (3 cases) and one edge after it (clean), period 0, a step out
#         of its field, step 3
#  host   words 0x10 / 0x11 with the eighth row bit and the ninth length bit
#  mutants (5), each must turn equiv red
set -u
R=$(cd "$(dirname "$0")/../../../../.." && pwd); D=$(cd "$(dirname "$0")" && pwd); O=$(mkdir -p "${1:-$(mktemp -d)}" && cd "${1:-.}" && pwd)
export PATH=$HOME/.local/opentallas-tools/verilator-5.050/bin:$PATH
U=$R/rtl/dsrom_sys/s81_dv/unit; bad=0
L="$R/rtl/lib/ot_rst_relay.sv $U/ot_dsdv_vstop.sv $R/physical/asap7_memory_macros_v2/ot_sram_1r1w_128x256_m1_r2c2/ot_sram_1r1w_128x256_m1_r2c2.v"
ref(){ sed 's/OT_S81_SH_REPEAT/OT_S81_SH_REPEAT_REF_OFF/g; s/S81_RPT/S81_REF_RPT/g; s/S81_AW/S81_REF_AW/g; s/\b\(dsdv_sh_sq\|dsdv_sh_vc\|dsdv_sh_ft\|dsdv_sh_lk\|dsdv_sh_selr\|dsdv_seq_host\|ot_dsdv_walk_issue\)\b/\1_ref/g' "$1"; }
ref $U/dsdv_seq_host.sv > $O/ref_seq_host.sv; ref $U/ot_dsdv_walk_issue.sv > $O/ref_walk.sv
W="--binary --timing -j 8 --build-jobs 8 -Wno-fatal -Wno-WIDTH -Wno-lint -Wno-style -Wno-UNOPTFLAT -Wno-MODDUP +define+OT_S81_SH_REPEAT"
b(){ n=$1; u=$2; w=$3; verilator $W --top-module tb_rpt --Mdir $O/o_$n -o tb $L $u $w $O/ref_seq_host.sv $O/ref_walk.sv $D/tb_dsdv_seq_rpt.sv > $O/b_$n.log 2>&1 || { echo "BUILD FAIL $n"; return 1; }; }
b new $U/dsdv_seq_host.sv $U/ot_dsdv_walk_issue.sv || exit 1
for s in $(seq 1 200); do $O/o_new/tb +seed=$s +test=0 | grep "^RPT"; done > $O/equiv.log
n=$(grep -c ' PASS' $O/equiv.log); echo "equiv: $n of 200"; [ $n = 200 ] || bad=1
for s in 1 2 3; do $O/o_new/tb +seed=$s +test=0 +bad=1 | grep "^RPT"; done > $O/bad.log
[ $(grep -c ' FAIL' $O/bad.log) = 3 ] && echo "red control: red" || { echo "red control NOT red"; bad=1; }
for s in $(seq 1 30); do $O/o_new/tb +seed=$s +test=1 | grep "^BIG"; done > $O/large.log
n=$(grep -c ' PASS' $O/large.log); echo "large: $n of 30"; [ $n = 30 ] || bad=1
for t in 2 3 4 5 6 7 8 9; do $O/o_new/tb +test=$t | grep "^FLT" | tee $O/flt$t.log; grep -q PASS $O/flt$t.log || bad=1; done
F="$R/rtl/lib/ot_async_fifo.sv $R/rtl/lib/ot_reset_sync.sv"
eval "$(sed -n '/^F="/,/\.v"$/p' $D/run_seq_host_bench.sh)"
for d in "" "+define+OT_S81_SH_S10E"; do
 verilator $W +define+DSFD_HOST_C_STATIC $d --top-module tb_lk --Mdir $O/o_lk$d -o tb $F $D/tb_dsdv_seq_rpt_host.sv > $O/b_lk$d.log 2>&1 && $O/o_lk$d/tb | grep "^LK" | tee $O/lk$d.log
 grep -q PASS $O/lk$d.log || bad=1
done
m(){ n=$1; f=$2; sed "$3" $U/$f > $O/m_$n.sv; cmp -s $U/$f $O/m_$n.sv && { echo "mutant $n changes nothing"; bad=1; return; }
 if [ $f = dsdv_seq_host.sv ]; then b $n $O/m_$n.sv $U/ot_dsdv_walk_issue.sv; else b $n $U/dsdv_seq_host.sv $O/m_$n.sv; fi || { bad=1; return; }
 r=0; for s in 1 2 3 4 5 6; do $O/o_$n/tb +seed=$s +test=0 | grep -q "^RPT.* PASS" || r=$((r+1)); done; echo "mutant $n: $r of 6 red"; [ $r = 0 ] && bad=1; }
m period ot_dsdv_walk_issue.sv 's/cnt\[i5\]<=per\[i5\]-6.d1;/cnt[i5]<=per[i5];/'
m done ot_dsdv_walk_issue.sv 's/dn\[i5\]<=dn\[i5\]+24.(per\[i5\]);/dn[i5]<=dn[i5];/'
m count ot_dsdv_walk_issue.sv 's/left\[i4\]==7.d1/left[i4]==7'"'"'d2/'
m kstep ot_dsdv_walk_issue.sv 's/kk\[i5\]<=7.d1;/kk[i5]<=7'"'"'d0;/'
m tstep dsdv_seq_host.sv 's/{10.d0, kn}/17'"'"'d0/'
# the seal without the last-done check must pass an END between the last issue and the last done (test 7 red)
sed "s/assign rp_late=rmax>={1.b0,scan_end_cycle};/assign rp_late=1'b0;/" $U/ot_dsdv_walk_issue.sv > $O/m_seal.sv
if cmp -s $U/ot_dsdv_walk_issue.sv $O/m_seal.sv; then echo "mutant seal changes nothing"; bad=1
elif b seal $U/dsdv_seq_host.sv $O/m_seal.sv; then
 $O/o_seal/tb +test=7 | grep -q "^FLT.* FAIL" && echo "mutant seal: red" || { echo "mutant seal NOT red"; bad=1; }
else bad=1; fi
[ $bad = 0 ] && echo "SEQRPT_GATE PASS" || echo "SEQRPT_GATE FAIL"
exit $bad
