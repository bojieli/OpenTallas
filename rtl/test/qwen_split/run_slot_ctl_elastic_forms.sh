#!/bin/bash
# PAIR-ELASTIC 12-06: every slot-control form with the latency-insensitive receive against the base form and a scoreboard
# (tb_slot_ctl_elastic_forms.sv), 64 entries because the leads go up to 60.  Usage: run_slot_ctl_elastic_forms.sh OUT     (iverilog; JOBS cases in parallel; EXTRA="-DNAME": more defines, e.g. -DOT_KV_SYSC_WEST_ABORT_CRC_EARLY)
set -u
OUT=$(mkdir -p "${1:?OUT}" && cd "$1" && pwd); JOBS=${JOBS:-12}
W=$(cd "$(dirname "$0")/../.." && pwd); S=$W/qwen_sys/split_20261014; D=$W/qwen_sys/d2d_static_20261015
SRC=("$S/ot_qwen_crc_parallel.sv" "$S/ot_qwen_static_slot_link.sv" "$S/ot_qwen_slot_land.sv" "$D/ot_qwen_d2d_safe5.sv"
 "$D/ot_qwen_d2d_safe7.sv" "$D/ot_qwen_d2d_safe_fo.sv" "$D/ot_qwen_d2d_sfm.sv" "$D/ot_qwen_d2d_sfm3.sv"
 "$W/test/qwen_split/tb_slot_ctl_elastic_forms.sv")
sha256sum "${SRC[@]}" > "$OUT/source.sha256"
T=tb_slot_ctl_elastic_forms; NAMES=()
one_job() { # name seed lead mut expect-cause-regex
  local n=$1 d="$OUT/$1"; mkdir -p "$d"
  iverilog -g2012 ${EXTRA:-} -DOT_PAIR_ELASTIC -DOT_PAIR_ELASTIC_DEPTH=64 -s $T -P$T.SEED=$2 -P$T.LEAD=$3 -P$T.MUT=$4 -o "$d/tb.vvp" "${SRC[@]}" > "$d/build.log" 2>&1 \
    || { printf '%s\tBUILD-FAIL\t%s\n' "$n" "$(grep -m2 -i error "$d/build.log" | tr '\n\t' '  ')" > "$OUT/$n.row"; return; }
  vvp -n "$d/tb.vvp" > "$d/run.log" 2>&1 || true; rm -f "$d/tb.vvp"
  local got=FAIL; grep -q '^FORMS_PASS' "$d/run.log" && got=PASS
  local line; line=$(grep '^FORMS ' "$d/run.log" | tail -1); local ok=OK
  [ "$got" = PASS ] || ok=UNEXPECTED
  if [ -n "${5:-}" ] && ! echo "$line" | grep -Eq "$5"; then ok=UNEXPECTED-CAUSE; fi
  printf '%s\t%s\t%s\t%s\n' "$n" "$got" "$ok" "$line" > "$OUT/$n.row"
}
one() { NAMES+=("$1"); one_job "$@" & while [ "$(jobs -rp | wc -l)" -ge "$JOBS" ]; do wait -n; done; }
for seed in 1 2 3 4; do one clean_lead40_s$seed $seed 40 0 'delivered 400 '; done
one clean_lead0 5 0 0 'delivered 400 '
one clean_lead60 6 60 0 'delivered 400 '
one mut_read_before_arrival 7 20 1 'cause 04'
one mut_bad_crc 7 20 2 'cause 01'
for seed in 1 3 5; do one mut_bad_crc_s$seed $seed 40 2 "cause 01"; done      # the bad frame arrives in a cycle without a read
one mut_stale_epoch 7 20 3 'cause 02'
one mut_duplicate 7 20 4 'cause 02'
one mut_dropped 7 20 5 'cause 0[24]'
one mut_renumbered 7 20 6 'cause 02'
wait
for n in "${NAMES[@]}"; do cat "$OUT/$n.row" 2>/dev/null || printf '%s\tNO-RESULT\n' "$n"; done > "$OUT/cases.tsv"
cut -c1-260 "$OUT/cases.tsv"
U=$(grep -c -v $'\tOK\t' "$OUT/cases.tsv" || true)
if [ "$U" = 0 ]; then echo SLOT_CTL_FORMS_PASS; else echo SLOT_CTL_FORMS_FAIL; exit 1; fi
