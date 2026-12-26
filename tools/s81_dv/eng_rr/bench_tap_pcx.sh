#!/bin/bash
# bench_tap_pcx.sh [WORKDIR]: Engram tap with OT_SVC_TAP_PCX = 0,1,2,4,6 chain stages against the tap without stages, 3 seeds each,
# then 9 deliberate errors that must fail.  Needs VERILATOR (5.x) or verilator in PATH.
set -u; R=$(cd "$(dirname "$0")/../../.." && pwd); W=${1:-$(mktemp -d)}; V=${VERILATOR:-verilator}; mkdir -p "$W"; cd "$W" || exit 2
python3 - "$R" <<'P' || exit 2
import re, sys
s = open(sys.argv[1] + '/physical/die_plan/s81/bind/generated/dsdv_eng_rr.sv').read()
t = ''.join(m[0] + '\n' for m in re.finditer(r'^(?:\(\*[^\n]*?\*\)\s*)?module (dsdv_eng_tap\w*)\b.*?^endmodule', s, re.M | re.S))
assert len(re.findall(r'module dsdv_eng_tap\w*', t)) >= 5
open('tap.sv', 'w').write(t); open('ref.sv', 'w').write('`undef OT_SVC_TAP_PCX\n' + re.sub(r'\bdsdv_eng_tap', 'ref_dsdv_eng_tap', t))
M = dict(flag_early=("xb = x[PCX-2][4:0]", "xb = x[PCX-3][4:0]"), flag_ignores_valid=("!xb[0] && xb[4:1] == sx", "xb[4:1] == sx"), wrong_strap=("sx <= sid;", "sx <= sid ^ 4'd1;"),
         payload_not_delayed=("{1'b0, pcx[267:5]}", "{1'b0, pci[267:5]}"), owner_not_delayed=("WEST ? gen : pcx[4:1]", "WEST ? gen : pci[4:1]"), valid_not_delayed=("WEST ? 1'b0 : pcx[0]", "WEST ? 1'b0 : pci[0]"),
         one_slice_flag_dead=(".ms_x(ms[b])", ".ms_x(b == 7 ? 1'b0 : ms[b])"), control_flag_dead=(".ms_x(ms[NS])", ".ms_x(1'b0)"), one_stage_short=("assign pcx = x[PCX-1];", "assign pcx = x[PCX-2];"))
for k, (a, b) in M.items():
    assert t.count(a) == 1, k
    open(f'mut_{k}.sv', 'w').write(t.replace(a, b))
P
bad=0
one() { # NAME TAPFILE N -> prints the three verdicts
  "$V" --binary --timing -j 4 -Wno-fatal -Wno-lint -Wno-MULTIDRIVEN -Wno-BLKSEQ -DN=$3 -DOT_S81ENG_TAP_N32R2 -DOT_SVC_TAP_PCX=$3 --top-module tb --Mdir "o_$1" \
    "$R/rtl/lib/ot_rst_relay.sv" $(find "$R/rtl" -name ot_rst_relay_bounded32.sv | head -1) "$2" ref.sv "$R/tools/s81_dv/eng_rr/tb_tap_pcx.sv" > "o_$1.log" 2>&1 || { echo "BUILD FAILED $1"; return; }
  for s in 1 2 3; do "o_$1/Vtb" +SEED=$s | grep -E '^(PASS|FAIL)'; done; }
for n in 0 1 2 4 6; do o=$(one n$n tap.sv $n); echo "$o"; [ "$(grep -c ^PASS <<< "$o")" = 3 ] || bad=1; done
for f in mut_*.sv; do o=$(one m $f 4); if grep -q ^FAIL <<< "$o" && ! grep -q "^PASS\|BUILD" <<< "$o"; then echo "caught $f"; else echo "NOT CAUGHT $f: $o"; bad=1; fi; done
one n7 tap.sv 7 | grep -q "BUILD FAILED" && echo "7 stages refused" || { echo "7 stages NOT refused"; bad=1; }
[ $bad = 0 ] && echo "TAP_PCX PASS" || { echo "TAP_PCX FAIL"; exit 1; }
