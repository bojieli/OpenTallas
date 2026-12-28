#!/usr/bin/env bash
# Sequential equivalence: leaf-down link (ot_s81sl_dnsl, -DOT_RD_SLICE) against the plain bundle delayed 4 edges, inputs on
# the spacing contract (dnsl_miter.sv).  Same ABC sequence as run_lanes_eq.sh.  Mutants must be refuted.
# usage: run_dnsl_eq.sh <outdir>   (run under ot-run --mem 8 --threads 5)
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
OUT=$(mkdir -p "${1:?usage: run_dnsl_eq.sh <outdir>}" && cd "$1" && pwd)
Y=${YOSYS:-$HOME/.local/opentallas-tools/yosys-0.68/bin/yosys}
ABC="$(dirname "$Y")/yosys-abc"
S="$ROOT/rtl/dsrom_sys/s81_dv/slice"
CASES="good ctl_SKEW ctl_BIT"
for n in $CASES; do
    m=""; [ $n != good ] && m="-DOT_S81SL_DNSL_MUT_${n#ctl_}"
    cat > "$OUT/$n.ys" <<E2
read_verilog -sv -DSYNTHESIS -DOT_RD_SLICE $m $ROOT/rtl/common/ot_rd_link.sv $S/ot_s81sl_slice.sv $S/ot_s81sl_dnsl.sv $ROOT/tools/s81_slice/yosys_eq/dnsl_miter.sv
hierarchy -top dnsl_miter
proc; setattr -mod -unset keep_hierarchy; setattr -unset keep; setattr -mod -unset keep; flatten; memory; memory_map; opt -full; async2sync; dffunmap; techmap; opt_clean; setundef -undriven -zero; setundef -init -zero; aigmap; opt_clean
write_aiger -zinit $OUT/$n.aig
E2
    ( "$Y" -q -l "$OUT/$n.ylog" "$OUT/$n.ys" > "$OUT/$n.yout" 2>&1 &&
      "$ABC" -c "read_aiger $OUT/$n.aig; strash; print_stats; scleanup; lcorr; scorr; print_stats; dprove -v; print_stats; write_aiger $OUT/$n.final.aig" > "$OUT/$n.abc" 2>&1 ) &
done
wait
bad=0
for n in $CASES; do
    log="$OUT/$n.abc"; fin="$OUT/$n.final.aig"; refuted=0; proven=0
    grep -aqE "was asserted in frame|Networks are not equivalent" "$log" 2>/dev/null && refuted=1
    [ $refuted = 0 ] && grep -aq "Networks are equivalent" "$log" 2>/dev/null && proven=1
    if [[ $n == ctl_* ]]; then
        if [ $refuted = 1 ]; then echo "$n: REFUTED as required"; else echo "$n: BAD (mutant not caught or run failed)"; bad=1; fi
    else
        if [ $proven = 1 ]; then echo "$n: PROVEN"; else echo "$n: NOT PROVEN (see $log)"; bad=1; fi
    fi
done
[ $bad = 0 ] && echo "DNSL_EQ PASS" || echo "DNSL_EQ FAIL"
exit $bad
