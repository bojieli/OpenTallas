#!/bin/bash
set -eu
here=$(cd "$(dirname "$0")" && pwd)
repo=$(git -C "$here" rev-parse --show-toplevel)
bind=${1:?R5f bind RTL dir}
out=${2:?empty output dir}
cd "$out"
python3 -I "$here/extract_oracle.py" "$bind/kv3_hgi_part.sv" > oracle.sv
for file in ot_dp_clk_landing.sv ot_dp_clk_landing_ca.sv ot_meso_fifo.sv; do
    git -C "$repo" show "HEAD:rtl/common/$file" > "$file"
done
files=("$bind/bind_cells.sv" ot_dp_clk_landing.sv ot_dp_clk_landing_ca.sv ot_meso_fifo.sv oracle.sv "$here/tb.sv")
run() {
    iverilog -g2012 -s tb -o "$1.vvp" "$2" "${files[@]}"
    vvp "$1.vvp"
}
run baseline "$here/kv3_hgi_soft_landing.sv"
sed 's/{tN_q\[1542:0\], eN_q\[31:16\]}/tN_q/' "$here/kv3_hgi_soft_landing.sv" > pilot_mut.sv
sed 's/\.d(q2_s0\[47:0\]), .ea(q2_s0\[48\])/.d(q2[47:0]), .ea(q2[48])/' "$here/kv3_hgi_soft_landing.sv" > short_mut.sv
sed 's/\.d(ft6_reader_start_1)/.d(1\x27b0)/' "$here/kv3_hgi_soft_landing.sv" > start_mut.sv
for m in pilot short start; do
    iverilog -g2012 -s tb -o "$m.vvp" "${m}_mut.sv" "${files[@]}"
    if vvp "$m.vvp" > "$m.log" 2>&1; then echo "$m mutant survived"; exit 1; fi
    grep -Eq 'mismatches=[1-9][0-9]*' "$m.log"
    echo "$m mutant rejected: $(head -1 "$m.log")"
done
sha256sum "$bind/kv3_hgi_part.sv" "${files[@]}" "$here/kv3_hgi_soft_landing.sv"
