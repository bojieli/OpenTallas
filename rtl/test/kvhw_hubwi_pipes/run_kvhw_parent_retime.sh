#!/bin/bash
# HUBWI-RETIME: the OPTIONAL retime spec of the kv3_hub_Wi host parent (fault stations, phy tx_up input stations, u_qm ingest
# reset tree): generate into OUT/bind, run the parent bench on it (base PASS, broken variants FAIL).  usage: ... ROOT OUT [cycles]
set -u
ROOT=$(cd "${1:?root}" && pwd); OUT=${2:?out}; mkdir -p "$OUT/bind"; OUT=$(cd "$OUT" && pwd)
B=$ROOT/physical/die_plan/qwen_kvsys/bind/kv_host_wi; H=$ROOT/rtl/test/kvhw_hubwi_pipes
V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}; CYC=${3:-200000}
python3 -I "$ROOT/tools/die_plan/kv_hubwi_parent_stations.py" --dir "$B" --spec "$B/parent_stations_spec_retime.json" --out "$OUT/bind" || exit 1
ln -sfn "$B/wrappers_s" "$OUT/bind/wrappers_s"
run() { c=$1; m=$1; [ $c = base ] && m=""; D=$OUT/$c
  python3 -I "$H/gen_kvhw_parent_tb.py" "$OUT/bind" "$D" $m || return 1
  sed -i "s/cyc < 6000;/cyc < $CYC;/" "$D/tb.sv"
  "$V" --binary --timing -O2 --public-flat-rw -Wno-fatal -Wno-lint -Wno-style -Wno-MULTIDRIVEN -Wno-UNOPTFLAT -Wno-WIDTH -Wno-PINMISSING \
    --top-module tb_kvhw_parent -Mdir "$D/obj" -j 4 -o sim "$D/tb.sv" "$D/stubs.sv" "$D/parent_mut.sv" "$ROOT/rtl/physical/ot_fdi_join2.sv" "$ROOT/rtl/link/ot_link_afifo.sv" > "$D/build.log" 2>&1 \
    || { echo "KVHW_RETIME $c: BUILD-ERR"; grep %Error "$D/build.log" | head; return 1; }
  "$D/obj/sim" > "$D/sim.log" 2>&1; echo "KVHW_RETIME $c: $(grep -E '^(PASS|FAIL)' "$D/sim.log" | tail -1)"; }
rc=0
for c in base nr_early nr_noasync pf_short rel_early; do run $c > "$OUT/$c.result" 2>&1 & done; wait
for c in base nr_early nr_noasync pf_short rel_early; do
  cat "$OUT/$c.result"; want=FAIL; [ $c = base ] && want=PASS; grep -q "KVHW_RETIME $c: $want" "$OUT/$c.result" || rc=1; done
echo "KVHW_RETIME rc=$rc"; exit $rc
