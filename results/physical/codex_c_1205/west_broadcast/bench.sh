#!/bin/bash
set -euo pipefail
base=$1
for cfg in ea ec o; do
    if [ "$cfg" = o ]; then
        cd "$base/gen/hgcol_o"
        for args in "0 1 PASS" "2 1 FAIL"; do
            read -r mut kd expect <<< "$args"
            iverilog -g2012 -Ptb.MUT="$mut" -Ptb.KD="$kd" -s tb -o sim.vvp rtl/*.sv tb/{kst,gold,stubs,tb}.sv
            vvp -n sim.vvp | tee measured.log
            grep -q " $expect$" measured.log
        done
    else
        cd "$base/gen/kv3_hgcol_$cfg"
        nbc=1
        [ "$cfg" = ea ] || nbc=3
        for args in "0 $nbc PASS" "0 $((nbc-1)) FAIL" "1 $nbc FAIL"; do
            read -r mut depth expect <<< "$args"
            iverilog -g2012 -Ptb.MUT="$mut" -Ptb.NBC="$depth" -s tb -o sim.vvp rtl/*.sv tb/{gold,stubs,tb}.sv
            vvp -n sim.vvp | tee measured.log
            grep -q " $expect$" measured.log
        done
    fi
done
