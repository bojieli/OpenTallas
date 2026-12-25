#!/bin/bash
# KVT-HUBWI: protocol bench of the kv3_hub_Wi parent stages.  usage: run_kvhw_pipes.sh ROOT OUT   (Verilator 5.050)
set -u
ROOT=$(cd "${1:?root}" && pwd); OUT=${2:?out}; mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd)
V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
H=$ROOT/rtl/test/kvhw_hubwi_pipes; P=$ROOT/physical/die_plan/qwen_kvsys/bind/kv_host_wi/parent.sv
python3 -I - "$P" "$OUT/mods.sv" <<'PY'
import re, sys
s = open(sys.argv[1]).read()
open(sys.argv[2], "w").write(re.search(r"^module kvhw_fifo2 .*?^endmodule\n", s, re.S | re.M).group(0))
PY
rc=0
for c in base MUT_DROP MUT_QUIET; do
  D=""; [ $c != base ] && D="+define+$c"
  "$V" --binary --timing -O2 -Wno-fatal -Wno-lint -Wno-style -Wno-MULTIDRIVEN $D --top-module tb_kvhw_pipes -Mdir "$OUT/obj_$c" -o sim \
    "$H/tb_kvhw_pipes.sv" "$OUT/mods.sv" "$ROOT/rtl/link/ot_link_afifo.sv" > "$OUT/$c.build" 2>&1 || { echo "$c BUILD-ERR"; grep %Error "$OUT/$c.build" | head; exit 1; }
  "$OUT/obj_$c/sim" > "$OUT/$c.log" 2>&1; r=$(grep -E '^(PASS|FAIL)' "$OUT/$c.log" | tail -1); echo "KVHW_PIPES $c: $r"
  if [ $c = base ]; then [[ $r == PASS* ]] || rc=1; else [[ $r == FAIL* ]] || rc=1; fi
done
echo "KVHW_PIPES rc=$rc"; exit $rc
