#!/usr/bin/env bash
# lep_order.sh OUT : measures at which relative dates two words meet at an end slice (portfix lep + dsdv_mu_land) and compares the
# result with the constants of tools/s81_dv/layer_prog/calendar_order_check.py.  cwd = repo root.  Last line LEP_ORDER PASS / FAIL.
set -u
O=$(realpath -m "${1:?out}"); mkdir -p "$O"
V=verilator; [ -x ~/.local/opentallas-tools/verilator-5.050/bin/verilator ] && V=~/.local/opentallas-tools/verilator-5.050/bin/verilator
LIB="rtl/common/ot_link_credit.sv rtl/lib/ot_rst_relay.sv rtl/lib/ot_rst_relay_tree3.sv rtl/lib/ot_sram_oldread_wreg.sv rtl/lib/ot_sram_showahead_1r1w.sv
 physical/asap7_memory_macros/ot_sram_1r1w_32x128_m1/ot_sram_1r1w_32x128_m1.v physical/asap7_memory_macros_v2/ot_sram_1r1w_512x128_m4_r2c2/ot_sram_1r1w_512x128_m4_r2c2.v"
$V --binary --timing -O1 -j 6 --x-assign 0 --x-initial 0 -Wno-fatal -Wno-WIDTH -Wno-TIMESCALEMOD -Wno-MULTIDRIVEN -Wno-lint -Wno-style \
  --top-module tb_s81sl_lep_order --Mdir "$O/obj" $LIB physical/die_plan/s81/bind/source_modules/portfix178/ot_s81sl_slice_lep.sv \
  rtl/dsrom_sys/s81_dv/slice/dsdv_mu_land.sv rtl/dsrom_sys/s81_dv/slice/test/tb_s81sl_lep_order.sv > "$O/build.log" 2>&1 || { grep -m6 -A2 %Error "$O/build.log"; echo LEP_ORDER FAIL; exit 1; }
"$O/obj/Vtb_s81sl_lep_order" > "$O/run.txt" 2>&1
python3 - "$O/run.txt" <<'P'
import re, sys
sys.path.insert(0, 'tools/s81_dv')
from layer_prog import calendar_order_check as C
t = open(sys.argv[1]).read(); s, bad = C.PIN_TO_SLOT, []
R = {}
for m in re.finditer(r'ORDER mode (\d) off (-?\d+) fault (\d) stamps (\d+) land_fault (\d) replay_after (-?\d+)', t):
    a = list(map(int, m.groups())); R.setdefault(a[0], {})[a[1]] = a[2:]
def want(what, got, exp):
    print(f'{what}: measured {got}, table {exp}'); bad.extend([] if got == exp else [what])
faults = lambda k: [o for o, v in sorted(R[k].items()) if v[0]]
want('tree word against ring word', faults(0), [s['ring'] - s['tree']])
want('query word against ring word', faults(1), [s['ring'] - s['query']])
want('query word against tree word', faults(4), [s['tree'] - s['query']])
full = [o for o, v in R[2].items() if v[1] == 4]
want('no fault when a window is late', faults(2), [])
want('window lead is on the safe side', max(full) <= -(C.MIN_LEAD - 1) and -C.MIN_LEAD in full and 0 not in full, True)
want('second window faults only before the last word', faults(3), [-4, -3, -2, -1])
want('replay before the store is full', [o for o, v in sorted(R[5].items()) if v[2]], [-2, -1, 0])
want('replay command to first word', {v[3] for v in R[5].values() if not v[2]}, {C.REPLAY_TO_SLOT - 1})
ok = 'ORDER_END' in t and not bad
print('LEP_ORDER', 'PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
P
