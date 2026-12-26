#!/bin/bash
# Two-clock linked bench of the pair link (tb_qwen_d2d_elastic_2ck.sv).  Usage: run_d2d_elastic_2ck.sh OUT [DEPTH] [SLACK] ; JOBS parallel
# Matrix: package edges -2..+3 x KV station error x phase x drift with OT_PAIR_ELASTIC, and the fixed-date receive as red control.
# OUT/cases.tsv holds one row a case.  Exit 0: every elastic point passes and every control fails.
set -u
OUT=$(mkdir -p "${1:?OUT}" && cd "$1" && pwd); DEPTH=${2:-default}; S=${3:-5}; JOBS=${JOBS:-8}; KNS=${KNS:-"-2 -1 0 1 2"}
W=$(cd "$(dirname "$0")/../.." && pwd); R=$(cd "$W/.." && pwd); T=tb_qwen_d2d_elastic_2ck; Q="$W/qwen_sys/split_20261014"
SRC=("$Q/ot_qwen_crc_parallel.sv" "$Q/ot_qwen_static_slot_link.sv" "$Q/ot_qwen_slot_land.sv" "$Q/ot_qkvd_d2d_llr.sv" "$Q/qkd_native_attention_record.sv"
 "$W/qwen_sys/d2d_static_20261015/ot_qwen_d2d_static.sv" "$W/qwen_sys/d2d_static_20261015/ot_qwen_d2d_services.sv"
 "$R/physical/qwen_kv_die_phy/ot_qkvd_ucie_x64_phy/ot_qkvd_ucie_x64_phy_model.sv"
 "$R/physical/asap7_memory_macros_v2/ot_sram_1r1w_64x512_m1_r2c2/ot_sram_1r1w_64x512_m1_r2c2.v" "$W/qwen_split/ot_pair_ctl_cdc.sv" "$W/test/qwen_split/$T.sv")
rm -f "$OUT"/*.row
for p in 7 $((7+S)); do python3 "$R/tools/qwen_split/d2d_link_calendar.py" --out "$OUT/cal$p" --txl 6 --phy "$p" > "$OUT/cal$p.log" || exit 2; done
one() { # name defs PHY PKG KN PH0 DRIFT expect
  local v="$OUT/$1.vvp" r g ok=OK
  # shellcheck disable=SC2086
  iverilog -g2012 -DOT_MEM_NO_INIT $2 -s $T -P$T.TXL=6 -P$T.PHY=$3 -P$T.KN0=2 -P$T.PKG=$4 -P$T.KN=$5 -P$T.PH0=$6 -P$T.DRIFT=$7 \
    -P$T.CALDIR=\"$OUT/cal$3\" -o "$v" "${SRC[@]}" 2> "$OUT/$1.log" || { printf '%s\tBUILD-FAIL\n' "$1" > "$OUT/$1.row"; return; }
  r=$(timeout ${CASE_S:-900} vvp -n "$v" 2>&1 < /dev/null); rm -f "$v" "$OUT/$1.log"
  g=$(echo "$r" | grep -oE 'D2D_ELASTIC2CK_(PASS|FAIL)' | tail -1); g=${g##*_}; [ "$g" = "$8" ] || ok=UNEXPECTED
  printf '%s\tpkg=%s\tkn=%s\tphase=%s\tdrift=%s\texpect=%s\tgot=%s\t%s\t%s\n' "$1" "$4" "$5" "$6" "$7" "$8" "$g" "$ok" \
    "$(echo "$r" | grep '^ELASTIC2CK' | sed 's/.*window/window/')" > "$OUT/$1.row"; }
go() { one "$@" & while [ "$(jobs -rp | wc -l)" -ge "$JOBS" ]; do wait -n; done; }
E="-DOT_PAIR_ELASTIC"      # DEPTH "default" = the value in ot_qwen_slot_land.sv, no define
if [ "$DEPTH" = default ]; then DEPTH="$(sed -n 's/^ *`define OT_PAIR_ELASTIC_DEPTH //p' "$Q/ot_qwen_slot_land.sv") (RTL default)"; else E="$E -DOT_PAIR_ELASTIC_DEPTH=$DEPTH"; fi
 PH=("0.02 0" "0.25 0" "0.5 0" "0.75 0" "0.98 0" "0.02 0.95" "0.98 -0.95"); n=0
for k in -2 -1 0 1 2 3; do for kn in $KNS; do for x in "${PH[@]}"; do read -r a b <<< "$x"
  n=$((n+1)); go "on_p${k}_k${kn}_ph${a}_d$b" "$E" $((7+S)) "$k" "$kn" "$a" "$b" PASS; done; done; done
for k in -1 0 1; do for x in "0.5 0" "0.02 0.95"; do read -r a b <<< "$x"
  n=$((n+1)); go "off_p${k}_ph${a}_d$b" "" 7 "$k" 0 "$a" "$b" FAIL; done; done
wait
cat "$OUT"/*.row > "$OUT/cases.tsv"; m=$(wc -l < "$OUT/cases.tsv"); u=$(grep -vc $'\tOK\t' "$OUT/cases.tsv")
echo "ELASTIC2CK_CASES $m of $n depth $DEPTH slack $S unexpected $u"
if [ "$m" = "$n" ] && [ "$u" = 0 ]; then echo ELASTIC2CK_BENCH_PASS; exit 0; fi
grep -v $'\tOK\t' "$OUT/cases.tsv" | cut -f2,3,4,5,7,9 | head -80; echo ELASTIC2CK_BENCH_FAIL; exit 1
