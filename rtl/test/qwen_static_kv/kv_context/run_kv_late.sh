#!/bin/bash
# run_kv_late.sh WORKDIR : a K / V word that reaches a PC core after its layer (or for another user) raises the command fault.
# Same bench and sources as run_kv_context.sh; the check is in rf_kv4_static_window.py.  Every row states what must happen:
#   none = no command fault and every row read is right, quiet = no command fault (the bench forces the word past the endpoint that
#   would take its answer), fault = command fault.  Last line KV-LATE PASS or FAIL, exit 1 on any other result.  JOBS = parallel runs.
set -u
W=$(mkdir -p "${1:?WORKDIR}" && cd "$1" && pwd); J=${JOBS:-32}
B=$(cd "$(dirname "$0")" && pwd); R=$(cd "$B/../../../.." && pwd); L=$R/rtl/qwen_sys/static_kv_20261014
V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}; export OBJCACHE= W
python3 "$B/ctx_prep.py" src "$W" || exit 1
# the red controls: the check taken out, half of it, or with one of its conditions missing; mu0 = cores without users
python3 - "$W" <<'P' || exit 1
import sys
w = sys.argv[1]; s = open(f'{w}/new.sv').read()
for n, a, b in (('off', "if(lw_bad)f_cmd<=1'b1;", ''), ('nolayer', "lw_row[6:0] != {1'b1, lw_run[5:0]}", "1'b0"),
                ('nouser', '(lw_run[8] && lw_row[8:7] != lw_run[7:6])', "1'b0"),
                ('noowner', 'c_v && c_d[285] && static_owner_q', 'c_v && c_d[285]'),
                ('reads', 'c_v && c_d[285] && static_owner_q', 'c_v && static_owner_q'), ('mu0', '.MU(1)', '.MU(0)')):
    if s.count(a) != 2:
        sys.exit(f'{n}: found {s.count(a)} times, not once per core form')
    open(f'{w}/{n}.sv', 'w').write(s.replace(a, b))
P
build(){ n=$1; form=$2; shift 2
  "$V" --binary -j 4 --timing -O3 -Wno-fatal -Wno-lint -Wno-style -Wno-MULTIDRIVEN -Wno-WIDTH -Wno-TIMESCALEMOD --top-module tb "$@" \
    -Mdir "$W/$n" -o Vtb "$B/tb_kv_context.sv" "$B/../kv_window/hbm_cmd_chk.sv" "$W/$form.sv" "$W/lib.sv" \
    "$R/rtl/qwen_sys/static_kv_die_20261017/qkd_kvs_tiles_hroot_ff_k_hl_mu_ba_n32_pj_nc32_ldx.sv" \
    "$L/qkd_kv_static_writer.sv" "$L/qkd_kv_landing_cal.sv" "$R/physical/die_plan/qwen_kvsys/bind/kv45/group_r2c_native.sv" \
    "$R/rtl/model/hbm_pc40_native_sim_20261003/ot_sram_1r1w_128x256_m1_r2c2_sim.sv" > "$W/$n.log" 2>&1 || { echo "BUILD FAIL $n"; grep %Error "$W/$n.log" | head; return 1; }; }
p=(); for n in new off nolayer nouser noowner reads mu0; do build $n $n & p+=($!); done; build head new -DHEAD & p+=($!)
for x in "${p[@]}"; do wait "$x" || exit 1; done
for g in 1 4; do python3 "$B/ctx_prep.py" words "$W/g$g" $g 335 1398 0 2 1 8 || exit 1; done
T=$W/cases.txt; : > "$T"
c(){ local want=$1 name=$2 bld=$3 a="+DIR=$W/g1 +GROUP=1 +CK=314 +CV=300"; shift 3; [ $bld = head ] && a="+DIR=$W/g4 +GROUP=4 +CK=302 +CV=288"
  case "$*" in *TT=*) ;; *) a="$a +TT=1000 +LAY=3 +TOK=1";; esac; echo "$want $name $bld $a +DG=335 +VG=1398 $*" >> "$T"; }
# layers start 3,000 edges apart; a word reaches the core 19 edges after the time given here (+WAT), its second half 12 later
for b in new head; do
  c none all_$b $b
  for w in 18 24 30 60 200 460 610 1000 1700 1750 2500 2900 2940 2960; do c none legal${w}_$b $b +WL=1 +WAT=$w; done
  for w in 2980 2984 2988 2992 2996 3000 3004 3005 3006 3007 3008 3010 3020 3400 5000; do c fault late${w}_$b $b +WL=1 +WAT=$w; done
  for u in 0 1 2 3; do c none user${u}_$b $b +U=$u; for d in 1 2 3; do c fault user${u}for$(((u+d)%4))_$b $b +U=$u +WL=1 +WU=$d; done; done
  c none users2_$b $b +US=2 +TOK=4 +LAY=2 +TT=7000; c none users4_$b $b +US=4 +TOK=8 +LAY=2 +TT=7000
  for e in 100 300 340 500 700 1500 1730 1760 2100 2800; do c quiet read${e}_$b $b +WL=1 +EMB=$e; done
  c quiet boot_$b $b +WL=1 +BOOTW=1
done
for u in 1 2 3; do c quiet mu0_user$u mu0 +U=$u +WL=1 +WU=$((4-u)); done; c fault mu0_late mu0 +WL=1 +WAT=3400
# controls: with the check changed the result has to change
c quiet off_late off +WL=1 +WAT=3400; c quiet off_user off +U=0 +WL=1 +WU=1; c quiet nolayer_late nolayer +WL=1 +WAT=3400
c quiet nouser_user nouser +U=0 +WL=1 +WU=1; c fault noowner_boot noowner +WL=1 +BOOTW=1; c fault reads_read reads +WL=1 +EMB=500
one(){ read -r want name bld args <<< "$1"; timeout 1500 "$W/$bld/Vtb" $args < /dev/null > "$W/$name.out" 2>&1
  l=$(grep -m1 ^CTX "$W/$name.out"); f=$(grep -m1 "^COMMAND FAULT" "$W/$name.out"); r=WRONG
  case $want in none) [ -z "$f" ] && [[ $l == "CTX PASS"* ]] && r=as-expected;; quiet) [ -z "$f" ] && [ -n "$l" ] && r=as-expected;; fault) [ -n "$f" ] && r=as-expected;; esac
  echo "$r want $want $name | ${f:-no command fault} | ${l:-no output}"; }
export -f one; xargs -a "$T" -d '\n' -P "$J" -I{} bash -c 'one "$1"' _ {} | sort -k4,4V > "$W/result.txt"; cat "$W/result.txt"
n=$(wc -l < "$T"); bad=$((n-$(grep -c ^as-expected "$W/result.txt")))
echo "KV-LATE $([ $bad = 0 ] && echo PASS || echo FAIL): $n rows, $bad not as expected"; [ $bad = 0 ]
