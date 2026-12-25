#!/bin/bash
set -eu
m=ot_sram_1r1w2c_64x546_m1
sed "s/^module $m (/module candidate (/" "$m/candidate.v" > compiled/sim-candidate.v
mkdir -p compiled/ccache
exec docker run --rm --network none -e CCACHE_DIR=/lane/compiled/ccache -e CCACHE_DISABLE=1 --user "$(id -u):$(id -g)" -v "$PWD:/lane" -w /lane --entrypoint bash verilator/verilator:v5.032 -c 'set -eu; m=ot_sram_1r1w2c_64x546_m1; verilator --binary --timing --top-module tb --Mdir compiled/obj -j 4 -Wno-fatal sim_latches.v compiled/sim-candidate.v "$m/$m.v" sim-batch/test.sv; exec compiled/obj/Vtb'
