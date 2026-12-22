#!/bin/bash
# QC-PIPE-RTL 12-22: DQ_COPIES proof.  The same-D copies of dq_idx equal dq_idx in every cycle (induction, 1 step, from the
# all-zero state), and the three mutants (TT copy +1, DH copy one cycle late, compare copy reset to 1) each go RED.
# usage: prove_dq_copies.sh <rtl dir holding the qfd_*.sv of the glue kit> ; needs yosys 0.68.  Exit 0 only if the proof passes
# AND every mutant fails.  DQ_COPIES=0 (default) is wires only: 486 cells before and after (proc; opt; stat).
set -u
RTL=${1:?rtl dir}; Y=${YOSYS:-$HOME/.local/opentallas-tools/yosys-0.68/bin/yosys}
CORE=$RTL/qfd_sys_face_lctx3_core.sv; W=$(mktemp -d)
python3 - "$CORE" "$W" <<'PY'
import sys
s=open(sys.argv[1]).read(); w=sys.argv[2]
a="        assign dq_cmp = c_cmp; assign dq_ttw = c_ttw; assign dq_dhw = c_dhw;\n    end else begin : g_dq0\n"
assert s.count(a)==1, "DQ_COPIES block not found"
i=s.index("    end else begin : g_dq0\n"); j=s.index("    end\n",i+30)+len("    end\n")
s=s[:j]+"    (* keep *) wire dq_inv_ok = (dq_cmp == dq_idx) && (dq_ttw == dq_idx) && (dq_dhw == dq_idx);\n"+s[j:]
open(w+"/good.sv","w").write(s)
for n,(x,y) in {"m1":("c_ttw <= rd_idx;","c_ttw <= rd_idx + 11'd1;"),"m2":("c_dhw <= rd_idx;","c_dhw <= dq_idx;"),"m3":("begin c_cmp <= 11'd0;","begin c_cmp <= 11'd1;")}.items():
    assert s.count(x)==1; open(w+"/%s.sv"%n,"w").write(s.replace(x,y))
PY
LIBS=$(ls $RTL/*.sv $RTL/*.v | grep -v lctx3_core.sv | tr '\n' ' ')
run(){ $Y -p "read_verilog -sv -DSYNTHESIS $LIBS; read_verilog -sv -DSYNTHESIS $1; chparam -set DQ_COPIES 1 qfd_sys_face_lctx3_core; hierarchy -top qfd_sys_face_lctx3_core; proc; cd qfd_sys_face_lctx3_core; delete c:* t:\$* %d; delete t:\$paramod*; async2sync; opt_clean; sat -set-init-zero -tempinduct -prove dq_inv_ok 1 -maxsteps 6 -verify" > $W/$2.log 2>&1; }
rc=0
run $W/good.sv good; grep -q "Induction step proven: SUCCESS" $W/good.log && echo "PROOF  good: PASS" || { echo "PROOF  good: FAIL"; rc=1; }
for m in m1 m2 m3; do run $W/$m.sv $m; grep -q "Induction step proven: SUCCESS" $W/$m.log && { echo "MUTANT $m: NOT CAUGHT"; rc=1; } || echo "MUTANT $m: CAUGHT"; done
echo "logs $W"; exit $rc
