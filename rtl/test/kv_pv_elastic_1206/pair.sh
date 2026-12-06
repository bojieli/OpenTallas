#!/bin/bash
# PV-ELASTIC 32-column pair bench on the BOUND depths.  usage: pair.sh FIA LANESDIR [JOBS]   (repo root; binaries ../out/r_p256, q_p128)
# One build at a time (Verilator needs tens of GB for the flat 32-column top).  PASS: every lanes file on DEPTH 256, a random
# skew run; FAIL required: E valid one edge late, and DEPTH 128 on the binds whose spread exceeds 126.
FIA=$1; LANES=$2; J=${3:-12}; O=../out; H=$(dirname "$0"); L=$O/pair_cases.txt; : > $L
one() { set -- $1; local want=$1 bin=$2; shift 2
  local r; r=$(timeout 20000 ../out/r_$bin/Vtb +fia=$FIA "$@" 2>&1 | grep KVPE_COL | tail -1)
  local got=FAIL; case "$r" in *" PASS") got=PASS;; esac
  [ "$got" = "$want" ] && echo "OK $bin want=$want $* $r" || echo "UNEXPECTED $bin want=$want $*: $r"; }
export -f one; export FIA
P="+define+NCOL=32 +define+MAXD=260 +define+ELD=300"
[ -n "${SKIPBUILD:-}" ] && [ -x $O/r_p256/Vtb ] || bash $H/build.sh p256 $P +define+DEPTH=256 >/dev/null
for f in $LANES/lanes_*.txt; do echo "PASS p256 +mode=5 +lanes=$f" >> $L; done
echo "PASS p256 +sk=6 +mode=0 +seed=7" >> $L; echo "FAIL p256 +sk=3 +mode=0 +seed=7 +emut=1" >> $L
xargs -a $L -d '\n' -P $J -I{} bash -c 'one "{}"' > $O/pair_runs.txt
[ -n "${SKIPBUILD:-}" ] && [ -x $O/r_p128/Vtb ] || bash $H/build.sh p128 $P +define+DEPTH=128 >/dev/null
L2=$O/pair_cases2.txt; : > $L2
for b in m4_S_r0 base_S_r0 m4_N_r0; do echo "FAIL p128 +mode=5 +lanes=$LANES/lanes_$b.txt" >> $L2; done
xargs -a $L2 -d '\n' -P $J -I{} bash -c 'one "{}"' >> $O/pair_runs.txt
n=$(( $(wc -l < $L) + $(wc -l < $L2) )); np=$(grep -c '^OK' $O/pair_runs.txt); nf=$(grep -c '^UNEXPECTED' $O/pair_runs.txt)
sort $O/pair_runs.txt
echo "KVPE_PAIR fia=$FIA cases=$n as_expected=$np unexpected=$nf $([ $nf = 0 ] && [ $np = $n ] && echo PASS || echo FAIL)"
[ $nf = 0 ] && [ $np = $n ]
