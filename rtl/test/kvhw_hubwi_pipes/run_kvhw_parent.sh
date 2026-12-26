#!/bin/bash
# KVT-HUBWI: reset relay / station bench on the generated parent, base and six broken variants.  usage: run_kvhw_parent.sh ROOT OUT
set -u
ROOT=$(cd "${1:?root}" && pwd); OUT=${2:?out}; mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd)
V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
B=${KVHW_BIND:-$ROOT/physical/die_plan/qwen_kvsys/bind/kv_host_wi}; H=$ROOT/rtl/test/kvhw_hubwi_pipes
run() { c=$1; m=$1; [ $c = base ] && m=""; D=$OUT/$c
  python3 -I "$H/gen_kvhw_parent_tb.py" "$B" "$D" $m || return 1
  "$V" --binary --timing -O1 --public-flat-rw -Wno-fatal -Wno-lint -Wno-style -Wno-MULTIDRIVEN -Wno-UNOPTFLAT -Wno-WIDTH -Wno-PINMISSING \
    --top-module tb_kvhw_parent -Mdir "$D/obj" -j 4 -o sim "$D/tb.sv" "$D/stubs.sv" "$D/parent_mut.sv" "$ROOT/rtl/physical/ot_fdi_join2.sv" "$ROOT/rtl/link/ot_link_afifo.sv" \
    "$ROOT/rtl/qwen_sys/reset_tree_20261013/qkd_hubwi_rst_glue.sv" "$ROOT/rtl/qwen_sys/reset_tree_20261013/qkd_hubwi_token_lock.sv" \
    "$ROOT/rtl/qwen_sys/ot_qwen_sys_rst_seq.sv" "$ROOT/rtl/lib/ot_reset_sync.sv" "$ROOT/rtl/qwen_sys/reset_tree_20261013/ot_qwen_rst_root.sv" > "$D/build.log" 2>&1 \
    || { echo "KVHW_PARENT $c: BUILD-ERR"; grep %Error "$D/build.log" | head; return 1; }
  "$D/obj/sim" > "$D/sim.log" 2>&1; echo "KVHW_PARENT $c: $(grep -E '^(PASS|FAIL)' "$D/sim.log" | tail -1)"; }
rc=0
for c in base rel_early no_async follow_noclr txv_short exec_long fault_short; do run $c > "$OUT/$c.result" 2>&1 & done; wait
for c in base rel_early no_async follow_noclr txv_short exec_long fault_short; do
  cat "$OUT/$c.result"; want=FAIL; [ $c = base ] && want=PASS; grep -q "KVHW_PARENT $c: $want" "$OUT/$c.result" || rc=1; done
echo "KVHW_PARENT rc=$rc"; exit $rc
