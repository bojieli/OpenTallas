#!/bin/bash
# OT_TP8S_SWDP_RING3 (bare define, for a plan's verilog_defines) must equal OT_TP8S_SWDP_MASK=8, and leave every build without it unchanged.
# Method: preprocess rtl/rom/ot_coll_tp8_static.sv (verilator -E, comments and blank lines stripped, trailing blanks stripped) under the coll_core
# define set and compare: same preprocessed text = same elaborated netlist.
#   default (no SWDP define)            == the file at $BASE_REV (default: the parent of this change)   [every other unit unchanged]
#   RING3                               == BASE_REV file with OT_TP8S_SWDP_MASK=8                       [macro = mask 8]
#   RING3 differs from default          [the macro really enables SWDP; mutation: an empty macro fails this]
#   OT_TP8S_SWDP_MASK=1 + RING3         == MASK=1                                                       [the valued define still wins]
# Needs verilator and git on PATH. Exit 0 = all hold.
set -u
cd "$(dirname "$0")/../.." || exit 2
F=rtl/rom/ot_coll_tp8_static.sv
BASE_REV=${BASE_REV:-HEAD~1}
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
git show "$BASE_REV:$F" > "$T/base.sv" || { echo "no $F at $BASE_REV"; exit 2; }
D="+define+OT_TP8S_SRDREG +define+OT_TP8S_SWDREG +define+OT_TP8S_ODPRE +define+OT_TP8S_INLOCK +define+OT_TP8S_RRWD +define+OT_TP8S_XRPIPE +define+OT_TP8S_RDPIPE +define+OT_TP8S_XEPRE"
pp() { o=$1; s=$2; shift 2; verilator -E -P $D "$@" "$s" 2>"$T/$o.err" | sed -E 's#//.*$##; s/[[:space:]]+$//; /^\s*$/d' > "$T/$o.pp"
       [ -s "$T/$o.pp" ] && [ ! -s "$T/$o.err" ] || { echo "preprocess $o failed"; cat "$T/$o.err"; exit 2; }; }
pp base_def "$T/base.sv"; pp new_def $F; pp base_m8 "$T/base.sv" +define+OT_TP8S_SWDP_MASK=8; pp new_r3 $F +define+OT_TP8S_SWDP_RING3
pp base_m1 "$T/base.sv" +define+OT_TP8S_SWDP_MASK=1; pp new_both $F +define+OT_TP8S_SWDP_RING3 +define+OT_TP8S_SWDP_MASK=1
rc=0
chk() { if cmp -s "$T/$1.pp" "$T/$2.pp"; then r=equal; else r=differ; fi
        if [ "$r" = "$3" ]; then echo "ok   $1 $r $2"; else echo "FAIL $1 $r $2 (want $3)"; rc=1; fi; }
chk base_def new_def equal; chk base_m8 new_r3 equal; chk new_def new_r3 differ; chk base_m1 new_both equal
exit $rc
