#!/bin/bash
# KVT-HUBWI: combinational equivalence of the host parent: parent_src.sv against parent.sv with +define+KVHW_WIRE (every
# inserted stage / latch / relay modelled as a wire), the hr cores and other masters black-boxed.  usage: lec_kvhw.sh BINDDIR OUT   (ot_fdi_join2 black-boxed too: rtl/physical)
set -eu
B=$(cd "$1" && pwd); JOIN=$(cd "$1/../../../../.." && pwd)/rtl/physical/ot_fdi_join2.sv; OUT=$2; mkdir -p "$OUT"; Y=${YOSYS:-yosys}
python3 -I - "$B" "$OUT" <<'PY'
import glob, os, re, sys
b, out = sys.argv[1:3]
stubs = []
for f in sorted(glob.glob(b + "/wrappers_s/*/*.sv")):
    s = open(f).read()
    head = s[s.index("module "):]
    ports = re.findall(r"^\s*(?:input|output|inout)\s+wire[^;]*;", head, re.M)
    name = re.match(r"module\s+(\w+)\s*\((.*?)\);", head, re.S)
    stubs.append("(* blackbox *)\nmodule %s (%s);\n%s\nendmodule\n" % (name.group(1), name.group(2), "\n".join(ports)))
open(out + "/stubs.sv", "w").write("".join(stubs))
PY
TOP=qkd_host_root_admission_obsx_bo1_c45
cat > "$OUT/lec.ys" <<YS
read_verilog -sv $OUT/stubs.sv
read_verilog -sv -lib $JOIN
read_verilog -sv $B/parent_src.sv
hierarchy -check -top $TOP
proc; flatten; memory -nomap; memory_map; async2sync; opt_clean
rename $TOP gold
design -stash gold
read_verilog -sv $OUT/stubs.sv
read_verilog -sv -lib $JOIN
read_verilog -sv -DKVHW_WIRE $B/parent.sv
hierarchy -check -top $TOP
proc; flatten; memory -nomap; memory_map; async2sync; opt_clean
rename $TOP gate
design -stash gate
design -copy-from gold -as gold gold
design -copy-from gate -as gate gate
read_verilog -sv $OUT/stubs.sv
read_verilog -sv -lib $JOIN
equiv_make gold gate equiv
hierarchy -top equiv
equiv_struct
equiv_simple -seq 2
equiv_induct -seq 2
equiv_status -assert
YS
"$Y" -q -l "$OUT/lec.log" "$OUT/lec.ys" && rc=0 || rc=$?
grep -E "Found .* .equiv cells|Of those cells|Equivalence successfully proven|unproven" "$OUT/lec.log" | tail -8
echo "LEC_KVHW rc=$rc"; exit $rc
