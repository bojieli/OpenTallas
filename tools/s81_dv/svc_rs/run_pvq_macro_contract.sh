#!/usr/bin/env bash
# SVC-LO-PVQ: macro timing contract (read latency 1, read-before-write, held output) against the generated macro model, plus the
# library arcs: exactly one clk -> rd_out arc (rising_edge) and no arc from the write or address pins to rd_out.  Run from the repo root.
set -euo pipefail
O=$(realpath -m "$1"); VL=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}; M=physical/asap7_memory_macros_v2/ot_sram_1r1w_32x128_m1_r0c0
mkdir -p "$O"
for c in tt ss ff; do python3 -I - "$M/ot_sram_1r1w_32x128_m1_r0c0_$c.lib" <<'PY'
import re,sys
t=open(sys.argv[1]).read();i=t.index('bus (rd_out)');rest=t[i:];j=re.search(r'\n    (pin|bus) \(',rest[10:]);rest=rest[:j.start()+10] if j else rest
arcs=re.findall(r'related_pin : "([^"]+)";\s*timing_type : (\w+)',rest)
print(sys.argv[1].split('_')[-1],'rd_out arcs',sorted(set(arcs)))
assert ('clk','rising_edge') in arcs and all(a==('clk','rising_edge') for a in arcs),"unexpected rd_out arc"
PY
done
"$VL" --binary --timing --top-module tb_pvq_macro_contract -Mdir "$O/obj" -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD \
  $M/ot_sram_1r1w_32x128_m1_r0c0.v rtl/dsrom_sys/s81_dv/svc_rs/tb_pvq_macro_contract.sv > "$O/build.log" 2>&1 || { tail -20 "$O/build.log"; exit 1; }
"$O/obj/Vtb_pvq_macro_contract" | tee "$O/run.log"; grep -q "MACRO_CONTRACT PASS" "$O/run.log"
