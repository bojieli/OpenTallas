#!/bin/bash
# PV-ELASTIC 32-column pair bench on the BOUND depths.  usage: pair.sh FIA LANESDIR [JOBS]   (repo root; binaries ../out/r_p256, q_p128)
# NCOL=8 LP=lanes8 TAG=e runs the same on 8-column groups (4 files per pair) when the 32-column build does not fit.
# One build at a time (Verilator needs tens of GB for the flat 32-column top).  PASS: every lanes file on DEPTH 256, a random
# skew run; FAIL required: E valid one edge late, and DEPTH 128 on the binds whose spread exceeds 126.
FIA=$1; LANES=$2; J=${3:-12}; O=../out; H=$(dirname "$0"); L=$O/pair${TAG:-n}_cases.txt; : > $L
one() { set -- $1; local want=$1 bin=$2; shift 2
  local r; r=$(timeout 20000 ../out/r_$bin/Vtb +fia=$FIA "$@" 2>&1 | grep KVPE_COL | tail -1)
  local got=FAIL; case "$r" in *" PASS") got=PASS;; esac
  [ "$got" = "$want" ] && echo "OK $bin want=$want $* $r" || echo "UNEXPECTED $bin want=$want $*: $r"; }
export -f one; export FIA
P="+define+NCOL=${NCOL:-32} +define+MAXD=260 +define+ELD=300"
[ -n "${SKIPBUILD:-}" ] && [ -x $O/r_p256${TAG:-n}/Vtb ] || KVPE_VOPT=-fno-inline bash $H/build.sh p256${TAG:-n} $P +define+DEPTH=256 >/dev/null
for f in $LANES/${LP:-lanes}_*.txt; do echo "PASS p256${TAG:-n} +mode=5 +lanes=$f" >> $L; done
echo "PASS p256${TAG:-n} +sk=6 +mode=0 +seed=7" >> $L; echo "FAIL p256${TAG:-n} +sk=3 +mode=0 +seed=7 +emut=1" >> $L
xargs -a $L -d '\n' -P $J -I{} bash -c 'one "{}"' > $O/pair${TAG:-n}_runs.txt
[ -n "${SKIPBUILD:-}" ] && [ -x $O/r_p128${TAG:-n}/Vtb ] || KVPE_VOPT=-fno-inline bash $H/build.sh p128${TAG:-n} $P +define+DEPTH=128 >/dev/null
L2=$O/pair${TAG:-n}_cases2.txt; : > $L2
# negative control: lane files that hold a bank whose E-late-to-V-early spread (+1 E cell stage) exceeds DEPTH 128 - 2
for f in $(python3 -I -c '
import sys
for f in sys.argv[1:]:
    w = max(max(r[16 + 2 * b:18 + 2 * b]) - min(r[2 * b:2 + 2 * b]) for r in ([int(x) for x in l.split()] for l in open(f)) for b in range(8))
    if w + 1 > 126: print(f)
' $LANES/${LP:-lanes}_*_r0*.txt | head -3); do echo "FAIL p128${TAG:-n} +mode=5 +lanes=$f" >> $L2; done
[ -s $L2 ] || echo "FAIL p128${TAG:-n} +mode=5 +lanes=/nonexistent-no-wide-bank" >> $L2
xargs -a $L2 -d '\n' -P $J -I{} bash -c 'one "{}"' >> $O/pair${TAG:-n}_runs.txt
n=$(( $(wc -l < $L) + $(wc -l < $L2) )); np=$(grep -c '^OK' $O/pair${TAG:-n}_runs.txt); nf=$(grep -c '^UNEXPECTED' $O/pair${TAG:-n}_runs.txt)
sort $O/pair${TAG:-n}_runs.txt
echo "KVPE_PAIR fia=$FIA cases=$n as_expected=$np unexpected=$nf $([ $nf = 0 ] && [ $np = $n ] && echo PASS || echo FAIL)"
[ $nf = 0 ] && [ $np = $n ]
