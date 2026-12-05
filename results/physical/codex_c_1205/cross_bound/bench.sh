#!/bin/bash
set -eu
here=$(cd "$(dirname "$0")" && pwd)
cd "${1:?bench output}"
kit=${2:?pilot kit}
python3 "$here/oracle.py" "${3:?bound wrapper}" > reference.sv
run() {
  iverilog -g2012 -s tb -o "$1.vvp" "$2" "$kit"/rtl/hgland_cells.sv "$kit"/rtl/ot*.sv \
      "$kit"/rtl/kv3_hgi_soft_landing.sv reference.sv "$here/tb.sv"
  vvp "$1.vvp"
}
run gold "$here/crossing.sv"
sed 's/\.W(1593), .D(4)/.W(1593), .D(3)/' "$here/crossing.sv" > one_short.sv
if run mutant one_short.sv > mutant.log 2>&1; then exit 2; fi
grep -E 'mismatches=[1-9][0-9]*' mutant.log
