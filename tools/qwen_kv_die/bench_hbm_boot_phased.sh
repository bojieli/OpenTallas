#!/usr/bin/env bash
# KV-PC-HUB 12-05: equivalence bench for the opt-in phased boot self-test (define OT_BOOT_PHASED, OT_BOOT_PHASE_N=2|4).
#   bench_hbm_boot_phased.sh OUT_DIR
# Builds the default qkd_hbm_boot_pc and the phased one (N=2, N=4), runs the same scenarios (good / corrupt every phase /
# corrupt phase0 / corrupt phase1 / UE / controller error / stalled endpoint, latency 1 and 4) and requires identical
# done/ok/cause/write/read results.  A mutant (OT_BOOT_PHASED_MUT: skip the second pattern phase) must DIFFER.
# Prints PASS (rc 0) or FAIL (rc 1).  Equivalence is simulation-only (formal proof PENDING).
set -u
OUT=${1:?OUT_DIR}; mkdir -p "$OUT"
R=$(cd "$(dirname "$0")/../.." && pwd)
SRC=$R/rtl/qwen_sys/split_20261014/qkd_hbm_boot_pc.sv; TB=$R/rtl/test/qwen_kv_die/tb_qkd_hbm_boot_phased.sv
run() { # tag defines...
  local tag=$1; shift
  iverilog -g2012 -o "$OUT/$tag.vvp" "$@" "$SRC" "$TB" > "$OUT/$tag.build.log" 2>&1 || { cat "$OUT/$tag.build.log"; echo "FAIL build $tag"; exit 1; }
  vvp "$OUT/$tag.vvp" | grep -E '^(RES|LAT)' > "$OUT/$tag.res"
}
run ref
run n2 -DOT_BOOT_PHASED -DOT_BOOT_PHASE_N=2
run n4 -DOT_BOOT_PHASED -DOT_BOOT_PHASE_N=4
run mut -DOT_BOOT_PHASED -DOT_BOOT_PHASE_N=2 -DOT_BOOT_PHASED_MUT
rc=0
[ "$(grep -c '^RES' "$OUT/ref.res")" = 16 ] || { echo "FAIL ref scenario count"; rc=1; }
grep -q 'good done=1 ok=1 cause=0' "$OUT/ref.res" || { echo "FAIL ref good"; rc=1; }
grep -q 'stall done=1 ok=0 cause=2' "$OUT/ref.res" || { echo "FAIL ref stall"; rc=1; }
for t in n2 n4; do
  if diff -q "$OUT/ref.res" "$OUT/$t.res" >/dev/null; then echo "PASS equal ref==$t"; else echo "FAIL ref!=$t"; diff "$OUT/ref.res" "$OUT/$t.res" | head; rc=1; fi
done
if diff -q "$OUT/ref.res" "$OUT/mut.res" >/dev/null; then echo "FAIL mutant NOT detected"; rc=1; else echo "PASS mutant detected"; fi
[ $rc = 0 ] && echo "PASS qkd_hbm_boot_pc phased equivalence (N=2,N=4; mutant caught)" || echo "FAIL qkd_hbm_boot_pc phased"
exit $rc
