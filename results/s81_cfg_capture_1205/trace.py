"""Extract cfg_d capture cells and their input/clock cones from OpenROAD write_verilog."""
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

text = Path(sys.argv[1]).read_text()
if re.search(r'^\s*assign ', text, re.M):
    raise ValueError("unexpected net aliases")
cells = {}
pins = defaultdict(list)
for match in re.finditer(r'^ (\w+) (\S+)\s+\((.*?)\);', text, re.M | re.S):
    master, inst, body = match.groups()
    con = dict(re.findall(r'\.(\w+)\(([^()]*)\)', body))
    cells[inst] = master, {p: n.strip() for p, n in con.items()}
    for p, n in cells[inst][1].items():
        pins[n].append((inst, p))

used = set()
rows = []
live = []
dead = []
def buffer(inst):
    master, con = cells[inst]
    assert master.startswith(('BUF', 'HB', 'INV')), (inst, master)
    assert set(con) == {'A', 'Y'}, (inst, con)
    used.add(inst)
    return master.startswith('INV')

for bit in range(48):
    net = f'cfg_d[{bit}]'
    route = []
    while True:
        (inst, p), = [(i, p) for i, p in pins[net] if p != 'Y']
        master, con = cells[inst]
        route.append(inst)
        if p == 'D':
            break
        assert p == 'A' and not buffer(inst)
        net = con['Y']
    used.add(inst)
    assert master in ('DFFHQNx1_ASAP7_75t_R', 'DFFLQNx1_ASAP7_75t_R')
    ck = con['CLK']
    clock_path = []
    inverted = False
    while ck != 'clk':
        (driver, _), = [(i, p) for i, p in pins[ck] if p == 'Y']
        inverted ^= buffer(driver)
        clock_path.append(driver)
        ck = cells[driver][1]['A']
    rising = master.startswith('DFFH') ^ inverted
    q = con.get('QN')
    loads = [i + '/' + p for i, p in pins[q] if i != inst] if q else []
    dummy = bit in (*range(29, 42), *range(43, 48))
    assert rising == dummy and bool(loads) != dummy
    assert (q is None) == dummy
    (dead if dummy else live).append((bit, inst))
    rows.append((bit, ' '.join(route), master, ' '.join(reversed(clock_path)),
                 'rise' if rising else 'fall', q or '-', ' '.join(loads) or '-'))

with open('trace.tsv', 'w') as out:
    writer = csv.writer(out, delimiter='\t', lineterminator='\n')
    writer.writerow(('bit','data_path_to_D','master','clk_path_from_port','edge','QN_net','QN_loads'))
    writer.writerows(rows)

# All slice cells and their named pin bindings come directly from the routed netlist.
# Probe formal QN hierarchically, so even the unused FFs retain open outputs.
with open('slice.v', 'w') as out:
    print('module slice(input clk, input [47:0] cfg_d, output [47:0] probe);', file=out)
    for inst in sorted(used):
        master, con = cells[inst]
        args = ', '.join(f'.{p}({n} )' for p, n in con.items())
        print(f'{master} {inst} ({args});', file=out)
    for bit, inst in live + dead:
        print(f'assign probe[{bit}] = {inst} .QN;', file=out)
    print('endmodule', file=out)
