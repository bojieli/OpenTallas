#!/bin/bash
# PAIR-ELASTIC 12-06: component bench of the latency-insensitive pair-link receive.  Usage: run_d2d_elastic.sh OUT [quick]
# Matrix (iverilog, seconds per point): package edges PKG -2..+3 x KV-side station depth error KN -2..+3 at compiled slack S,
# every point judged against the arrival window; the fixed-date receive (define off) as control; mutants.
# S = slack compiled into the calendars: compiled link latency PHY = macro 5 + KV stations KN0 2 + S.
# JOBS cases in parallel (default 16; about 45 s of one core each).  Rows in OUT/cases.tsv; exit 0 = every case as expected.
set -u
OUT=$(mkdir -p "${1:?OUT}" && cd "$1" && pwd); MODE=${2:-full}
W=$(cd "$(dirname "$0")/../.." && pwd); R=$(cd "$W/.." && pwd)
TXL=6; PHYM=5; KN0=2
JOBS=${JOBS:-16}
SRC=("$W/qwen_sys/split_20261014/ot_qwen_crc_parallel.sv" "$W/qwen_sys/split_20261014/ot_qwen_static_slot_link.sv"
 "$W/qwen_sys/split_20261014/ot_qwen_slot_land.sv"
 "$W/qwen_sys/split_20261014/ot_qkvd_d2d_llr.sv" "$W/qwen_sys/split_20261014/qkd_native_attention_record.sv"
 "$W/qwen_sys/d2d_static_20261015/ot_qwen_d2d_static.sv" "$W/qwen_sys/d2d_static_20261015/ot_qwen_d2d_services.sv"
 "$R/physical/qwen_kv_die_phy/ot_qkvd_ucie_x64_phy/ot_qkvd_ucie_x64_phy_model.sv"
 "$R/physical/asap7_memory_macros_v2/ot_sram_1r1w_64x512_m1_r2c2/ot_sram_1r1w_64x512_m1_r2c2.v"
 "$W/test/qwen_split/tb_qwen_d2d_elastic.sv")
sha256sum "${SRC[@]}" "$R/tools/qwen_split/d2d_link_calendar.py" > "$OUT/source.sha256"
: > "$OUT/cases.tsv"; NAMES=()
for s in 0 1 5 8 24; do phy=$((PHYM+KN0+s))
  python3 "$R/tools/qwen_split/d2d_link_calendar.py" --out "$OUT/cal$phy" --txl $TXL --phy $phy > "$OUT/cal$phy.log" || exit 2
done
one() { NAMES+=("$1"); one_job "$@" & while [ "$(jobs -rp | wc -l)" -ge "$JOBS" ]; do wait -n; done; }
# one case: name defs S PKG KN EMUT MUT BADLAYER expect(PASS|FAIL) [regex on the ELASTIC line: first fault causes]
one_job() {
  local n=$1 defs=$2 s=$3 pkg=$4 kn=$5 emut=$6 mut=$7 bl=$8 exp=$9 cause=${10:-}
  local d="$OUT/$n" phy=$((PHYM+KN0+s)); mkdir -p "$d"
  T=tb_qwen_d2d_elastic
  iverilog -g2012 -DOT_MEM_NO_INIT $defs -s $T -P$T.MUT=$mut -P$T.TXL=$TXL -P$T.PHY=$phy -P$T.PHYM=$PHYM -P$T.KN0=$KN0 \
    -P$T.KN=$kn -P$T.PKG=$pkg -P$T.EMUT=$emut -P$T.BAD_LAYER=$bl -P$T.CALDIR=\"$OUT/cal$phy\" -o "$d/tb.vvp" "${SRC[@]}" > "$d/build.log" 2>&1 \
    || { printf '%s\tBUILD-FAIL\t%s\n' "$n" "$(head -3 "$d/build.log" | tr '\n\t' '  ')" > "$OUT/$n.row"; return; }
  vvp -n "$d/tb.vvp" > "$d/run.log" 2>&1 || true
  local got=FAIL; grep -q '^D2D_ELASTIC_PASS' "$d/run.log" && got=PASS
  local line; line=$(grep '^ELASTIC ' "$d/run.log" | tail -1); local fr; fr=$(grep '^frames' "$d/run.log" | tail -1)
  local ok=OK; [ "$got" = "$exp" ] || ok=UNEXPECTED
  if [ -n "$cause" ] && ! echo "$line" | grep -Eq "$cause"; then ok=UNEXPECTED-CAUSE; fi
  printf '%s\tS=%s\tPKG=%s\tKN=%s\tEMUT=%s\tMUT=%s\texpect=%s\tgot=%s\t%s\t%s\t%s\n' "$n" "$s" "$pkg" "$kn" "$emut" "$mut" "$exp" "$got" "$ok" "$line" "$fr" > "$OUT/$n.row"
  rm -f "$d/tb.vvp"
}
win() { # S PKG KN -> PASS when both directions arrive no later than the read
  local a=$(( $1 - $3 - $2 )) b=$(( $1 - $3 + $2 )); if [ $a -ge 0 ] && [ $b -ge 0 ]; then echo PASS; else echo FAIL; fi; }
E="-DOT_PAIR_ELASTIC"
# 1. define OFF (fixed-date receive, today's logic): matched passes, +-1 anything fails = the zero tolerance
one off_matched "" 0 0 0 0 0 4 PASS
one off_pkg_p1 "" 0 1 0 0 0 99 FAIL
one off_pkg_m1 "" 0 -1 0 0 0 99 FAIL
one off_kn_p1 "" 0 0 1 0 0 99 FAIL
one off_early1 "" 1 0 0 0 0 99 FAIL
# 2. define ON, image compiled with NO slack (today's image): matched passes on the bypass, late arrivals are refused
one on_s0_matched "$E" 0 0 0 0 0 4 PASS
one on_s0_pkg_p1 "$E" 0 1 0 0 0 99 FAIL 'first fault K 04'
one on_s0_pkg_m1 "$E" 0 -1 0 0 0 99 FAIL 'C 04 at'
# 3. define ON, slack compiled: package x KV depth matrix, each point against the arrival window
for s in 5 8; do for pkg in -2 -1 0 1 2 3; do for kn in -2 -1 0 1 2 3; do
  if [ "$MODE" = quick ]; then { [ $s = 5 ] && [ $kn = 0 ]; } || continue; fi
  one "on_s${s}_p${pkg}_k${kn}" "$E" $s $pkg $kn 0 0 4 "$(win $s $pkg $kn)"
done; done; done
# 4. smaller stores (alias tag path) and a deep-early point (24 edges early: more than 16 frames resident in the 32-beat burst)
one on_d16_s5_p2_k1 "$E -DOT_PAIR_ELASTIC_DEPTH=16" 5 2 1 0 0 4 PASS
one on_d32_s5_p-2_k-2 "$E -DOT_PAIR_ELASTIC_DEPTH=32" 5 -2 -2 0 0 4 PASS
one on_d64_s24_p0_k0 "$E -DOT_PAIR_ELASTIC_DEPTH=64" 24 0 0 0 0 4 PASS
one slot_overwrite_d16_s24 "$E -DOT_PAIR_ELASTIC_DEPTH=16" 24 0 0 0 0 99 FAIL 'first fault K 08'
# 5. mutants with the define ON at slack 5 (all must abort; cause bit of the KV receiver: 01 CRC, 02 format / epoch /
#    slot order, 04 read before arrival, 08 overwrite; the overwrite cause itself is the 16-entry deep-early case above)
one mut_stale_epoch "$E" 5 0 0 6 0 99 FAIL 'first fault K 02'
one mut_slot_renumbered "$E" 5 0 0 7 0 99 FAIL 'first fault K 02'
one mut_dropped "$E" 5 0 0 8 0 99 FAIL 'first fault K 02'
one mut_bad_crc "$E" 5 0 0 9 0 99 FAIL 'first fault K 01'
one mut_duplicate "$E" 5 0 0 10 0 99 FAIL 'first fault K 02 at rel 5[0-9]'
one mut_wslot "$E" 5 1 -1 0 1 99 FAIL
one mut_demux "$E" 5 1 -1 0 2 99 FAIL
one mut_late_producer "$E" 5 1 -1 0 3 99 FAIL
wait
for n in "${NAMES[@]}"; do cat "$OUT/$n.row" 2>/dev/null || printf '%s\tNO-RESULT\n' "$n"; done > "$OUT/cases.tsv"
N=$(wc -l < "$OUT/cases.tsv"); U=$(grep -c -v $'\tOK\t' "$OUT/cases.tsv" || true)
echo "ELASTIC_CASES $N unexpected $U"
if [ "$N" = "${#NAMES[@]}" ] && [ "$U" = 0 ]; then echo D2D_ELASTIC_BENCH_PASS; else grep -v $'\tOK\t' "$OUT/cases.tsv" | cut -c1-400; echo D2D_ELASTIC_BENCH_FAIL; exit 1; fi
