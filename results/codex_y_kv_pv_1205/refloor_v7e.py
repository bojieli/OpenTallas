#!/usr/bin/env python3
"""CODEX-Y east-column street variant based on REFLOOR-KV. See row report for the actual movement."""
import json, os, sys
MOVES = {'kv3_pv_v7e': (r'^(pvg3_p\d|pv__u_g3_j)$', -17.28)}
inp, out, rep = sys.argv[1:4]
# the tools of the tree the row runs in: row_gate runs rows in its launch tree (rt tools, fork data)
cands = [os.getcwd(), os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(inp)))))),
         os.environ.get('OT_ROW_RT') or '', os.path.realpath('/srv/opentallas-scratch2/claude/rt/current')]
tools = next((c + '/tools/die_plan' for c in cands if c and os.path.isfile(c + '/tools/die_plan/street_lanes.py')), None)
if not tools:
    raise SystemExit('rows_kv_refloor_pv: no tools/die_plan/street_lanes.py under any of %s' % cands)
sys.path.insert(0, tools)
import re, street_lanes as SL
raw = json.load(open(inp))
log = []
for tn, (rx, dx) in MOVES.items():
    t = raw['partition_types'][tn]
    expected = {f"pvg3_p{i}": 685.104 for i in range(4)}
    expected["pv__u_g3_j"] = 803.52
    actual = {h["inst"]: h["origin_um"][0] for h in t["hard_cores"] if re.search(rx, h["inst"])}
    if actual != expected:
        raise ValueError(f"Unsupported starting floorplan: {actual}")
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
# All 38 landing branches on this type terminate at density-tap reset nodes.
# Resolve only plan-referenced taps and use the literal predecessor chain.
from pathlib import Path
import landing_remap as LM
baseline = json.load(open(inp))
pd = Path(inp).resolve().parent
root = pd.parents[3]
os.environ.setdefault('OT_REPO_ROOT', str(root))
import schema, reset_tree
tn = next(iter(MOVES))
old_t = baseline['partition_types'][tn]
new_t = raw['partition_types'][tn]
new_tree = reset_tree.for_type(schema.Plan(raw, pd / 'die_plan.json'), tn)
old_tree = old_t['clock']['landing_contract']['collector_tree']
old_nodes = {r['q']: r for r in old_tree['relays']}
finals = LM._rn_finals(old_t)
if set(finals.values()) != {'rst_n_t8'}:
    raise ValueError(f'Unexpected v7e finals {finals}')
o = old_nodes['rst_n_t8']
# The collector binds the origin to a receiver-side ring reset.  Select that
# source in the new ring and rebuild the literal preceding stages.
from clock_landings import ring_taps
from origin_raw import nearest_tap
new_ring = ring_taps(raw, tn)
ft0_source = next(s for s in old_t['clock']['landing_contract']['collector_local_sources'] if s['name']=='ft0_i')
xy = ft0_source['pin_xy_um']
if ft0_source['node'] != o['q']:
    raise ValueError("bound receiver and origin disagree")
ft0 = nearest_tap(new_t, new_ring, *xy)
newname = f'rst_n_t{ft0[0]}'
target_relay = next(r for r in new_tree['relays'] if r['q'] == newname)
print('ft0_i reset source', o['q'], '->', newname, 'at depth', target_relay['depth'], flush=True)
if target_relay['depth'] != o['depth']:
    raise ValueError("ft0 receiver reset changes the release depth")
prechanges, bad = LM.rstnode_apply(new_t,{i:(old,newname) for i,old in finals.items()},new_tree)
if bad:
    raise ValueError(bad)
receipt = LM._remap_plan(baseline, raw, root, pd, types=set(MOVES), resets='resel', adopt=False)
if receipt['rstnode_unresolved']:
    raise ValueError(receipt['rstnode_unresolved'])
# reset_resel also rebuilds raw branch terminals from the baseline.
# Rebind the 38 origin copies after that pass on the published candidate tree.
new_t = raw['partition_types'][tn]
published_tree = new_t['clock']['landing_contract']['collector_tree']
published_relay = next(r for r in published_tree['relays'] if r['q']==newname)
if published_relay['d'] != target_relay['d'] or published_relay['depth'] != target_relay['depth']:
    raise ValueError("published and solved receiver reset trees disagree")
current = LM._rn_finals(new_t)
if set(current) != set(finals):
    raise ValueError("reset reselection changed the set of receiver branches")
changes,bad = LM.rstnode_apply(new_t,{i:(old,newname) for i,old in current.items()},published_tree)
if bad:
    raise ValueError(bad)
new_t['clock']['landing_origin_raw'] = newname
log.append(dict(rule='FT0-ORIGIN',old=o['q'],new=newname,chains=len(changes)))
log.append(dict(rule='LANDING-REMAP', receipt=receipt))
json.dump(raw, open(out, 'w'), indent=1)
json.dump(dict(rows='codex_y_v7e', types=sorted(MOVES), cycles_changed=0, log=log), open(rep, 'w'), indent=1)
print('CODEX-Y wrote', out, 'and', rep)
