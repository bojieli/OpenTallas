#!/bin/bash
# run.sh [REPO_ROOT]: START leg bench, real RTL from the repo. Prints PASS/FAIL per case; exit 0 only when every real case passes
# and every planted mutant FAILS.  Needs iverilog (>= 11).
R=${1:-$(git rev-parse --show-toplevel)}
W=$(mktemp -d); trap 'rm -rf $W' EXIT
cd $R
# the modules are cut out of the real files (the files hold more modules than this bench needs)
cut() { sed -n "/^module $2\b/,/^endmodule/p" $1; }
{ cut rtl/qwen_split/qfd_link_slots.sv qfd_rstsync; cut rtl/qwen_split/qfd_link_slots.sv qfd_rstseq
  cut rtl/physical/ot_qc_su_qfd_dv_s5_lrly.sv ot_qc_su_qfd_dv_s5_rst2; cut rtl/qwen_dv/s5/qfd_dv_s5_leaves.sv qfd_dv_s5_rst2
  cut tools/die_plan/gen_rtl.py ot_dp_rrelay | head -3; } > $W/dut.v
grep -c "^module" $W/dut.v | sed 's/^/modules cut: /'
[ "$(grep -c '^module' $W/dut.v)" = 5 ] || { echo "FAIL: expected 5 modules cut"; exit 3; }
TB=tools/die_plan/qc_start_leg/tb_qc_start_leg.v
bad=0
for d in 8 464; do for l in 1 2 3 64 128; do
  iverilog -g2012 -o $W/s -P tb_qc_start_leg.DEPTH=$d -P tb_qc_start_leg.LOW=$l $TB $W/dut.v && out=$(vvp $W/s | grep -E "^(PASS|FAIL)" | tail -1)
  echo "REAL  $out"; case "$out" in PASS*) ;; *) bad=1;; esac
done; done
for m in MUT_MISSING MUT_POLARITY MUT_ASYNC; do for d in 8 464; do
  iverilog -g2012 -D$m -o $W/s -P tb_qc_start_leg.DEPTH=$d -P tb_qc_start_leg.LOW=3 $TB $W/dut.v && out=$(vvp $W/s | grep -E "^(PASS|FAIL)" | tail -1)
  echo "$m  $out"; case "$out" in FAIL*) ;; *) echo "MUTANT NOT CAUGHT: $m"; bad=1;; esac
done; done
[ $bad = 0 ] && echo "START-LEG OK" || echo "START-LEG NOT OK"; exit $bad
