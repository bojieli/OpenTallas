#!/usr/bin/env python3
"""AUTOLOOP adapter of the S81 DSDV slices (dsdv_slice_*).  State 12-03: the per-path dsdv cause table is not posted and
the redesign (FABLE-REVIEW-S81-SETUP REDESIGN PROPOSAL, option A: slice tiles; first step RTL partition) has no knob yet.

  s81_dsdv.py probe --type T
  s81_dsdv.py apply --request cut_request.json --out DIR [--root REPO] [--plan PLAN.json] [--no-lag-table]

What exists: n stages on a whole die bus of the type (plan internal_stations rows, tools/die_plan/autoclose_rows.py; die
lanes repriced by row_normalize).  What does not: a die-level consumer in this loop (DIECOMP owns it) and a slice
lock-step bench for it.  So a bus stage is answered REFUSED NO-CONSUMER, carrying the candidate plan ops and the lag
(x_candidate) for DIECOMP; nothing is applied and no lag entry is written.
"""
import json
import os
import re
import sys

import s81_lss_common as C
import s81_leaf

sys.path.insert(0, os.path.join(C.ROOT, 'tools/die_plan'))

TYPE_RE = re.compile(r'dsdv_slice_')
REP = 'dsdv_slice_c1x_C__t4'


def bus_of(q):
    """the die bus a bundle is on, from a bound station instance u_ist_<bus>_<k> or a port <bus>[bits]"""
    m = re.search(r'u_ist_([a-z][a-z0-9]*(?:_[a-z0-9]+)*?_[oi]\d+)_\d+', C.text_of(q))
    if m:
        return m.group(1)
    if q['family'] == 'PORT':
        for end in ('from', 'to'):
            p = (q['bundle'].get(end) or {}).get('pin_or_port') or ''
            m = re.match(r'([a-z]\w*_[oi]\d+)(?:\[|$)', p)
            if m:
                return m.group(1)
    return None


def candidate(plan, typ, bus, n):
    """-> (ops, reason) from the existing bus-station generator"""
    if plan is None:
        return [], 'no readable plan (--plan)'
    import autoclose_rows
    ops, rep = autoclose_rows.build({'lag': {bus: n}}, typ, plan)
    return ops, '' if ops else '; '.join(str(r.get('why')) for r in rep['report']) or 'no row for bus ' + bus


def probe(a):
    return {'type': a.type, 'representative': REP,
            'support': {'FF': 'NO: whole-bus candidate only (NO-CONSUMER); glue stages are a tile partition not written',
                        'PORT': 'NO: same', 'MACRO': 'NO: dsdv cause table pending', 'LOOP': 'NO',
                        'RESET': 'NO', 'RESEAT': 'NO: outline fixed by tile redesign'}}


def apply(a, req):
    typ = req['type']
    if not TYPE_RE.match(typ):
        return C.finish('s81_dsdv', a, req, [C.refused(q['id'], 'NOT-MY-FAMILY', 'not a dsdv slice') for q in req['requests']])
    try:
        plan = json.load(open(a.plan or s81_leaf.default_plan()))
    except (OSError, ValueError):
        plan = None
    results = []
    for q in req['requests']:
        bus = bus_of(q)
        if q['construct'] != 'stage' or q['family'] not in ('FF', 'PORT', 'MACRO') or bus is None:
            results.append(C.refused(q['id'], 'NO-GENERATOR-KNOB', 'dsdv %s / %s bundle inside the slice glue: no knob '
                                     '(redesign: slice tile partition not written; cause table pending)'
                                     % (q['family'], q['construct'])))
            continue
        n = C.asked(q, 'stages')
        ops, why = candidate(plan, typ, bus, n)
        if not ops:
            results.append(C.refused(q['id'], 'NO-GENERATOR-KNOB', 'bus %s: %s' % (bus, why)))
            continue
        r = C.refused(q['id'], 'NO-CONSUMER', 'bus %s + %d stage(s) has plan ops (x_candidate) but its lag is a die lane '
                      'latency: consumer and exactness are DIECOMP\'s' % (bus, n))
        r['x_candidate'] = {'tool': 'tools/die_plan/autoclose_rows.py', 'bus': bus, 'ops': ops,
                            'lag': [C.lag('die:%s:bus:%s' % (typ, bus), n)]}
        results.append(r)
    return C.finish('s81_dsdv', a, req, results)


def extra(p):
    p.add_argument('--plan', default=os.environ.get('OT_AUTOLOOP_PLAN', ''))


def main(argv=None):
    return C.cli('s81_dsdv', __doc__, probe, apply, argv, extra)


if __name__ == '__main__':
    sys.exit(main())
