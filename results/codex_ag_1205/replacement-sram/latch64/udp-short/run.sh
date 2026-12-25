#!/bin/bash
set -eu
m=ot_sram_1r1w2c_64x546_m1
sed "s/^module $m (/module candidate (/" "../$m/candidate.v" > sim-candidate.v
iverilog -g2012 -s tb -o sim ../sim-udp.v sim-candidate.v "../$m/$m.v" test.sv
exec vvp sim
