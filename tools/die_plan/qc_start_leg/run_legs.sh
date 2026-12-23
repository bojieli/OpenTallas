#!/bin/bash
# run_legs.sh [REPO_ROOT]: widened START legs.  Every case of gen_cases.py (every distinct release depth of the published QC reset table,
# every parent->child pair, equal-release pairs with different chain splits, the five domain offsets) must PASS; planted wrong offsets must FAIL.
R=${1:-$(git rev-parse --show-toplevel)}; cd $R
W=$(mktemp -d); trap 'rm -rf $W' EXIT
modcut() { sed -n "/^module $2\b/,/^endmodule/p" $1; }
{ modcut rtl/qwen_split/qfd_link_slots.sv qfd_rstsync; modcut rtl/qwen_split/qfd_link_slots.sv qfd_rstseq
  modcut rtl/physical/ot_qc_su_qfd_dv_s5_lrly.sv ot_qc_su_qfd_dv_s5_rst2; modcut rtl/rom/ot_coll_rst_leaf.sv ot_coll_rst_leaf; modcut rtl/rom/ot_coll_rst_leaf.sv ot_qc_coll_rst_leaf
  modcut physical/die_plan/qwen_kvsys/bind/bound_b3/rtl/bind_cells.sv ot_dp_rsync_s2; modcut tools/die_plan/gen_rtl.py ot_dp_rrelay | head -3; } > $W/dut.v
[ "$(grep -c '^module' $W/dut.v)" = 7 ] || { echo "FAIL: expected 7 modules cut, got $(grep -c '^module' $W/dut.v)"; exit 3; }
D=tools/die_plan/qc_start_leg
# the reset table and the root synchroniser: say which inputs this run used
python3 -c "import json;d=json.load(open('$D/wf_table.json'));print('reset table: %s sha256 %s' % (d['source'], d['source_sha256'][:12]))"
rs=$(sed -n "/^module ot_dp_rsync_s2/,/^endmodule/p" physical/die_plan/qwen_kvsys/bind/bound_b3/rtl/bind_cells.sv | sha256sum | cut -c1-12)
echo "ot_dp_rsync_s2 text sha $rs (the QC bind event/qwen_compute_qc_r002t_1205_bind/rtl/bind_cells.sv has a9ed19714da6)"
[ "$rs" = a9ed19714da6 ] || { echo "FAIL: ot_dp_rsync_s2 text differs from the QC bind's"; exit 3; }
python3 $D/gen_cases.py $D/wf_table.json > $W/cases.txt || { echo "FAIL: reset table arithmetic"; exit 2; }
echo "table arithmetic: release(child) = release(parent) + entry + K holds for every partition; cases: $(wc -l < $W/cases.txt)"
one() { # DEF DOM SA KA SB KB TAG
  def=$1; shift; f=$(mktemp -p $W)
  iverilog -g2012 $def -o $f -P tb_qc_start_legs.DOM=$1 -P tb_qc_start_legs.SA=$2 -P tb_qc_start_legs.KA=$3 -P tb_qc_start_legs.SB=$4 -P tb_qc_start_legs.KB=$5 $D/tb_qc_start_legs.v $W/dut.v 2>&1 | head -3
  echo "$(vvp $f | grep -E '^(PASS|FAIL)' | tr '\n' ';' | cut -c1-300) [$6]"; rm -f $f; }
export -f one; export W D
xargs -P ${JOBS:-4} -L1 bash -c 'one "" "$@"' _ < $W/cases.txt > $W/real.txt
np=$(grep -c "^PASS" $W/real.txt); nf=$(grep -vc "^PASS" $W/real.txt)
echo "REAL cases: $np PASS, $nf not PASS"; grep -v "^PASS" $W/real.txt | head -10
bad=0; [ $nf = 0 ] || bad=1
# planted wrong offsets: each must FAIL
for m in MUT_MISSING_B MUT_MISSING_A MUT_POLARITY_B MUT_ASYNC_A; do
  for c in "2 6 0 12 1 short" "2 400 0 463 1 long" "2 282 0 282 1 equal"; do
    out=$(one -D$m $c); echo "$m  $out"; case "$out" in FAIL*) ;; *) echo "MUTANT NOT CAUGHT: $m [$c]"; bad=1;; esac
  done; done
[ $bad = 0 ] && echo "START-LEGS OK" || echo "START-LEGS NOT OK"; exit $bad
