#!/bin/bash
# run_pair_boot_hold.sh OUTDIR : first link epoch against the ROM die's reset release.  Controls that must fail: the direct request of
# today (both orders in which the strobe meets a die in reset) and a hold shorter than the ROM die's release time.
set -u
W=$(cd "$(dirname "$0")/../.." && pwd); O=${1:?OUTDIR}; mkdir -p "$O"; bad=0; n=0
F=("$W/qwen_split/ot_pair_ckrst_rx.sv" "$W/qwen_split/ot_pair_ctl_cdc.sv" "$W/qwen_sys/d2d_static_20261015/ot_qwen_d2d_services.sv" "$W/test/qwen_split/tb_pair_boot_hold.sv")
H="$W/qwen_split/ot_pair_boot_hold.sv"
iverilog -g2012 -s tb_pair_boot_hold -o "$O/new.vvp" "$H" "${F[@]}" || exit 2
iverilog -g2012 -s tb_pair_boot_hold -DOLD -o "$O/old.vvp" "${F[@]}" || exit 2
sed 's/HOLD = 2048/HOLD = 600/' "$H" > "$O/short.sv"; grep -q 'HOLD = 600' "$O/short.sv" || exit 2
iverilog -g2012 -s tb_pair_boot_hold -o "$O/short.vvp" "$O/short.sv" "${F[@]}" || exit 2
one() { local g; g=$(timeout 60 vvp -n "$O/$1.vvp" "${@:3}" < /dev/null | tee -a "$O/log" | grep -oE 'PAIR_BOOT_(PASS|FAIL)'); n=$((n+1)); [ "$g" = "PAIR_BOOT_$2" ] || { bad=$((bad+1)); echo "UNEXPECTED $* got $g"; }; }
: > "$O/log"
for c in "100 3000 1 0" "100 3000 50 0" "3000 3000 1 0" "3400 3000 1 0" "5046 3000 1 0" "5047 3000 1 0" "5048 3000 1 0" "5049 3000 1 0" "5050 3000 3 0" "8000 3000 1 0" "100 3000 1 1" "3300 3000 1 1" "3710 3000 1 1"; do
  read -r q r l s <<< "$c"; one new PASS +REQ=$q +REL=$r +LEN=$l +SOFT=$s; done
for q in 100 3400 6000; do one new PASS +REQ=$q +REL=3000 +FULL=1; one new PASS +REQ=$q +REL=3000 +ROMONLY=1; done
one old PASS +REQ=7000 +REL=3000
one old FAIL +REQ=7000 +REL=3000 +FULL=1
one old FAIL +REQ=100 +REL=3000
one old FAIL +REQ=3400 +REL=3000
one short FAIL +REQ=100 +REL=3000
echo "CASES $n unexpected $bad"; [ $bad = 0 ] && echo PAIR_BOOT_BENCH_PASS || { echo PAIR_BOOT_BENCH_FAIL; exit 1; }
