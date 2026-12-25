#!/bin/bash
# netjson2.sh <kit gen type dir> <out.json> <rtl tree>: as netjson.sh but stations, q-banks and plan seams are REAL RTL
set -eu
G=$1; OUT=$2; TR=$3; T=$(grep -E "DESIGN_NAME" $G/config.mk | head -1 | awk '{print $NF}')
Y=$HOME/.local/opentallas-tools/yosys-0.68/bin/yosys; [ -x $Y ] || Y=$(find $HOME/.local/opentallas-tools/yosys-0.68 -name yosys -type f -executable | head -1)
VF=$(grep -E "^export VERILOG_FILES" $G/config.mk | sed 's/.*= //; s#/work/#'"$G"'/#g')
LIBS=""; for l in $G/macros/dsfd_node_*_tt.lib; do LIBS="$LIBS read_liberty -lib -ignore_miss_func $l;"; done
EXTRA="$TR/rtl/dsrom_sys/s81_fill2/gen19b/dsfd_qbank_S.sv $TR/rtl/dsrom_sys/s81_fill2/gen19b/dsfd_qbank_N.sv $TR/rtl/dsrom_sys/s81_static_net/ot_s81_sstn_base566.sv $TR/rtl/dsrom_sys/s81_static_net/ot_s81_sstn_payload536.sv"
$Y -q -l $OUT.log -p "$LIBS read_verilog -sv -DSYNTHESIS $VF $EXTRA; blackbox =dsfd_bf_col; hierarchy -check -top $T; proc; setattr -mod -unset keep_hierarchy =*; setattr -unset keep_hierarchy =*/c:*; flatten; memory; opt_clean; techmap; opt_clean; write_json $OUT"
