#!/bin/bash
# netjson.sh <kit gen type dir> <out.json> : flatten the as-built bound type netlist, every hard core a black box
set -eu
G=$1; OUT=$2; T=$(grep -E "DESIGN_NAME" $G/config.mk | head -1 | awk '{print $NF}')
Y=$HOME/.local/opentallas-tools/yosys-0.68/bin/yosys; [ -x $Y ] || Y=$(find $HOME/.local/opentallas-tools/yosys-0.68 -name yosys -type f -executable | head -1)
VF=$(grep -E "^export VERILOG_FILES" $G/config.mk | sed 's/.*= //; s#/work/#'"$G"'/#g')
LIBS=""; for l in $G/macros/*_tt.lib; do m=$(basename $l _tt.lib); case $m in dsfd_node_*|dsfd_qbank_*|ot_s81_sstn_*) LIBS="$LIBS read_liberty -lib -ignore_miss_func $l;";; esac; done
$Y -q -l $OUT.log -p "$LIBS read_verilog -sv -DSYNTHESIS $VF; blackbox =ot_pl_seam* =dsfd_bf_col =ot_dp_lockq; hierarchy -check -top $T; proc; setattr -mod -unset keep_hierarchy =*; setattr -unset keep_hierarchy =*/c:*; flatten; memory; opt_clean; techmap; opt_clean; write_json $OUT"
