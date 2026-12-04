#!/usr/bin/env python3
"""AUTOLOOP / S81 leaf generator: n more core<->core stations on one link class of one leaf type, as plan rows.

  rows_s81_leaf_cs.py IN_PLAN OUT_PLAN REPORT --type T [--add CLASS:N ...]
      (row_gate row form "script:<this>::{in} {out} {report} --type T --add vni:1")

Every internal_stations row of CLASS (kit_istations.core_class) at the class's deepest depth gets N more register sites at
the midpoints of its longest hops, so plan depth = old + N; the die netlist's LF_CS_<CLASS>_D is then restaged from the
plan (stage_lfcs_netlist.py) and gated by leaf_cs_depth.  A class with no station row in the type refuses (it needs a
sited floorplan row).  No --add: OUT is a byte copy of IN.
"""
import argparse
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


class RowError(ValueError):
    pass


def class_rows(plan, tname):
    """{class: [(index, row)]} of the core<->core station rows of one type"""
    import kit_istations as KI
    t = (plan.get('partition_types') or {}).get(tname)
    if t is None:
        raise RowError('type %s not in plan' % tname)
    out = {}
    for i, e in enumerate(t.get('internal_stations') or []):
        if str(e.get('conn', '')).startswith('bus:'):
            continue
        c = KI.core_class(e)[0]
        if c is not None:
            out.setdefault(c, []).append((i, e))
    return out


def depths(plan, tname):
    return {c: max(len(e.get('regs_um') or []) for _, e in v) for c, v in class_rows(plan, tname).items()}


def ops_for(plan, tname, add):
    """add = {class: n} -> plan ops (apply_ops.py form)"""
    from autoclose_rows import add_regs
    rows = class_rows(plan, tname)
    ops = []
    for c, n in sorted(add.items()):
        if c not in rows:
            raise RowError('type %s has no station row of class %s: a sited floorplan row is needed' % (tname, c))
        deep = max(len(e.get('regs_um') or []) for _, e in rows[c])
        for i, e in rows[c]:
            if len(e.get('regs_um') or []) != deep:
                continue
            if 'from_um' not in e or 'to_um' not in e:
                raise RowError('station row %d of class %s has no from_um / to_um' % (i, c))
            ops.append({'op': 'replace', 'path': '/partition_types/%s/internal_stations/%d/regs_um' % (tname, i),
                        'old': e.get('regs_um') or [], 'value': add_regs(e, n)})
    return ops


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('plan_in'); p.add_argument('plan_out'); p.add_argument('report')
    p.add_argument('--type', required=True)
    p.add_argument('--add', action='append', default=[], metavar='CLASS:N')
    a = p.parse_args(argv)
    add = {}
    for s in a.add:
        c, _, n = s.partition(':')
        add[c] = int(n)
    if not add:
        shutil.copyfile(a.plan_in, a.plan_out)
        Path(a.report).write_text(json.dumps({'ops': []}) + '\n')
        return 0
    plan = json.loads(Path(a.plan_in).read_text())
    try:
        ops = ops_for(plan, a.type, add)
    except RowError as e:
        print('rows_s81_leaf_cs: %s' % e, file=sys.stderr)
        return 1
    for o in ops:
        parts = o['path'].strip('/').split('/')
        cur = plan
        for k in parts[:-1]:
            cur = cur[int(k)] if isinstance(cur, list) else cur[k]
        cur[parts[-1]] = o['value']
    Path(a.plan_out).write_text(json.dumps(plan, indent=1) + '\n')
    Path(a.report).write_text(json.dumps({'type': a.type, 'add': add, 'ops': ops}, indent=1) + '\n')
    print('rows_s81_leaf_cs: %d row(s) of %s' % (len(ops), a.type))
    return 0


if __name__ == '__main__':
    sys.exit(main())
