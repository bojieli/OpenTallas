#!/bin/bash
# KV-R5F-BENCH matrix: for each group data dir (tools gen: data/s<stack>g<group>/{land,front,pc0..3}.hex from a compile's target4/5/6-9)
# positive = LD 2 + D (PASS), mutants = LD off by one either way (FAIL).  usage: matrix.sh  (cwd = bench dir with data/)
W=$(pwd)
one(){ tag=$1; shift; bash run.sh $tag "$@" | grep -E '^[a-z0-9_]+: (PASS|FAIL)'; }
for s in 0 1 2 3; do
  one s${s}g1_ok  +D=1 +LDOV=3 +RCOV=4 +RL=45 +T=8000 +STACK=$s +GROUP=1 +GORD=3 +DIR=$W/data/s${s}g1 &
  one s${s}g1_mm  +D=1 +LDOV=2 +RCOV=4 +RL=45 +T=8000 +STACK=$s +GROUP=1 +GORD=3 +DIR=$W/data/s${s}g1 &
  one s${s}g1_mp  +D=1 +LDOV=4 +RCOV=4 +RL=45 +T=8000 +STACK=$s +GROUP=1 +GORD=3 +DIR=$W/data/s${s}g1 &
done
one s0g0_ok +D=0 +LDOV=2 +RCOV=4 +RL=45 +T=8000 +STACK=0 +GROUP=0 +GORD=2 +DIR=$W/data/s0g0 &
one s0g0_image +D=0 +LDOV=1 +RCOV=4 +RL=45 +T=8000 +STACK=0 +GROUP=0 +GORD=2 +DIR=$W/data/s0g0 &
one s0g0_mp +D=0 +LDOV=3 +RCOV=4 +RL=45 +T=8000 +STACK=0 +GROUP=0 +GORD=2 +DIR=$W/data/s0g0 &
wait
