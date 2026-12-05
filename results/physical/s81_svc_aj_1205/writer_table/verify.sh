#!/usr/bin/env bash
set -euo pipefail
leaf=$(realpath "${1:?path to bound native writer module}")
out=$(realpath -m "${2:?scratch output directory}")
here=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$out"
cd "$out"
printf '%s  %s\n' 6626dc3acb2c0954694c6ec77ece86b71f154caceb7c5a00c96bf4c87fcd12b1 "$leaf" | sha256sum -c -
sed 's/module ot_bind_native_7702d610c3e75ce31e14a72e(/module ref_table(/' "$leaf" > reference.sv
sed -e 's/module aj_writer_table (/module wrong_table (/' -e "/if (addr_q/s/RD_ADDR < 8'd160/1'b0/" "$here/writer_table.sv" > mutant.sv
iverilog -g2012 -s test -o test.out "$here/test.sv" reference.sv "$here/writer_table.sv" mutant.sv
vvp test.out
