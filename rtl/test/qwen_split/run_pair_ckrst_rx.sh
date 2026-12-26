#!/bin/bash
# run_pair_ckrst_rx.sh OUTDIR : receiver of the forwarded clock and reset.  Every new case must pass; every control (today's
# synchronous relay, and the receiver with a flush count shorter than the die's chain) must fail.
set -u
W=$(cd "$(dirname "$0")/../.." && pwd); O=${1:?OUTDIR}; mkdir -p "$O"; bad=0; n=0; T="$W/test/qwen_split/tb_pair_ckrst_rx.sv"; R="$W/qwen_split/ot_pair_ckrst_rx.sv"
iverilog -g2012 -o "$O/new.vvp" "$R" "$T" || exit 2
iverilog -g2012 -DOLD -o "$O/old.vvp" "$T" || exit 2
sed 's/FLUSH = 512, SYNC/FLUSH = 40, SYNC/' "$T" > "$O/tb_short.sv"; grep -q 'FLUSH = 40' "$O/tb_short.sv" || exit 2
iverilog -g2012 -o "$O/short.vvp" "$R" "$O/tb_short.sv" || exit 2
one() { local g; g=$(timeout 60 vvp -n "$O/$1.vvp" "${@:3}" < /dev/null | tee -a "$O/log" | grep -oE 'PAIR_CKRST_(PASS|FAIL)'); n=$((n+1)); [ "$g" = "PAIR_CKRST_$2" ] || { bad=$((bad+1)); echo "UNEXPECTED $* got $g"; }; }
: > "$O/log"
for ph in 2 25 50 75 98; do for c in "0 0 0" "1 0 0" "0 1 0" "1 1 1" "0 0 1"; do read -r s l p <<< "$c"; one new PASS +PH=$ph +STOP=$s +LATE=$l +PULSE=$p; done; done
for c in "0 0" "1 0" "0 1"; do read -r s l <<< "$c"; one old FAIL +PH=50 +STOP=$s +LATE=$l; done
one short FAIL +PH=50
echo "CASES $n unexpected $bad"; [ $bad = 0 ] && echo PAIR_CKRST_BENCH_PASS || { echo PAIR_CKRST_BENCH_FAIL; exit 1; }
