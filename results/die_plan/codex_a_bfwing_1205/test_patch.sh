#!/bin/bash
set -eu
kit=$(realpath "$1")
out=$(realpath "$2")
here=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$out/rtl"
cp "$kit/rtl/ot_s81_bfwing__t1.sv" "$out/rtl/"
(cd "$out" && patch --forward -p1 < "$here/wing_input_rvt34.patch")
iverilog -g2012 -s tb -o "$out/fixture.vvp" "$here/verify.sv" "$out/rtl/ot_s81_bfwing__t1.sv" "$kit"/rtl/*_bound.sv "$kit"/rtl/*_bb.v
vvp "$out/fixture.vvp"
