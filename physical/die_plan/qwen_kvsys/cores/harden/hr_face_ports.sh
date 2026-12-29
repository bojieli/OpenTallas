#!/bin/bash
# KVHR2 10-26: hr face recut for one core: yosys pre.json -> hr_face_ports.py -> <mod>.v ; equiv proof + mutant.
# usage: hr_face_ports.sh CORE_JSON OUTDIR   (run inside the ORFS image; yosys on PATH or ORFS install)
# DIE-KV-3/CORETX 10-27: optional HR_RETIME_IN="pin[i] ..." -> hr_face_ports.py --retime-in (0-cycle face capture flop
# for an input whose cone ends in one flop, e.g. core_tx u_ctrl__package_abort[0]); unset = unchanged.
set -e
CJ=$1; O=$2; mkdir -p $O
HERE=$(cd $(dirname $0) && pwd)
Y=${YOSYS:-/OpenROAD-flow-scripts/tools/install/yosys/bin/yosys}
MOD=$(python3 -c "import json;print(json.load(open('$CJ'))['module'])")
FILES=$(python3 -c "import json;print(' '.join(json.load(open('$CJ'))['files']))")
INC=$(for f in $FILES; do echo -n "-I$(dirname $f) "; done)
# Opt-in controller profile: inspect the actual flops inside kept helper modules.
FLAT=""
if [ "${HR_FULL_FLATTEN:-0}" = 1 ]; then
  FLAT="setattr -mod -unset keep_hierarchy
flatten"
fi
MAC="eq/t:ot_sram* ${HR_EXTRA_MACROS:-}"
# 12-28 KV-SIGN: the sources are read with read_slang. yosys 0.68 read_verilog gives an EARLIER nested nonblocking
# assignment priority over a later unconditional one (clocked `if(a) if(b).. else q<=0; end q<=d;`), against the LRM:
# core_tx abort_q was built as d & !clear. The pre-vs-post proofs below cannot see it (both start from pre.json).
# --compat=vcs as lec.py uses it: the sources declare some regs after first use (ot_link_afifo), which plain
# read_slang rejects.
# opt_dff turns slang's $aldff (constant load) into $adff and bwmuxmap lowers $bwmux, which write_verilog would
# otherwise emit as an instance of an undefined module.
cat > $O/pre.ys <<YS
read_slang --compat=vcs --ignore-assertions -DSYNTHESIS $INC --top $MOD $FILES
hierarchy -top $MOD
proc
flatten
$FLAT
memory_collect
opt_clean
opt_expr -keepdc
opt_dff -nodffe -nosdff -keepdc
bwmuxmap
opt_clean
write_json $O/pre.json
YS
$Y -q -l $O/pre.log $O/pre.ys
RT=""; for p in ${HR_RETIME_IN:-}; do RT="$RT --retime-in $p"; done
[ "${HR_PRESERVE_PORT_SHAPE:-0}" != 1 ] || RT="$RT --preserve-port-shape"
[ "${HR_ALL_PRIVATE_OUT:-0}" != 1 ] || RT="$RT --all-private-out"
# DIE-KV-60 ctlin 11-01: optional HR_SHARED_CAPTURE_IN="pin[i] ..." -> --shared-capture-in (one face capture flop +
# per-load reset qualifier for an input captured by flops that differ only in their async reset); unset = unchanged.
for p in ${HR_SHARED_CAPTURE_IN:-}; do RT="$RT --shared-capture-in $p"; done
python3 $HERE/hr_face_ports.py transform $O/pre.json $O/post.json $O/hr_face_ports.json --top $MOD $RT
python3 $HERE/hr_face_ports.py transform $O/pre.json $O/mut.json $O/hr_face_ports_mut.json --top $MOD --mutant $RT > /dev/null
cat > $O/emit.ys <<YS
read_json $O/post.json
select $MOD
write_verilog -selected $O/$MOD.v
YS
$Y -q -l $O/emit.log $O/emit.ys
# no absolute paths in the kit RTL (evidence reads repo-relative paths): drop the yosys src attributes; macro
# escaped instance identities remain intact so equivalence merges the SAME macro, not independent free outputs.
python3 - $O/$MOD.v <<'PY'
import re, sys
p = sys.argv[1]; t = open(p).read()
t = re.sub(r'\(\* src = "[^"]*" \*\)\s*', '', t)
open(p, 'w').write(t)
PY
for V in post mut; do
cat > $O/eq_$V.ys <<YS
read_json $O/pre.json
memory_share
memory_map
rename $MOD gold
design -stash g
read_json $O/$V.json
memory_share
memory_map
rename $MOD gate
design -copy-from g -as gold gold
equiv_make gold gate eq
hierarchy -top eq
expose -evert $MAC
async2sync
equiv_simple -seq 2
equiv_induct -seq 2
equiv_status -assert
YS
set +e; $Y -q -l $O/eq_$V.log $O/eq_$V.ys > /dev/null 2>&1; echo "$V rc=$?" >> $O/eq_rc.txt; set -e
done
# round trip: the emitted kit RTL itself vs pre
# KV-KITS-5 10-28: write_verilog emits multi-bit flops (e.g. a 2-stage reset synchroniser) as reg _NNN_ + 
# assign {sync_rst_n, pipe[0]} = _NNN_; read back, readers of _NNN_[1] are not merged by equiv_make, so equiv_induct
# sees a free gate-side reset (14 false unproven regs on cdc_pc/cdc_ch). rename -hide + opt_clean makes the named
# alias canonical; ports and named state are unchanged, so the proof is not weakened.
BB=$(python3 -c "import json;print(' '.join(f for f in json.load(open('$CJ'))['files'] if f.endswith('_bb.v')))")
BBF=""; [ -n "$BB" ] && BBF="read_verilog -sv -DSYNTHESIS $BB"
cat > $O/eq_v.ys <<YS
read_json $O/pre.json
memory_share
memory_map
rename $MOD gold
design -stash g
read_verilog -sv $O/$MOD.v
$BBF
hierarchy -top $MOD
proc
memory_collect
memory_share
memory_map
rename -hide w:_*_
opt_clean
rename $MOD gate
design -copy-from g -as gold gold
equiv_make gold gate eq
hierarchy -top eq
expose -evert $MAC
async2sync
equiv_simple -seq 2
equiv_induct -seq 2
equiv_status -assert
YS
set +e; $Y -q -l $O/eq_v.log $O/eq_v.ys > /dev/null 2>&1; echo "emitted_v rc=$?" >> $O/eq_rc.txt; set -e
cat $O/eq_rc.txt
# The job status must report failed or incomplete proofs; the generator checks
# the same receipt before consuming the emitted RTL.
python3 - "$O/eq_rc.txt" <<'PY'
import pathlib, sys
actual = pathlib.Path(sys.argv[1]).read_text().split()
expected = ['post', 'rc=0', 'mut', 'rc=1', 'emitted_v', 'rc=0']
if actual != expected:
    raise SystemExit('HR face proof FAIL or incomplete: ' + ' '.join(actual))
PY
