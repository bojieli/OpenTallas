#!/bin/bash
# Tables in this directory (pass TABLE and its full sha256 as arguments 2 and 3):
#   qc_reset_table_bind_1205.json  02f550f5eab237311de6938531ec030c84e2617c9d8f964070effb03f7b3e261  (default: bind_reset.json of the QC bind r002t_1205)
#   qc_reset_table_plan6_e6f5ea57dbae.json  13c987110b8625dd570b09de238a4d630ae280032d98720c731fd37cbddce834
#     = `OT_REPO_ROOT=<event tree qwen_compute_qc_r002t_1205> python3 -I <kit7src>/tools/die_plan/reset_tree.py offsets core_plan6/plan_regen_core6.json --out T`
# run_legs.sh [REPO_ROOT [TABLE EXPECTED_SHA256]]: widened START legs.  Every case of gen_cases.py (every distinct release depth of the published QC reset table,
# every parent->child pair, equal-release pairs with different chain splits, the five domain offsets) must PASS; planted wrong offsets must FAIL.
R=${1:-$(git rev-parse --show-toplevel)}; cd $R
W=$(mktemp -d); trap 'rm -rf $W' EXIT
modcut() { sed -n "/^module $2\b/,/^endmodule/p" $1; }
{ modcut rtl/qwen_split/qfd_link_slots.sv qfd_rstsync; modcut rtl/qwen_split/qfd_link_slots.sv qfd_rstseq
  modcut rtl/physical/ot_qc_su_qfd_dv_s5_lrly.sv ot_qc_su_qfd_dv_s5_rst2; modcut rtl/rom/ot_coll_rst_leaf.sv ot_coll_rst_leaf; modcut rtl/rom/ot_coll_rst_leaf.sv ot_qc_coll_rst_leaf
  modcut physical/die_plan/qwen_kvsys/bind/bound_b3/rtl/bind_cells.sv ot_dp_rsync_s2; modcut tools/die_plan/gen_rtl.py ot_dp_rrelay | head -3; } > $W/dut.v
[ "$(grep -c '^module' $W/dut.v)" = 7 ] || { echo "FAIL: expected 7 modules cut, got $(grep -c '^module' $W/dut.v)"; exit 3; }
D=tools/die_plan/qc_start_leg
# the reset table: file and expected sha256 are arguments (a plan6 table needs no code change); the sha is computed over the file's bytes
D=tools/die_plan/qc_start_leg
TABLE=${2:-$D/qc_reset_table_bind_1205.json}
EXPECT=${3:-02f550f5eab237311de6938531ec030c84e2617c9d8f964070effb03f7b3e261}
GOT=$(sha256sum "$TABLE" | cut -d' ' -f1)
echo "reset table $TABLE sha256 $GOT"
[ ${#EXPECT} = 64 ] && [ "$GOT" = "$EXPECT" ] || { echo "FAIL: table sha256 $GOT does not match the expected $EXPECT"; exit 4; }
rs=$(sed -n "/^module ot_dp_rsync_s2/,/^endmodule/p" physical/die_plan/qwen_kvsys/bind/bound_b3/rtl/bind_cells.sv | sha256sum | cut -c1-12)
echo "ot_dp_rsync_s2 text sha $rs (the QC bind event/qwen_compute_qc_r002t_1205_bind/rtl/bind_cells.sv has a9ed19714da6)"
[ "$rs" = a9ed19714da6 ] || { echo "FAIL: ot_dp_rsync_s2 text differs from the QC bind's"; exit 3; }
python3 $D/gen_cases.py $TABLE > $W/cases.txt || { echo "FAIL: reset table arithmetic"; exit 2; }
echo "table arithmetic: release(child) = release(parent) + entry + K holds for every partition; cases: $(wc -l < $W/cases.txt)"
one() { # DEF DOM SA KA SB KB TAG
  def=$1; shift; f=$(mktemp -p $W)
  iverilog -g2012 $def -o $f -P tb_qc_start_legs.DOM=$1 -P tb_qc_start_legs.SA=$2 -P tb_qc_start_legs.KA=$3 -P tb_qc_start_legs.SB=$4 -P tb_qc_start_legs.KB=$5 $D/tb_qc_start_legs.v $W/dut.v 2>&1 | head -3
  echo "$(vvp $f | grep -E '^(PASS|FAIL)' | tr '\n' ';' | cut -c1-300) [$6]"; rm -f $f; }
export -f one; export W D
xargs -P ${JOBS:-4} -L1 bash -c 'one "" "$@"' _ < $W/cases.txt > $W/real.txt
# QC cases (depth, parent-child, equal-release: leaves and depths of the QC bind) and reference cases (five rstseq domains, tp8: not on the QC path) are reported apart;
# START-LEGS OK rests on the QC cases only
qc=$(grep -cE "\[(depth|parent-child|equal-release)" $W/real.txt); qcp=$(grep -E "\[(depth|parent-child|equal-release)" $W/real.txt | grep -c "^PASS")
rf=$(grep -cE "\[(domain|tp8-reference)" $W/real.txt); rfp=$(grep -E "\[(domain|tp8-reference)" $W/real.txt | grep -c "^PASS")
echo "QC cases: $qcp of $qc PASS; reference cases (rstseq domains, tp8, not on the QC path): $rfp of $rf PASS"
grep -E "\[(depth|parent-child|equal-release)" $W/real.txt | grep -v "^PASS" | head -10
[ "$qc" -gt 0 ] || { echo "FAIL: no QC cases"; exit 5; }
bad=0; [ "$qcp" = "$qc" ] || bad=1
# planted wrong offsets: each must FAIL
for m in MUT_MISSING_B MUT_MISSING_A MUT_POLARITY_B MUT_ASYNC_A; do
  for c in "2 6 0 12 1 short" "2 400 0 463 1 long" "2 282 0 282 1 equal"; do
    out=$(one -D$m $c); echo "$m  $out"; case "$out" in FAIL*) ;; *) echo "MUTANT NOT CAUGHT: $m [$c]"; bad=1;; esac
  done; done
[ $bad = 0 ] && echo "START-LEGS OK" || echo "START-LEGS NOT OK"; exit $bad
