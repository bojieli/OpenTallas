#!/bin/bash
# FUND-KVHUB: core-bypass lockstep bench, base and three mutants (must FAIL).  usage: run_kvhw_cibypass.sh ROOT OUT
set -u
ROOT=$(cd "${1:?root}" && pwd); OUT=${2:?out}; mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd)
V=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
H=$ROOT/rtl/test/kvhw_hubwi_pipes
rc=0
for c in base MUT_SAMECLK MUT_DEPTH MUT_RXWR; do
  m=$c; [ $c = base ] && m=""
  python3 -I "$H/gen_kvhw_cibypass_tb.py" "$ROOT" "$OUT/$c" $m || { echo "$c GEN-ERR"; exit 1; }
  "$V" --binary --timing -O2 -Wno-fatal -Wno-lint -Wno-style -Wno-MULTIDRIVEN -Wno-WIDTH -Wno-PINMISSING --top-module tb_kvhw_cibypass \
    -Mdir "$OUT/$c/obj" -o sim "$OUT/$c/tb.sv" "$ROOT/rtl/link/ot_link_afifo.sv" > "$OUT/$c/build.log" 2>&1 || { echo "$c BUILD-ERR"; grep %Error "$OUT/$c/build.log" | head; exit 1; }
  "$OUT/$c/obj/sim" > "$OUT/$c/sim.log" 2>&1; r=$(grep -E '^(PASS|FAIL)' "$OUT/$c/sim.log" | tail -1); echo "KVHW_CIBYPASS $c: $r"
  if [ $c = base ]; then [[ $r == PASS* ]] || rc=1; else [[ $r == FAIL* ]] || rc=1; fi
done
echo "KVHW_CIBYPASS rc=$rc"; exit $rc
