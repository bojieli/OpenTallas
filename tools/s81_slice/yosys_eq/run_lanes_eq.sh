#!/usr/bin/env bash
# Sequential equivalence of the 4-lane split of the S81 slice ring stop against the monolithic module.
#   gold: the module as it stands (no define)        gate: the same file with -DOT_S81SL_RSTOP_LANES4
# Method: yosys builds a one-output miter over ALL top outputs (all inputs shared), writes it as AIGER, and ABC reduces it by
# sequential cleanup and signal correspondence (scleanup; lcorr; scorr; dprove).  PROVEN means ABC reduced the miter to 0
# latches, 0 and-gates and a constant-0 output.
# Assumptions: every flop of both modules starts at 0 (no X); the asynchronous reset is modelled as synchronous (async2sync);
# one clock.  Statements are about the module's logic as yosys elaborates it with -DSYNTHESIS.
# Negative control: ctl_* builds the gate with the mutant OT_S81SL_RSTOP_MUT_LANE2 (lane 2 decodes FE one seat early) and runs
# the SAME ABC commands, which must report "not equivalent".
# Run on a build host (ot-run --mem 8 --threads 5).   usage: run_lanes_eq.sh <outdir>   (env: YOSYS, J)
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
OUT=$(mkdir -p "${1:?usage: run_lanes_eq.sh <outdir>}" && cd "$1" && pwd)
Y=${YOSYS:-$HOME/.local/opentallas-tools/yosys-0.68/bin/yosys}
ABC="$(dirname "$Y")/yosys-abc"
S="$ROOT/rtl/dsrom_sys/s81_dv/slice"
RELAY="$ROOT/rtl/lib/ot_rst_relay.sv"
LANES=-DOT_S81SL_RSTOP_LANES4

# gen <case> <module> <common defines/params> <gate-only defines>
gen() {
    local n=$1 m=$2 common=$3 gate=$4 ys="$OUT/$1.ys" side defs
    : > "$ys"
    for side in gold gate; do
        defs="$common"
        [ $side = gate ] && defs="$common $LANES $gate"
        cat >> "$ys" <<EOF
design -reset
read_verilog -sv -DSYNTHESIS $defs $RELAY $S/$m.sv
hierarchy -top $m
proc; setattr -mod -unset keep_hierarchy; setattr -unset keep; setattr -mod -unset keep; flatten; memory; memory_map; opt -full; opt_clean; async2sync; opt_clean
rename $m $side
design -stash d_$side
EOF
    done
    cat >> "$ys" <<EOF
design -reset
design -copy-from d_gold -as gold gold
design -copy-from d_gate -as gate gate
miter -equiv -flatten gold gate mit
hierarchy -top mit
flatten; memory_map; async2sync; dffunmap; techmap; opt_clean; setundef -undriven -zero; setundef -init -zero; aigmap; opt_clean
write_aiger -zinit $OUT/$n.aig
EOF
}

gen rstopt_xo       ot_s81sl_rstopt_xo "" ""
gen ctl_rstopt_xo   ot_s81sl_rstopt_xo "" "-DOT_S81SL_RSTOP_MUT_LANE2"
gen rstopt          ot_s81sl_rstopt    "" ""
gen ctl_rstopt      ot_s81sl_rstopt    "" "-DOT_S81SL_RSTOP_MUT_LANE2"
gen rstopt_xmid     ot_s81sl_rstopt    "-DOT_S81SL_RSTOP_XMID1" ""
gen rstopt_xo_xmid  ot_s81sl_rstopt_xo "-DOT_S81SL_RSTOP_XMID1" ""
gen rstopt_xo_xout1 ot_s81sl_rstopt_xo "-DOT_S81SL_RSTOP_XOUT1" ""

CASES="rstopt_xo ctl_rstopt_xo rstopt ctl_rstopt rstopt_xmid rstopt_xo_xmid rstopt_xo_xout1"
printf '%s\n' $CASES | xargs -P "${J:-5}" -I{} sh -c '
    n={}; o="$2"
    "$0" -q -l "$o/$n.ylog" "$o/$n.ys" > "$o/$n.yout" 2>&1 || exit 0
    "$1" -c "read_aiger $o/$n.aig; strash; print_stats; scleanup; print_stats; lcorr; print_stats; scorr; print_stats; dprove -v; print_stats; write_aiger $o/$n.final.aig" > "$o/$n.abc" 2>&1
' "$Y" "$ABC" "$OUT"

bad=0
for n in $CASES; do
    log="$OUT/$n.abc"; fin="$OUT/$n.final.aig"
    refuted=0; proven=0
    grep -aqE "was asserted in frame|Networks are not equivalent" "$log" 2>/dev/null && refuted=1
    # AIGER header "aig M I L O A" with L=0 A=0 and, on the next line, output literal 0 (constant false)
    if [ $refuted = 0 ] && [ -f "$fin" ] && head -n1 "$fin" | grep -aqE '^aig [0-9]+ [0-9]+ 0 1 0$' && [ "$(sed -n 2p "$fin")" = 0 ]; then
        proven=1
    fi
    if [[ $n == ctl_* ]]; then
        if [ $refuted = 1 ]; then echo "$n: REFUTED as required (mutant caught)"; else echo "$n: BAD (mutant not caught or run failed)"; bad=1; fi
    else
        if [ $proven = 1 ]; then echo "$n: PROVEN"; else echo "$n: NOT PROVEN (see $log)"; bad=1; fi
    fi
done
[ $bad = 0 ] && echo "RSTOP_LANES_EQ PASS" || echo "RSTOP_LANES_EQ FAIL"
exit $bad
