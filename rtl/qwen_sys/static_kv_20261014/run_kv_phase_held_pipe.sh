#!/bin/bash
# Bench for OT_KVPH_HELD_PIPE (opt-in same-cycle-exact retime of held!=meta_q in qkd_static_kv_phase_launch).
# Runs: opt-in vs default (must PASS, SAME_CLOCK 0 and 1), mutant (must FAIL), define-off text identity.
set -u
D=$(cd "$(dirname "$0")" && pwd); W=${TMPDIR:-/tmp}/kvph_$$; mkdir -p $W; cd $W
F=$D/qkd_static_kv_phase_launch.sv; rc=0
sed 's/^module qkd_static_kv_phase_launch /module qkd_static_kv_phase_launch_ref /' $F | sed 's/`ifdef OT_KVPH_HELD_PIPE/`ifdef OT_KVPH_NEVER/' > ref.sv
run(){ iverilog -g2012 "$@" -o sim ref.sv $F $D/tb_kv_phase_held_pipe.sv -s tb_kv_phase_held_pipe && vvp sim | grep -E "RESULT|BENCH"; }
for S in 0 1; do
 echo "opt-in SAME_CLOCK=$S (expect PASS)"; o=$(run -DOT_KVPH_HELD_PIPE -Ptb_kv_phase_held_pipe.SAME=$S); echo "$o"; echo "$o" | grep -q "BENCH PASS" || rc=1
 echo "MUTANT SAME_CLOCK=$S (expect FAIL)"; o=$(run -DOT_KVPH_HELD_PIPE -DOT_KVPH_HELD_PIPE_MUT -Ptb_kv_phase_held_pipe.SAME=$S); echo "$o"; echo "$o" | grep -q "BENCH FAIL" || rc=1
done
echo "define off (expect PASS)"; o=$(run); echo "$o"; echo "$o" | grep -q "BENCH PASS" || rc=1
rm -rf $W; [ $rc = 0 ] && echo "ALL OK" || echo "SUITE FAIL"; exit $rc
