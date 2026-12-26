#!/bin/bash
# component bench of ot_pair_ctl_cdc.sv.  Usage: run_pair_ctl_cdc.sh OUT ; exit 0 = every case as expected.
# Must fail: OLD (today's plain delay stages) and five wrong versions of the source, each made here by one replacement.
set -u; O=${1:?OUT}; mkdir -p "$O"; W=$(cd "$(dirname "$0")/../.." && pwd); bad=0; n=0; T=tb_pair_ctl_cdc; GOOD="$W/qwen_split/ot_pair_ctl_cdc.sv"; V=$GOOD
one() { # expect old phase drift seed
  iverilog -g2012 -s $T -P$T.OLD=$2 -P$T.PH0=$3 -P$T.DRIFT=$4 -P$T.SEED=$5 -o "$O/t.vvp" "$V" "$W/test/qwen_split/$T.sv" || exit 2
  r=$(vvp -n "$O/t.vvp"); g=$(echo "$r" | grep -oE 'PAIR_CTL_(PASS|FAIL)' | tail -1); ok=OK; [ "$g" = "PAIR_CTL_$1" ] || { ok=UNEXPECTED; bad=1; }; n=$((n+1))
  echo "$ok expect=$1 $(basename "$V" .sv) old=$2 phase=$3 drift=$4 | $(echo "$r" | grep -E '^LAT') | $(echo "$r" | grep -m1 -E '^ERR')"; }
for p in 0.02 0.12 0.25 0.37 0.5 0.62 0.75 0.87 0.98; do one PASS 0 $p 0.0 3; done
one PASS 0 0.02 0.95 5; one PASS 0 0.98 -0.95 7
one FAIL 1 0.5 0.0 3; one FAIL 1 0.02 0.95 5; one FAIL 1 0.98 -0.95 7
wrong() { # name sed-expression : the wrong version must differ from the source, and must fail
  V="$O/$1.sv"; sed -E "$2" "$GOOD" > "$V"; cmp -s "$GOOD" "$V" && { echo "UNEXPECTED $1: nothing replaced"; bad=1; return; }; one FAIL 0 0.5 0.0 3; }
wrong rx_edge_at_stage1 's/rise = sync_r\[SYNC-1\]/rise = sync_r[0]/; s/seen   <= sync_r\[SYNC-1\]/seen   <= sync_r[0]/; s/reg \[D-SYNC-1:0\] p/reg [D-SYNC+1:0] p/; s/\(D - SYNC\)'"'"'/(D - SYNC + 2)'"'"'/; s/q\[b\] = p\[D-SYNC-1\]/q[b] = p[D-SYNC+1]/'
wrong rx_one_stage_early 's/q\[b\] = p\[D-SYNC-1\]/q[b] = p[D-SYNC-2]/'
wrong rx_one_stage_late 's/reg \[D-SYNC-1:0\] p/reg [D-SYNC:0] p/; s/\(D - SYNC\)'"'"'/(D - SYNC + 1)'"'"'/; s/q\[b\] = p\[D-SYNC-1\]/q[b] = p[D-SYNC]/'
wrong tx_one_stage_late 's/reg \[W-1:0\] any;/reg [W-1:0] any, any_l;/; s/q <= any;/any_l <= any; q <= any_l;/'
wrong tx_held_2_cycles 's/(int i = D - 2; i <) D \+ HOLD - 2/\1 D/'
echo "CASES $n"; [ $bad = 0 ] && echo PAIR_CTL_BENCH_PASS || { echo PAIR_CTL_BENCH_FAIL; exit 1; }
