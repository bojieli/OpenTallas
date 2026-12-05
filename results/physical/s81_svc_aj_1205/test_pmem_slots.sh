#!/usr/bin/env bash
set -euo pipefail
out=$(realpath -m "${1:?pass an output directory on scratch}")
repo=$(git rev-parse --show-toplevel)
here=$(cd "$(dirname "$0")" && pwd)
ref=results/rtl/s81_T7_pmem_native_candidate_0830
sram=ot_sram_1r1w_256x256_m1_r0c0
mkdir -p "$out"
cd "$out"
for source in native_memory.sv native_capture.sv pmem_candidate.sv tb.sv; do
    git -C "$repo" show "HEAD:$ref/$source" > "$source"
done
git -C "$repo" show "HEAD:physical/asap7_memory_macros_v2/$sram/$sram.v" > sram.v
python3 - <<'PY'
from pathlib import Path
p = Path('pmem_candidate.sv')
s = p.read_text()
lo = s.index('reg latest_slot;')
hi = s.index('assign out_w=rp')
control = s[hi:s.index('// Like native payload')]
p.write_text(s[:lo] + """reg push_d;
always @(posedge clk) push_d <= push;
ot_t7_pmem_slots dut (.clk(clk), .pr(mutant==1 ? pr ^ 9'd2 : pr), .wa(wa), .pstep(pstep),
    .owner(owner), .push(mutant==2 ? push_d : push), .wp(mutant==3 ? !wp : wp), .wd(wd), .wm(wm), .slot0(slot0), .slot1(slot1));
""" + control + 'endmodule\n')
p = Path('tb.sv')
s = p.read_text()
assert s.count('FFdelta=-1020 macros=4') == 1
p.write_text(s.replace('FFdelta=-1020 macros=4', 'paired_macro_copies=2 macros=8'))
PY
vl=${VERILATOR:-$HOME/.local/opentallas-tools/verilator-5.050/bin/verilator}
"$vl" --binary --timing --top-module tb -Mdir obj -j 3 -Wno-fatal "$here/ot_t7_pmem_slots.sv" native_capture.sv native_memory.sv sram.v pmem_candidate.sv tb.sv >build.log 2>&1
for mutant in 0 1 2 3; do
    if obj/Vtb "+mutant=$mutant" >"mutant$mutant.log" 2>&1; then
        test "$mutant" = 0
        grep '^PMEM_NATIVE_PASS' "mutant$mutant.log"
    else
        test "$mutant" != 0
        grep '^PMEM_NATIVE_FAIL' "mutant$mutant.log"
    fi
done
