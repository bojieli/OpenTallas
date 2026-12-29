#!/usr/bin/env python3
"""coll_core fault return: make the first OR chain equal to the priced row.

delta_collcore_fault_org_1228.py PLAN.json      edited in place

The row bus:io_collective__fault carries the priced chain in regs_um and three OR chains in or_groups; kit_istations requires
or_groups[0].regs_um == regs_um and stops the kit at kit_topology otherwise.  Placement rows only: no depth, no added cycle.
Refused unless exactly one such row exists with chains of equal depth.
"""
import json
import sys
from pathlib import Path


def apply(p):
    rows = [r for r in p['partition_types']['coll_core']['internal_stations']
            if r.get('conn') == 'bus:io_collective__fault' and r.get('or_groups')]
    assert len(rows) == 1, f'{len(rows)} fault rows with or_groups'
    r = rows[0]
    g = r['or_groups'][0]
    assert len(g['regs_um']) == len(r['regs_um']), (g['regs_um'], r['regs_um'])
    old = g['regs_um']
    g['regs_um'] = [list(x) for x in r['regs_um']]
    return old, g['regs_um']


if __name__ == '__main__':
    plan = Path(sys.argv[1])
    p = json.loads(plan.read_text())
    old, new = apply(p)
    plan.write_text(json.dumps(p) + '\n')
    print('coll_core fault OR chain 0', old, '->', new)
