#!/bin/bash
set -eu
# Args: KV-GRID source dir, generated 4-rank kit, output directory
grid=$1 kit=$2 out=$3
mkdir -p "$out"
cd "$out"
python3 - "$grid/bench_w6/tb.sv" <<'PY'
from pathlib import Path
import sys
orig=Path(sys.argv[1]).read_text()
assert orig.count("if ((bg !== bd)")==1
for delay in (2,3):
    # Sample after the original bench's #0.2 settling delay.
    stages="\n".join(f"    reg [1056:0] ref_{i};" for i in range(delay))
    check=orig.replace("    integer cyc",stages+"\n    integer cyc")
    check=check.replace("if ((bg !== bd)",f"if ((ref_{delay-1} !== bd)")
    shift="\n".join(f"        ref_{i} <= "+("bg;" if i==0 else f"ref_{i-1};") for i in range(delay))
    check=check.replace("        cyc <= cyc + 1;",shift+"\n        cyc <= cyc + 1;")
    Path(f"tb{delay}.sv").write_text(check)
PY
for delay in 2 3; do
    iverilog -g2012 -s tb -o "sim$delay" "tb$delay.sv" "$kit/rtl/kv3_hgland_w.sv" "$grid/bench_w6/gold.sv" "$grid/bench_w6/macro.sv" "$grid/bench_w6/neg.sv" "$grid/seed/bind/rtl/bind_cells.sv" "$grid/repo"/rtl/common/{ot_dp_clk_landing.sv,ot_dp_clk_landing_ca.sv,ot_meso_fifo.sv}
    vvp "sim$delay" > "bench$delay.log"
    cat "bench$delay.log"
done
grep -q 'mismatches=0 .*PASS' bench3.log
grep -q 'mismatches=[1-9][0-9]* .*FAIL' bench2.log
