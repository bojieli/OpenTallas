#!/bin/bash
# run.sh [WORKDIR]: verilator event bench of qfd_dv_s5_red2p1_st3_leaf: 2 parameter sets must PASS, 4 mutants must FAIL.
# Scope: the su8 sequencer is NOT in this bench. The leaf header also names an su8 bench at pads 1, 2, 29; that bench was not found and
# was not rebuilt, so the header's su8 idle claim rests on P4/P5 (busy covers the as-built busy and every pending write) only.
set -u
R=$(cd "$(dirname "$0")/../../../../.." && pwd); W=${1:-/tmp/red2p1_st3.$$}; mkdir -p "$W"
S=$R/rtl/qwen_dv/s5; V=${VERILATOR:-verilator}; pids=""; bad=0
run(){ local name=$1 want=$2 rc=0; shift 2
    env -u MAKEFLAGS "$V" --binary --timing -j ${JOBS:-8} -Wno-fatal -MAKEFLAGS "OPT_FAST=-O0 OPT_SLOW=-O0 OPT_GLOBAL=-O1" --output-split 20000 --top-module tb --Mdir "$W/$name" "$@" \
        "$S/qfd_dv_s5_red2_k79_helpers.sv" "$S/qfd_dv_s5_red2_k79.sv" "$S/qfd_dv_s5_red2_leaf.sv" \
        "$S/qfd_dv_s5_red2p1_st3_leaf.sv" "$R/rtl/test/qwen_dv/s5/red2p1_st3/tb_red2p1_st3.sv" > "$W/$name.build.log" 2>&1 \
        || { echo "$name BUILD-FAIL"; return 1; }
    for seed in 1 2; do
        "$W/$name/Vtb" +cycles=${CYCLES:-20000} +seed=$seed > "$W/$name.$seed.log" 2>&1
        v=$(grep -o "VERDICT [A-Z]*" "$W/$name.$seed.log" | cut -d' ' -f2)
        echo "$name seed $seed want $want got ${v:-NONE} :: $(grep '^RESULT' "$W/$name.$seed.log")"
        [ "$v" = "$want" ] || rc=1
    done
    return $rc
}
# the six builds run side by side (the netlist is large: one build takes long)
run in3stat3 PASS & pids="$pids $!"
run in3stat2 PASS -GSTAT=2 & pids="$pids $!"
for m in RDV BRIDGE NOLINE BUSY; do run mut_$m FAIL +define+OT_RED_MUT_$m & pids="$pids $!"; done
for p in $pids; do wait $p || bad=1; done
[ $bad = 0 ] && echo "BENCH PASS" || echo "BENCH FAIL"
exit $bad
