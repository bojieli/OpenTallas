#!/usr/bin/env python3
"""coll_core package rank straps as driven die inputs (form of delta_signal_receivers_1101.py).

delta_rank_pads_1226.py PLAN.json ASBUILT.json      both edited in place, or neither

The model qfd_sigbump behind bump_pkg_s0, bump_pkg_s1 and bump_die_ps is a constant 0, so every die was rank 0.
Zero added cycles.  Row and as-built rule belong together: with the rule alone every QC bind stops (VARIANT_NEW_INPUT), so the
shared plan_of_record/asbuilt_pad*.json do not hold it until the plan of record has the row.
Positions are for the 1131.84 x 1589.76 um outline.  Check the emitted RTL with tools/die_plan/check_rank_bumps.py.
"""
import json
import sys
from pathlib import Path
X = {'pkg_s0': 824.032, 'pkg_s1': 836.064, 'die_ps': 848.032}
RULE = dict(inst='bump_(?:pkg_s[01]|die_ps)', module='qfd_sigbump_input',
            reason='coll_core package rank straps (rank = 4 die_ps + pkg_s): the line side is a real die input, pad_i exported by '
                   'bump_ports, zero added cycles. The model qfd_sigbump is a constant 0 and would make every die rank 0')
plan, asbuilt = map(Path, sys.argv[1:])
p, ab = json.loads(plan.read_text()), json.loads(asbuilt.read_text())
t = p['partition_types']['coll_core']
assert t['outline_um'] == [1131.84, 1589.76], t['outline_um']
found = []
for e in t['contents']:
    k = e['inst'].removeprefix('u_bump_')
    if e['inst'].startswith('u_bump_') and k in X:
        e['module'] = 'qfd_sigbump_input'
        e['bump_ports'] = [dict(pin='pad_i', dir='input', width=1,
            note='Package rank strap (rank = 4 die_ps + pkg_s), static before the clocks start; driven die input, zero added cycles')]
        found.append(k)
assert sorted(found) == sorted(X), found
names = {f'bump_bump_{k}_pad_i': x for k, x in X.items()}
t['pads'] = [q for q in t.get('pads', []) if q['name'] not in names] + [
    dict(name=n, dir='in', width=1, layer='M7', sites_um=[[x, 1160.064]],
         note='Package rank strap pad; static level, no analog receiver claim') for n, x in names.items()]
rules = ab.setdefault('substitute_inst', [])
if RULE['inst'] not in [r['inst'] for r in rules]:
    rules.insert(0, RULE)
plan.write_text(json.dumps(p) + '\n')
asbuilt.write_text(json.dumps(ab, indent=1))
