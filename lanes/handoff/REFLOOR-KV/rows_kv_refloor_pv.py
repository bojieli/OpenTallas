#!/usr/bin/env python3
"""REFLOOR-KV row 1 (owner 12-03 re-floor by the congestion map): rows_kv_refloor_pv.py PLAN_IN PLAN_OUT REPORT
kv3_pv_v8e: the 15 um east strip runs at use/cap p90 0.97 (MEASURED, 5_1_grt.odb); move the east pair stack and join 8.64 um
west (strip 14.7 -> 23.4 um). Outline, pins, windows and every cycle count unchanged."""
import json, os, sys
MOVES = {'kv3_pv_v8e': (r'^(pvg3_p\d|pv__u_g3_j)$', -8.64)}
inp, out, rep = sys.argv[1:4]
rt = os.path.realpath(os.environ.get('OT_ROW_RT') or '/srv/opentallas-scratch2/claude/rt/current')
sys.path.insert(0, rt + '/tools/die_plan')
import re, street_lanes as SL
raw = json.load(open(inp))
log = []
for tn, (rx, dx) in MOVES.items():
    t = raw['partition_types'][tn]
    boxes = [(h['origin_um'][0], h['origin_um'][1], h['origin_um'][0] + h['outline_um'][0], h['origin_um'][1] + h['outline_um'][1])
             for h in t['hard_cores'] if re.search(rx, h['inst'])]
    inside = lambda p: any(a - 3.5 < p[0] < c + 3.5 and b - 3.5 < p[1] < d + 3.5 for a, b, c, d in boxes)  # core or its pin ring
    # exact ft bit sites in a moved core's keep-off ring ride with that core (relative geometry unchanged; 8.64 um is on
    # the 4.32 placement grid), so they are lifted out for move_cores' footprint check and put back shifted
    near = lambda q: any(a - 8.64 < q[0] < c + 8.64 and b - 8.64 < q[1] < d + 8.64 for a, b, c, d in boxes)
    saved = []
    for s_ in t.get('ft_slots') or []:
        bs = s_.get('bit_sites_um')
        if bs and any(near(q) for st in bs for q in st):
            saved.append((s_, s_.pop('bit_sites_um')))
    # a core's own clock taps (named <core>.<pin>) are its pins: lifted out, then put back moved with the core
    names = [h['inst'] for h in t['hard_cores'] if re.search(rx, h['inst'])]
    ck = t.get('clock') or {}
    allt = ck.get('taps') or []
    own = [tp for tp in allt if any(str(tp.get('name', '')).startswith(n + '.') for n in names)]
    if own:
        ck['taps'] = [tp for tp in allt if tp not in own]
    SL.move_cores(None, tn, t, rx, dx, log)
    if own:
        for tp in own:
            tp['xy'] = [round(tp['xy'][0] + dx, 4), tp['xy'][1]]
        ck['taps'] = allt
    log.append(dict(rule='RIDE-TAPS', type=tn, taps=[tp['name'] for tp in own]))
    for s_, bs in saved:
        mv = [any(near(q) for q in st) for st in bs]      # a station (all its bits) rides as one
        s_['bit_sites_um'] = [[[round(q[0] + dx, 4), q[1]] for q in st] if m else st for st, m in zip(bs, mv)]
        s_['regs_um'] = [[round(q[0] + dx, 4), q[1]] if near(q) else q for q in s_.get('regs_um') or []]
        log.append(dict(rule='RIDE-FT', type=tn, slot=s_['name'], stations_moved=sum(mv), stations=len(mv)))
    # points that belong to a moved core (its clock taps / islands / reset and station pins) ride with it
    ride = []
    def shift(p, where):
        if inside(p):
            p[0] = round(p[0] + dx, 4); ride.append(where)
    isl = (t.get('clock') or {}).get('die_islands_um') or []
    for r in isl:
        if inside(r[:2]):
            r[0] = round(r[0] + dx, 4); r[2] = round(r[2] + dx, 4); ride.append('die_island')
    for c in (((t.get('clock') or {}).get('landing_contract') or {}).get('collector_tree') or {}).get('core_resets') or []:
        if c.get('pin_um'): shift(c['pin_um'], 'core_reset')
    for e in t.get('internal_stations') or []:
        for k in ('from_um', 'to_um'):
            if e.get(k): shift(e[k], 'ist ' + k)
    log.append(dict(rule='RIDE', type=tn, n=len(ride), what=ride))
json.dump(raw, open(out, 'w'), indent=1)
json.dump(dict(rows='rows_kv_refloor_pv', types=sorted(MOVES), cycles_changed=0, log=log), open(rep, 'w'), indent=1)
print('REFLOOR-KV rows:', log)
