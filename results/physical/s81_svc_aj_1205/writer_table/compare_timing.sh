#!/usr/bin/env bash
set -eu
d=$(realpath "${1:?output from verify.sh}")
caps=$(realpath "${2:?kit nomcap directory}")
here=$(cd "$(dirname "$0")" && pwd)
cp "$here/top.sv" "$here/writer_table.sv" "$here/time.tcl" "$d/"
docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -v "$d:/work" -v "$caps:/nomcap:ro" openroad/orfs:asap7lock bash -lc 'set -e
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
cd /work
mkdir -p lib
for p in /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM/asap7sc7p5t_{SIMPLE,AO,OA}_RVT_TT*.lib.gz /nomcap/asap7sc7p5t_{INVBUF,SEQ}_RVT_TT*.lib.gz;do f=${p##*/};gzip -dc "$p" > "lib/${f%.gz}";done
libs=(); for l in lib/*.lib; do libs+=(-liberty "$l");done
for variant in stock pipe;do
 def=""; [ "$variant" = stock ] || def="-DPIPE"
 yosys -p "read_verilog -sv $def reference.sv writer_table.sv top.sv; synth -flatten -noabc -top top; dfflibmap ${libs[*]}; abc ${libs[*]}; clean; stat; write_verilog -noattr -noexpr $variant.v" > "$variant.synth.log"
 FORM="$variant" sta -exit time.tcl > "$variant.sta.log"
 grep -E "worst slack|slack \(VIOLATED\)|slack \(MET\)" "$variant.sta.log" | head -3
done'
