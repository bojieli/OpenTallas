#!/usr/bin/env python3
"""coll_core package rank straps as driven die inputs (form of delta_signal_receivers_1101.py): PLAN.json, edited in place.

The model qfd_sigbump behind bump_pkg_s0, bump_pkg_s1 and bump_die_ps is a constant 0, so every die was rank 0.
Zero added cycles.  Needs the as-built rule bump_(?:pkg_s[01]|die_ps) -> qfd_sigbump_input (plan_of_record/asbuilt_pad*.json).
Positions are for the 1131.84 x 1589.76 um outline.  Check the emitted RTL with tools/die_plan/check_rank_bumps.py.
"""
import json
import sys
from pathlib import Path
X = {'pkg_s0': 824.032, 'pkg_s1': 836.064, 'die_ps': 848.032}
plan = Path(sys.argv[1])
p = json.loads(plan.read_text())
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
plan.write_text(json.dumps(p) + '\n')
