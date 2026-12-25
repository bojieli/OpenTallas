#!/bin/bash
# run_pcsplit_ld.sh WORKDIR [JOBS]: landing delay LD of a kv3_pc group with the bound split cores (tb_kv_pcsplit_ld.sv).
# Three builds: normal group and chain-end group with LDX 1, normal group with today's tile file (LDX 0).
# Every row states what must happen; the last line is PCSPLIT-LD PASS or FAIL, exit 1 on any row that differs.
set -u
W=$(mkdir -p "${1:?WORKDIR}" && cd "$1" && pwd); J=${2:-8}
B=$(cd "$(dirname "$0")" && pwd); R=$(cd "$B/../../.." && pwd)
V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
T=$R/rtl/qwen_sys/static_kv_die_20261017/qkd_kvs_tiles_hroot_ff_k_hl_mu_ba_n32_pj_nc32
CAL=${CAL:-$R/rtl/qwen_sys/static_kv_20261014/qkd_kv_landing_cal.sv}
python3 -I "$B/pcsplit_ld_prep.py" "$W/src" || exit 1
build(){ n=$1; tile=$2; shift 2
  "$V" --binary -j "$J" --timing -Wno-fatal -Wno-lint -Wno-style -Wno-MULTIDRIVEN -Wno-WIDTH -Wno-BLKANDNBLK --top-module tb \
    -Mdir "$W/$n" -o Vtb "$@" "$B/tb_kv_pcsplit_ld.sv" "$tile" "$R/physical/die_plan/qwen_kvsys/bind/kv45/group_r2c_native.sv" \
    "$CAL" "$W/src/lib.sv" "$W/src/cores.sv" "$R/rtl/model/hbm_pc40_native_sim_20261003/ot_sram_1r1w_128x256_m1_r2c2_sim.sv" \
    > "$W/$n.log" 2>&1 || { echo "BUILD FAIL $n"; grep %Error "$W/$n.log" | head; exit 1; }; }
build normal "${T}_ldx.sv" || exit 1
build head "${T}_ldx.sv" -DHEAD || exit 1
build today "$T.sv" || exit 1
bad=0; rows=0
# case BUILD WANT GO BACK LD [plusargs]; WANT = OK, or the four landing fault bits of core 0..3 in the K pass (x = not checked)
case_(){ local b want go ba ld g o v k r; b=$1; want=$2; go=($3); ba=($4); ld=$5; shift 5; g=1; [ "$b" = head ] && g=4
  o=$(timeout 600 "$W/$b/Vtb" +DIR="$W/src/g$g" +GROUP=$g +LD="$ld" +DO0=${go[0]} +DO1=${go[1]} +DO2=${go[2]} +DO3=${go[3]} \
      +DI0=${ba[0]} +DI1=${ba[1]} +DI2=${ba[2]} +DI3=${ba[3]} "$@" 2>&1 | grep -E '^RUN|%Error|%Fatal' | head -1)
  v=$(echo "$o" | awk '{print $NF}'); k=$(echo "$o" | sed -n 's/.*core 0..3 K \([01x]*\) V.*/\1/p'); r=WRONG
  if [ "$want" = OK ]; then [ "$v" = OK ] && r=as-expected
  elif [ "$v" = FAULT ]; then [[ "$k" == ${want//x/?} ]] && r=as-expected; fi
  rows=$((rows+1)); [ "$r" = WRONG ] && bad=$((bad+1)); echo "$r want $want | $b $* ${o:-no output}"; }
for b in normal head; do
  echo "== $b group, 3 + 3 stages"
  case_ $b OK "3 3 3 3" "3 3 3 3" 10
  case_ $b 1111 "3 3 3 3" "3 3 3 3" 9
  case_ $b 1111 "3 3 3 3" "3 3 3 3" 11
  echo "== $b group, one core with one stage more or less"
  for q in 0 1 2 3; do for d in 2 4; do
    a=(3 3 3 3); a[$q]=$d; f=(0 0 0 0); f[$q]=1; w=$(IFS=; echo "${f[*]}")
    case_ $b $w "3 3 3 3" "${a[*]}" 10; case_ $b $w "${a[*]}" "3 3 3 3" 10; done; done
  echo "== $b group, every LD 4..16 with equal cores, and one off"
  for n in 0 1 2 3 4 5 6 7 8 9 10 11 12; do a=$((n/2)); c=$((n-a)); ld=$((n+4))
    case_ $b OK "$a $a $a $a" "$c $c $c $c" $ld
    case_ $b 1111 "$a $a $a $a" "$c $c $c $c" $((ld-1)); [ $ld -lt 16 ] && case_ $b 1111 "$a $a $a $a" "$c $c $c $c" $((ld+1)); done
  echo "== $b group, blk_go of the split cores one cycle late: must differ from the core before the split"
  case_ $b xxxx "3 3 3 3" "3 3 3 3" 10 +GOE=1
done
echo "== today's tile file (LDX 0)"
case_ today OK "2 2 2 2" "2 2 2 2" 8
case_ today 1111 "3 3 3 3" "3 3 3 3" 10
case_ today 1111 "6 6 6 6" "6 6 6 6" 16
echo "PCSPLIT-LD $([ $bad = 0 ] && echo PASS || echo FAIL): $rows rows, $bad not as expected"
[ $bad = 0 ]
