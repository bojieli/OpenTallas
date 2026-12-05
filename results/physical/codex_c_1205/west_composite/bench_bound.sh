#!/bin/bash
set -eu
here=$(cd "$(dirname "$0")" && pwd)
kit=$1
g=/srv/opentallas-scratch2/claude/KV-GRID
python3 "$here/bench.py" "$here/../cross_bound/tb.sv" tb.sv
cp "$g/bench_w6/gold.sv" gold.sv
python3 "$here/bound_bench_inputs.py" gold.sv tb.sv
python3 "$here/../cross_bound/oracle.py" "$g/seed/bind/rtl/kv3_hgi_part.sv" > ref.sv
run() {
    iverilog -g2012 -s tb -o "$1.vvp" "$2" tb.sv ref.sv "$g/bench_w6/macro.sv" gold.sv "$kit/rtl/"{hgland_cells,kv3_hgi_soft_landing,ot_dp_clk_landing,ot_dp_clk_landing_ca,ot_meso_fifo}.sv
    vvp "$1.vvp"
}
run reference "$kit/rtl/kv3_hgland_w.sv"
sed 's/\.ft6_reader_start_1(cland_reader_start_ft6_i_1)/.ft6_reader_start_1(1\x27b0)/' "$kit/rtl/kv3_hgland_w.sv" > wrong_start.sv
if run mutant wrong_start.sv > mutant.log 2>&1; then exit 2; fi
grep -E 'mismatches=[1-9][0-9]*' mutant.log
