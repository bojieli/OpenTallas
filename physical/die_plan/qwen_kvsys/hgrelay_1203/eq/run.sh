#!/bin/bash
# KV-HGRELAY ownq proof.  usage: run.sh OUTDIR BBDIR   (BBDIR = a bound kv3_hg kit rtl/ with the SRAM _bb views and ot_hdc_*)
# PASS = (1) default synthesis folds owner.owner_q into ep strap flops, (2) keep_duplicate_modules keeps it,
#        (3) the two netlists are equivalent, (4) a gate netlist with the owner strap bit 0 inverted is NOT equivalent.
set -euo pipefail
H=$(cd "$(dirname "$0")" && pwd); export ROOT=$(cd "$H/../../../../.." && pwd) BB=$(readlink -f "$2")
Y=${YOSYS:-$HOME/.local/opentallas-tools/yosys-0.68/bin/yosys}
mkdir -p "$1"; cd "$1"
sed 's/owner_id(strap\[2:0\])/owner_id(strap[2:0] ^ 3'"'"'d1)/' $H/wrap.sv > wrap_mut.sv
cmp -s $H/wrap.sv wrap_mut.sv && { echo "mutant not applied"; exit 1; }
KEEP=0 OUT=k0 WRAP=$H/wrap.sv $Y -q -l k0.log -c $H/syn.tcl
KEEP=1 OUT=k1 WRAP=$H/wrap.sv $Y -q -l k1.log -c $H/syn.tcl
KEEP=1 OUT=mut WRAP=$PWD/wrap_mut.sv $Y -q -l mut.log -c $H/syn.tcl
n0=$(grep -c 'u_owner\.owner_q' k0.v || true); n1=$(grep -c 'u_owner\.owner_q' k1.v || true)
[ "$n0" -eq 0 ] && [ "$n1" -gt 0 ] || { echo "FAIL fold check n0=$n0 n1=$n1"; exit 1; }
GOLD=k0.il GATE=k1.il $Y -q -l eq.log -c $H/eq.tcl
grep -q "Equivalence successfully proven" eq.log
if GOLD=k0.il GATE=mut.il $Y -q -l eqmut.log -c $H/eq.tcl >/dev/null 2>&1; then echo "FAIL mutant proven"; exit 1; fi
u=$(grep -o "Found a total of [0-9]* unproven" eqmut.log | grep -o "[0-9]*")
p=$(grep -o "Of those cells [0-9]* are proven" eq.log | tail -1 | grep -o "[0-9]*")
for f in k0 k1; do echo "$f flops $(grep -c -E '^\s*always' $f.v)"; done
echo "PASS ownq: owner_q folded by default (0 refs), kept ($n1 refs); equivalent ($p cells proven); mutant unproven $u"
