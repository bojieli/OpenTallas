#!/bin/bash
# PV-ELASTIC column skew-sweep bench (tb_kvpe_col.sv).  usage: sweep.sh FIA [JOBS]   (run in the repo root; binaries in ../out)
# LANES=dir adds the 32-column pair benches on the bound depths (kvpe_lanes.py).
# Builds 8 Verilator binaries (LC bank tiles = the die's form; d8n = plain bank tiles) (SKIPBUILD=1 reuses them), runs every case, prints one line per run and a KVPE_SWEEP verdict.
FIA=$1; J=${2:-24}; O=../out; H=$(dirname "$0")
b() { [ -n "${SKIPBUILD:-}" ] && [ -x $O/r_$1/Vtb ] || bash $H/build.sh "$@" >/dev/null; }
b d8 +define+DEPTH=8 & b d8p1 +define+DEPTH=8 +define+PAIR=1 & b d16 +define+DEPTH=16 & b d128 +define+DEPTH=128 &
KVPE_LC= b d8n +define+DEPTH=8 & b d8m2 +define+DEPTH=8 +define+FMUT=2 & b d8m3 +define+DEPTH=8 +define+FMUT=3 & b d8v9 +define+DEPTH=8 +define+VMUT=9 & wait
# pair benches on the BOUND depths (LANES = dir of kvpe_lanes.py files; skipped when unset): 32 columns, real control tile flag check
if [ -n "${LANES:-}" ]; then
  b p256 +define+NCOL=32 +define+DEPTH=256 +define+MAXD=260 +define+ELD=300 & b p128 +define+NCOL=32 +define+DEPTH=128 +define+MAXD=260 +define+ELD=300 & wait
fi
L=$O/cases.txt; : > $L
c() { echo "$*" >> $L; }   # want bin args...
# 1. skew sweep, must PASS: every lane independently 0..sk.  The E valid source cell adds ONE stage to every E lane, so the
#    lane-to-lane skew is up to sk + 1: sk up to DEPTH-3 (sk = DEPTH-2 faults, fail closed: measured 12-06)
for bin in d8 d8p1; do for sk in 0 1 2 3 4 5; do for mode in 0 1 2 3 4; do for seed in 1 2 3; do
  c PASS $bin +sk=$sk +mode=$mode +seed=$seed; done; done; done; done
for sk in 0 3 5; do for mode in 0 1 2 3 4; do c PASS d8n +sk=$sk +mode=$mode +seed=$sk; done; done   # plain (non-LC) bank tiles
for sk in 8 11 13; do for mode in 0 1 2 3 4; do c PASS d16 +sk=$sk +mode=$mode +seed=$sk; done; done
for sk in 21 47 74 79 100 125; do for mode in 0 1 2 3 4; do c PASS d128 +sk=$sk +mode=$mode +seed=$sk; done; done
# 2. negative controls, must FAIL
for sk in 30 40 60; do for mode in 1 3 4; do c FAIL d8 +sk=$sk +mode=$mode +seed=5; done; done      # skew far beyond DEPTH: overflow fault
for seed in 1 2 3; do c FAIL d8v9 +sk=3 +mode=0 +seed=$seed; c FAIL d8v9 +sk=0 +seed=$seed; done   # V valid one edge after its word
for seed in 1 2 3; do c FAIL d8 +sk=3 +mode=0 +seed=$seed +emut=1; c FAIL d8 +sk=0 +seed=$seed +emut=1; done   # E valid one edge after its word
for seed in 1 2 3; do c FAIL d8m2 +sk=5 +mode=0 +seed=$seed; c FAIL d8m2 +sk=6 +mode=2 +seed=$seed; done       # order rule off
for seed in 1 2 3; do c FAIL d8m3 +sk=3 +mode=0 +seed=$seed; c FAIL d8m3 +sk=4 +mode=4 +seed=$seed; done       # E not joined
if [ -n "${LANES:-}" ]; then
  for f in $LANES/lanes_*.txt; do c PASS p256 +mode=5 +lanes=$f; done          # every bank of both binds, both first-half roles
  c FAIL p128 +mode=5 +lanes=$LANES/lanes_m4_S_r0.txt; c FAIL p128 +mode=5 +lanes=$LANES/lanes_base_S_r0.txt   # spread 148 / 142 > 126
  c PASS p256 +sk=6 +mode=0 +seed=7; c FAIL p256 +sk=3 +mode=0 +seed=7 +emut=1
fi
one() { set -- $1; local want=$1 bin=$2; shift 2
  local r; r=$(timeout 3000 ../out/r_$bin/Vtb +fia=$FIA "$@" 2>&1 | grep KVPE_COL | tail -1)
  local got=FAIL; case "$r" in *" PASS") got=PASS;; esac
  [ "$got" = "$want" ] && echo "OK $bin want=$want $r" || echo "UNEXPECTED $bin want=$want $*: $r"; }
export -f one; export FIA
xargs -a $L -d '\n' -P $J -I{} bash -c 'one "{}"' > $O/runs.txt
np=$(grep -c '^OK' $O/runs.txt); nf=$(grep -c '^UNEXPECTED' $O/runs.txt); n=$(wc -l < $L)
sort $O/runs.txt
echo "KVPE_SWEEP fia=$FIA cases=$n as_expected=$np unexpected=$nf $([ $nf = 0 ] && [ $np = $n ] && echo PASS || echo FAIL)"
[ $nf = 0 ] && [ $np = $n ]
