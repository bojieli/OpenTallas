#!/usr/bin/env python3
"""Members of one interface group (data, valid, address used on one edge) must arrive with equal cycles.

    iface_groups.py PLAN.json          exit 0 every group equal, 1 a group is torn, 2 unusable plan

The groups are iface_groups.json; the cycles come from the plan given, never from a copied table."""
import fnmatch
import json
import sys
from pathlib import Path

TABLE = Path(__file__).with_name('iface_groups.json')


def port_depths(rows, inst, port):
    """D values of the relay_depth rows on one sink port ({0} without a row; several values = the bits of the port differ)"""
    return {int(r['D']) for r in rows if r.get('inst') == inst and r.get('port') == port and r.get('side', 'sink') == 'sink'} or {0}


def compare(plan, table=None):
    """[dict(group, where, cycles {member: cycles or list}, basis, torn)] for every group the plan has"""
    table = table or json.loads(TABLE.read_text())
    lanes = (plan.get('latency') or {}).get('lanes') or {}
    out = []
    for g in table['lanes']:
        for e in g['ends']:
            m = [x.format(e=e) for x in g['members']]
            have = [k for k in m if k in lanes]
            if not have:
                continue
            if len(have) != len(m):
                raise ValueError(f'{g["id"]} at {e}: plan has {have}, not {sorted(set(m) - set(have))}')
            c = {k: lanes[k]['cycles'] for k in m}
            out.append(dict(group=g['id'], where=e, cycles=c, basis=g['basis'], torn=len(set(c.values())) > 1))
    for tn, t in sorted((plan.get('partition_types') or {}).items()):
        rows = t.get('relay_depth') or []
        for g in table['rows']:
            for inst in sorted({r.get('inst') for r in rows if fnmatch.fnmatchcase(str(r.get('inst')), g['inst'])}):
                c = {p: sorted(port_depths(rows, inst, p)) for p in g['ports']}
                if all(v == [0] for v in c.values()):
                    continue
                out.append(dict(group=g['id'], where=f'{tn}/{inst}', cycles=c, basis=g['basis'],
                                torn=len({x for v in c.values() for x in v}) > 1))
    return out


def torn(plan, table=None):
    return [r for r in compare(plan, table) if r['torn']]


def main(argv=None):
    a = argv if argv is not None else sys.argv[1:]
    if len(a) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        rows = compare(json.loads(Path(a[0]).read_text()))
    except (OSError, ValueError, KeyError) as exc:
        print(f'IFACE_GROUPS unusable input: {exc}', file=sys.stderr)
        return 2
    bad = [r for r in rows if r['torn']]
    print(json.dumps(dict(groups=len(rows), torn=bad)))
    return 1 if bad or not rows else 0


if __name__ == '__main__':
    sys.exit(main())
