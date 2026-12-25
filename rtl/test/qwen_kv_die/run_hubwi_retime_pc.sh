#!/bin/bash
# HUBWI-RETIME 12-05: benches of the two optional kv3_pc cuts (OT_KV_PC_HBM_RELEASE20, OT_KVS_GRP_LVREG): PASS + mutants FAIL.
# usage: run_hubwi_retime_pc.sh ROOT OUT
set -u
ROOT=$(cd "${1:?root}" && pwd); OUT=${2:?out}; mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd); H=$ROOT/rtl/test/qwen_kv_die
V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
F=$ROOT/rtl/qwen_sys/split_20261014/qkd_host_pc_slice_die.sv
# dependency closure of the slice by file name (module name = file name in these trees)
DEPS="qkd_host_pc_slice qkd_host_ingest_station qkd_host_static_pc_emback qkd_hbm_boot_static_completion qkd_hbm_boot_static qkd_hbm_boot_pc qkd_static_completion_ownerdemux qkd_static_kv_boot_cdc ot_async_fifo ot_reset_sync"
FILES=""; for m in $DEPS; do f=$(cd "$ROOT" && git ls-files "rtl/*/$m.sv" | head -1); [ -n "$f" ] && FILES="$FILES $ROOT/$f"; done
VF="--binary --timing -O2 -j 4 -Wno-fatal -Wno-lint -Wno-style -Wno-MULTIDRIVEN -Wno-UNOPTFLAT -Wno-WIDTH -Wno-PINMISSING -Wno-TIMESCALEMOD"
rel() { c=$1; D=$OUT/rel_$c; mkdir -p "$D"; def=-DOT_KV_PC_HBM_RELEASE20
  sed 's/^module qkd_host_pc_slice_die /module qkd_host_pc_slice_die_ref /; s/`ifdef OT_KV_PC_HBM_RELEASE20/`ifdef OT_KV_PC_HBM_NEVER/' "$F" > "$D/ref.sv"
  cp "$F" "$D/dut.sv"
  case $c in
   base) ;;
   late_assert) sed -i 's/always @(posedge ck_boot or negedge hbm_rn)$/always @(posedge ck_boot)/' "$D/dut.sv";;
   two_late) sed -i "s/else hbm_release__ot_rlv\[hbm_index\] <= 1'b1;/else begin hbm_x <= 1'b1; hbm_release__ot_rlv[hbm_index] <= hbm_x; end/; s/(\* keep = \"true\" \*) reg \[HBM_RST_RELEASE_COPIES-1:0\] hbm_release__ot_rlv;/&\n  reg hbm_x; always @(negedge hbm_rn) hbm_x<=0;/" "$D/dut.sv";;
   bypass) sed -i 's/assign hbm_r=hbm_release__ot_rlv\[0\];/assign hbm_r=hbm_rn;/' "$D/dut.sv";;
  esac
  [ $c = base ] || ! cmp -s "$F" "$D/dut.sv" || { echo "BENCH rel_$c: MUTATION DID NOT APPLY"; return; }
  "$V" $VF $def --top-module tb_qkd_pc_hbm_release -Mdir "$D/obj" -o sim "$H/tb_qkd_pc_hbm_release.sv" "$D/dut.sv" "$D/ref.sv" $FILES > "$D/build.log" 2>&1 \
    || { echo "rel_$c: BUILD-ERR"; grep %Error "$D/build.log" | head -5; return; }
  "$D/obj/sim" > "$D/sim.log" 2>&1; echo "rel_$c: $(grep BENCH "$D/sim.log" | tail -1)"; }
lv() { c=$1; D=$OUT/lv_$c; def=-DOT_KVS_GRP_LVREG; [ $c = mut ] && def="$def -DOT_KVS_GRP_LVREG_MUT"
  python3 -I "$H/gen_kvs_grp_lvreg_tb.py" "$ROOT" "$D" || return
  "$V" $VF --public-flat-rw $def --top-module tb_kvs_grp_lvreg -Mdir "$D/obj" -o sim "$D/tb.sv" "$D/dut.sv" "$D/ref.sv" "$D/stub.sv" > "$D/build.log" 2>&1 \
    || { echo "lv_$c: BUILD-ERR"; grep %Error "$D/build.log" | head -5; return; }
  "$D/obj/sim" > "$D/sim.log" 2>&1; echo "lv_$c: $(grep BENCH "$D/sim.log" | tail -1)"; }
rc=0
for c in base late_assert two_late bypass; do rel $c > "$OUT/rel_$c.result" 2>&1 & done
for c in base mut; do lv $c > "$OUT/lv_$c.result" 2>&1 & done; wait
for c in rel_base rel_late_assert rel_two_late rel_bypass lv_base lv_mut; do cat "$OUT/$c.result"; want=FAIL; case $c in *base) want=PASS;; esac
  grep -q "BENCH $want" "$OUT/$c.result" || rc=1; done
echo "HUBWI_RETIME_PC rc=$rc"; exit $rc
