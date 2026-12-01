#!/bin/bash
# default build of ot_qfd_xs_leaf (HC_RDBANK 0) is the pre-change logic: yosys equivalence, as the hc kits bind it
set -eu
O=$1; Y=${YOSYS:-$HOME/.local/opentallas-tools/bin/yosys}; F=rtl/qwen_sys/dvm_20261014/ot_qfd_xslice.sv
mkdir -p "$O"
git show "${2:-HEAD}:$F" > "$O/gold.sv"
cat > "$O/eq.ys" <<EOF
read_verilog -sv -DSYNTHESIS $O/gold.sv
chparam -set NCH 4 -set FILL_PIPE 1 -set READ_PIN_PIPE 1 ot_qfd_xs_leaf
hierarchy -top ot_qfd_xs_leaf
proc; flatten; memory_map; async2sync; opt_clean
rename -top gold
design -stash gold
read_verilog -sv -DSYNTHESIS $F
chparam -set NCH 4 -set FILL_PIPE 1 -set READ_PIN_PIPE 1 ot_qfd_xs_leaf
hierarchy -top ot_qfd_xs_leaf
proc; flatten; memory_map; async2sync; opt_clean
rename -top gate
design -stash gate
design -copy-from gold -as gold gold
design -copy-from gate -as gate gate
equiv_make gold gate equiv
hierarchy -top equiv
equiv_simple -seq 2
equiv_induct -seq 2
equiv_status -assert
EOF
"$Y" -Q -T -l "$O/eq.log" -q "$O/eq.ys" && grep -E 'equiv cells|are proven|Equivalence successfully' "$O/eq.log" | tail -3
