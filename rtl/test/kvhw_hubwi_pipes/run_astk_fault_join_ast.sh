#!/bin/bash
# FUND-KVHUB: fault-report timing bench; base N=4 and N=2 PASS, mutant FAIL.  usage: run_astk_fault_join_ast.sh ROOT OUT
set -u
ROOT=$(cd "${1:?root}" && pwd); OUT=${2:?out}; mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd)
V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
H=$ROOT/rtl/test/kvhw_hubwi_pipes
python3 -I - "$ROOT/rtl/qwen_sys/split_20261014/qkd_astk_phys.sv" "$OUT/join.sv" <<'PY'
import re, sys
s = open(sys.argv[1]).read()
open(sys.argv[2], "w").write(re.search(r"^module qkd_astk_fault_join .*?^endmodule\n", s, re.S | re.M).group(0))
PY
rc=0
for c in "n4 4 0" "n2 2 0" "mut 4 1"; do
  set -- $c
  "$V" --binary --timing -O2 -Wno-fatal -Wno-lint -Wno-style -GN=$2 -GMUT=$3 --top-module tb_astk_fault_join_ast -Mdir "$OUT/obj_$1" -o sim \
    "$H/tb_astk_fault_join_ast.sv" "$ROOT/rtl/qwen_sys/split_20261014/qkd_astk_fault_join_ast.sv" "$OUT/join.sv" > "$OUT/$1.build" 2>&1 || { echo "$1 BUILD-ERR"; grep %Error "$OUT/$1.build" | head; exit 1; }
  "$OUT/obj_$1/sim" > "$OUT/$1.log" 2>&1; r=$(grep -E '^(PASS|FAIL)' "$OUT/$1.log" | tail -1); echo "ASTK_FJ $1: $r"
  if [ $1 = mut ]; then [[ $r == FAIL* ]] || rc=1; else [[ $r == PASS* ]] || rc=1; fi
done
echo "ASTK_FJ rc=$rc"; exit $rc
