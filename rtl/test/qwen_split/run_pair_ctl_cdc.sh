#!/bin/bash
# component bench of ot_pair_ctl_cdc.sv.  Usage: run_pair_ctl_cdc.sh OUT ; exit 0 = every case as expected (OLD = today's plain delay stages must fail)
set -u; O=${1:?OUT}; mkdir -p "$O"; W=$(cd "$(dirname "$0")/../.." && pwd); bad=0; T=tb_pair_ctl_cdc
one() { # expect old phase drift seed
  iverilog -g2012 -s $T -P$T.OLD=$2 -P$T.PH0=$3 -P$T.DRIFT=$4 -P$T.SEED=$5 -o "$O/t.vvp" "$W/qwen_split/ot_pair_ctl_cdc.sv" "$W/test/qwen_split/$T.sv" || exit 2
  r=$(vvp -n "$O/t.vvp"); g=$(echo "$r" | grep -oE 'PAIR_CTL_(PASS|FAIL)' | tail -1); ok=OK; [ "$g" = "PAIR_CTL_$1" ] || { ok=UNEXPECTED; bad=1; }
  echo "$ok expect=$1 old=$2 phase=$3 drift=$4 | $(echo "$r" | grep -E '^LAT') | $(echo "$r" | grep -m1 -E '^ERR')"; }
for p in 0.02 0.12 0.25 0.37 0.5 0.62 0.75 0.87 0.98; do one PASS 0 $p 0.0 3; done
one PASS 0 0.02 0.95 5; one PASS 0 0.98 -0.95 7
one FAIL 1 0.5 0.0 3; one FAIL 1 0.02 0.95 5; one FAIL 1 0.98 -0.95 7
[ $bad = 0 ] && echo PAIR_CTL_BENCH_PASS || { echo PAIR_CTL_BENCH_FAIL; exit 1; }
