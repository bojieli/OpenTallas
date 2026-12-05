#!/usr/bin/env python3
"""rows_kv_pvcong.py PLAN_IN PLAN_OUT REPORT -- PV-CONG 12-05 re-floor of kv3_pv_v12e / kv3_pv_v7 inside their outlines
(on rows_kv_refloor_pv.py / KV-PVSTRIP): a pair column + its join moves into the middle strip so the narrow outer strip that
carries the S-face feed-through channels and forwarded clocks widens (GRT-0229 / PV congestion).  0 cycles, outline, die and
pins unchanged.  Defaults = the gated widths (row gates PV-CONG gate_v12e_g plan 38aec38c09bc and gate_v7g plan 8c2af7fb2937,
base KV c2100m plan 5974a7f6a577):
  kv3_pv_v12e: east column -34.56 um (strip 14.74 -> 49.3)
  kv3_pv_v7:   east column -25.92 um (strip 51.84 -> 77.8), west column +34.56 um (strip 14.74 -> 49.3)
Stations, ft bit sites and soft landing bands the column would cover ride with it; the landing origin reset node is the one the
strict bind emits (ORIGIN below, or raw_origin_sync from env PVCONG_BIND_ERRORS after another width).
Env PVCONG_TYPES (comma list), PVCONG_<v12e|v7>_{E,W} (um), PVCONG_HOP_MAX (default 410)."""
import json, os, sys
def _w(t, s, d): return float(os.environ.get('PVCONG_%s_%s' % (t, s), d))
MOVES = {
 'kv3_pv_v12e': [(r'^(pvg3_p\d|pv__u_g3_j|cl_i_astk_E__.*)$', -_w('v12e', 'E', 34.56)),
                 (r'^(pvg1_p\d|pv__u_g1_j|cl_i_pvw__u_TNQN_N_rN_b_d[23])$', _w('v12e', 'W', 0))],
 'kv3_pv_v7':   [(r'^(pvg0_p\d|pv__u_g0_j)$', _w('v7', 'W', 34.56)),
                 (r'^(pvg2_p\d|pv__u_g2_j)$', -_w('v7', 'E', 25.92))],
}
if os.environ.get('PVCONG_TYPES'):
    MOVES = {k: v for k, v in MOVES.items() if k in os.environ['PVCONG_TYPES'].split(',')}
inp, out, rep = sys.argv[1:4]
# the tools of the tree the row runs in: row_gate runs rows in its launch tree (rt tools, fork data)
cands = [os.getcwd(), os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(inp)))))),
         os.environ.get('OT_ROW_RT') or '', os.path.realpath('/srv/opentallas-scratch2/claude/rt/current')]
tools = next((c + '/tools/die_plan' for c in cands if c and os.path.isfile(c + '/tools/die_plan/street_lanes.py')), None)
if not tools:
    raise SystemExit('rows_kv_refloor_pv: no tools/die_plan/street_lanes.py under any of %s' % cands)
sys.path.insert(0, tools)
import re, street_lanes as SL
HOP_MAX = float(os.environ.get('PVCONG_HOP_MAX', '410'))
fails = []
def hops(pts):
    return [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(pts, pts[1:])]
def balance(ends0, regs, ends1, lim, blocked, W_, H_):
    """move registers (coordinate descent on the 4.32 grid, off every core ring) until no adjacent hop exceeds lim"""
    regs = [list(q) for q in regs]
    for _ in range(12):
        if max(hops(ends0 + regs + ends1), default=0) <= lim:
            break
        for k in range(len(regs)):
            def cost(q):
                h = hops(ends0 + regs[:k] + [q] + regs[k + 1:] + ends1)
                return (max(max(h, default=0) - lim, 0), sum(max(v - lim, 0) for v in h), max(h, default=0), abs(q[0] - regs[k][0]) + abs(q[1] - regs[k][1]))
            cand = [[round(regs[k][0] + i * 4.32, 4), round(regs[k][1] + j * 4.32, 4)] for i in range(-16, 17) for j in range(-8, 9)]
            cand = [regs[k]] + [q for q in cand if 5.4 < q[0] < W_ - 5.4 and 5.4 < q[1] < H_ - 5.4 and not blocked(q)]
            regs[k] = min(cand, key=cost)
    return regs
raw = json.load(open(inp))
log = []
for tn, rx, dx in [(k, r, d) for k, v in MOVES.items() for r, d in v if d]:
    t = raw['partition_types'][tn]
    boxes = [(h['origin_um'][0], h['origin_um'][1], h['origin_um'][0] + h['outline_um'][0], h['origin_um'][1] + h['outline_um'][1])
             for h in t['hard_cores'] if re.search(rx, h['inst'])]
    inside = lambda p: any(a - 3.5 < p[0] < c + 3.5 and b - 3.5 < p[1] < d + 3.5 for a, b, c, d in boxes)  # core or its pin ring
    # exact ft bit sites in a moved core's keep-off ring ride with that core (relative geometry unchanged; 8.64 um is on
    # the 4.32 placement grid), so they are lifted out for move_cores' footprint check and put back shifted
    near = lambda q: any(a - 8.64 < q[0] < c + 8.64 and b - 8.64 < q[1] < d + 8.64 for a, b, c, d in boxes)
    newboxes = [(a + dx, b, c + dx, d) for a, b, c, d in boxes]
    swept = lambda q: any(a - 8.64 < q[0] < c + 8.64 and b - 8.64 < q[1] < d + 8.64 for a, b, c, d in newboxes)
    saved = []
    for s_ in t.get('ft_slots') or []:
        bs = s_.get('bit_sites_um')
        if bs and any(near(q) or swept(q) for st in bs for q in st):
            saved.append((s_, s_.pop('bit_sites_um')))
    # a core's own clock taps (named <core>.<pin>) are its pins: lifted out, then put back moved with the core
    names = [h['inst'] for h in t['hard_cores'] if re.search(rx, h['inst'])]
    ck = t.get('clock') or {}
    allt = ck.get('taps') or []
    own = [tp for tp in allt if any(str(tp.get('name', '')).startswith(n + '.') for n in names)]
    if own:
        ck['taps'] = [tp for tp in allt if tp not in own]
    # internal stations: ends on a moved core are its pins (ride); registers in the core's ring or newly covered ride too;
    # then every chain past max(base, 400 um) is re-balanced (registers only, same count: 0 cycles) before move_cores checks
    allb = []
    for h in t['hard_cores']:
        ox = h['origin_um'][0] + (dx if h['inst'] in names else 0.0)
        allb.append((ox, h['origin_um'][1], ox + h['outline_um'][0], h['origin_um'][1] + h['outline_um'][1]))
    blocked = lambda q: any(a - 3.5 < q[0] < c + 3.5 and b - 3.5 < q[1] < d + 3.5 for a, b, c, d in allb)
    W_, H_ = t['outline_um']
    for e in t.get('internal_stations') or []:
        rg = e.get('regs_um') or []
        f0, t0 = e.get('from_um'), e.get('to_um')
        base_h = max(hops(([f0] if f0 else []) + rg + ([t0] if t0 else [])), default=0)
        ends = 0
        for k in ('from_um', 'to_um'):
            p = e.get(k)
            if p and inside(p):
                e[k] = [round(p[0] + dx, 4), p[1]]; ends += 1
        if not rg:
            continue
        mv = [near(q) or swept(q) for q in rg]
        if not (ends or any(mv)):
            continue
        new_rg = [[round(q[0] + dx, 4), q[1]] if m else list(q) for q, m in zip(rg, mv)]
        e0 = [e['from_um']] if e.get('from_um') else []
        e1 = [e['to_um']] if e.get('to_um') else []
        lim = max(base_h, 400.0)
        new_rg = balance(e0, new_rg, e1, lim, blocked, W_, H_)
        h = max(hops(e0 + new_rg + e1), default=0)
        log.append(dict(rule='IST', type=tn, conn=e.get('conn'), max_hop_um=[round(base_h, 1), round(h, 1)]))
        if h > HOP_MAX:
            fails.append('station %s %s hop %.1f -> %.1f um' % (tn, e.get('conn'), base_h, h))
        if e.get('bit_sites_um') and new_rg != rg:
            fails.append('station %s %s has explicit bit sites in the moved footprint' % (tn, e.get('conn')))
        e['regs_um'] = new_rg
    SL.move_cores(None, tn, t, rx, dx, log)
    if own:
        for tp in own:
            tp['xy'] = [round(tp['xy'][0] + dx, 4), tp['xy'][1]]
        ck['taps'] = allt
    log.append(dict(rule='RIDE-TAPS', type=tn, taps=[tp['name'] for tp in own]))
    blocked2 = lambda q: any(a - 3.5 < q[0] < c + 3.5 and b - 3.5 < q[1] < d + 3.5 for a, b, c, d in
                             [(h['origin_um'][0], h['origin_um'][1], h['origin_um'][0] + h['outline_um'][0], h['origin_um'][1] + h['outline_um'][1]) for h in t['hard_cores']])
    for s_, bs in saved:
        # a station (all its bits) rides as one: it sits in the moved core's ring, or the column would cover it (the
        # middle-strip stations just beyond the column's new inner face keep their distance to that face)
        mv = [any(near(q) or swept(q) for q in st) for st in bs]
        s_['bit_sites_um'] = [[[round(q[0] + dx, 4), q[1]] for q in st] if m else st for st, m in zip(bs, mv)]
        rg = s_.get('regs_um') or []
        new_rg = [[round(q[0] + dx, 4), q[1]] if near(q) or swept(q) or any(m and any(abs(q[0] - b[0]) < 3 and abs(q[1] - b[1]) < 3 for b in st) for st, m in zip(bs, mv)) else q for q in rg]
        hop = lambda r: max((abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(r, r[1:])), default=0.0)
        s_['regs_um'] = new_rg
        if any(mv):
            log.append(dict(rule='RIDE-FT', type=tn, slot=s_['name'], stations_moved=sum(mv), stations=len(mv),
                            max_hop_um=[round(hop(rg), 1), round(hop(new_rg), 1)]))
            if len(new_rg) > 2 and hop(new_rg) > max(hop(rg), 403.0) + 1e-6:
                bal = [new_rg[0]] + balance([new_rg[0]], new_rg[1:-1], [new_rg[-1]], max(hop(rg), 403.0), blocked2, t['outline_um'][0], t['outline_um'][1]) + [new_rg[-1]]
                for k in range(1, len(rg) - 1):
                    d_ = (bal[k][0] - new_rg[k][0], bal[k][1] - new_rg[k][1])
                    if d_ != (0, 0):
                        s_['bit_sites_um'] = [[[round(q[0] + d_[0], 4), round(q[1] + d_[1], 4)] for q in st] if any(abs(q[0] - new_rg[k][0]) < 3 and abs(q[1] - new_rg[k][1]) < 3 for q in st) else st for st in s_['bit_sites_um']]
                new_rg = bal; s_['regs_um'] = new_rg
                log.append(dict(rule='FT-BALANCE', type=tn, slot=s_['name'], max_hop_um=round(hop(new_rg), 1)))
            if hop(new_rg) > max(hop(rg), HOP_MAX) + 1e-6:
                fails.append('ft slot %s %s hop %.1f -> %.1f um' % (tn, s_['name'], hop(rg), hop(new_rg)))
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
    log.append(dict(rule='RIDE', type=tn, n=len(ride), what=ride))
    # clock-landing bands the moved column would cover slide the same way, just far enough to clear it (soft regions)
    bands = (((t.get('clock') or {}).get('landing_contract') or {}).get('bands') or {})
    moved = [(h['origin_um'][0], h['origin_um'][1], h['origin_um'][0] + h['outline_um'][0], h['origin_um'][1] + h['outline_um'][1])
             for h in t['hard_cores'] if h['inst'] in names]
    for bus, b in bands.items():
        for r in ([b['rect_um']] if b.get('rect_um') else []) + list(b.get('rects_um') or []):
            hit = [c for c in moved if r[0] < c[2] and c[0] < r[2] and r[1] < c[3] and c[1] < r[3]
                   and not (abs(r[0] - c[0]) < 3 and abs(r[2] - c[2]) < 3)]
            if not hit or str(b.get('instance', '')).replace('u_cland_', 'cl_') in names:
                continue
            d_ = max(c[2] + 0.7 - r[0] for c in hit) if dx > 0 else min(c[0] - 0.7 - r[2] for c in hit)
            r[0] = round(r[0] + d_, 4); r[2] = round(r[2] + d_, 4)
            log.append(dict(rule='RIDE-BAND', type=tn, bus=bus, dx_um=round(d_, 3), rect=r))
# landing raw branches follow the reset tree: the move rebuilds the reset tree (relays renumbered / re-sited), so every
# branch base / stage 'original' that names a tree relay is re-pointed at the relay of the NEW tree that sits where the
# OLD one sat (same depth, nearest non-tap relay), taking the deepest relay of the branch first and its ancestors for the
# shallower ones, so the chain stays one parent line at the intended depths for any core move.
import pathlib, copy
root = next((c for c in cands if c and os.path.isfile(c + '/tools/die_plan/schema.py')), None)
pd = pathlib.Path(os.path.abspath(inp)).parent
os.environ.setdefault('OT_REPO_ROOT', os.path.abspath(inp).split('/physical/')[0])
import schema, reset_tree as RT
base_raw = json.load(open(inp))
# a moved column can cover a density-added tap: rename / relegalise them first (the gate's own NORMALIZE tap step)
import row_normalize as RN
nz = RN.step_tapname(raw, list(MOVES), plan_path=os.path.abspath(inp))
log.append(dict(rule='TAPNAME', rec=nz))
if any(r.get('failed') for r in nz.values()):
    raise SystemExit('PVCONG: added tap without a legal site: %s' % nz)
def tree(r, tn):
    return RT.for_type(schema.Plan(r, pd / 'die_plan.json'), tn)
for tn in MOVES:
    t = raw['partition_types'][tn]; br = (t.get('clock') or {}).get('landing_raw_branches') or []
    if not br: continue
    T0, T1 = tree(base_raw, tn), tree(raw, tn)
    import landing_remap as LM
    g0 = LM.tap_groups(schema.Plan(base_raw, pd / 'die_plan.json'), tn); g1 = LM.tap_groups(schema.Plan(raw, pd / 'die_plan.json'), tn)
    try:
        tapmap = LM.match_taps(g0, g1, 405.0)       # the pipeline's own tap renumbering (shared sinks first)
    except LM.RemapError as e:                      # only a vote hint: the nearest-tap fallback below decides
        log.append(dict(rule='TAPMATCH-WIDE', type=tn, why=str(e)[:300]))
        try:
            tapmap = LM.match_taps(g0, g1, 700.0)
        except LM.RemapError:
            tapmap = {}
    o = {x['q']: x for x in T0['relays']}; n = {x['q']: x for x in T1['relays']}
    cand = [x for x in T1['relays'] if x.get('kind') != 'tap']
    def anc(q, k):
        for _ in range(k):
            q = n[q]['d']
        return q
    for b in br:
        refs = [(b, 'base')] + [(st, 'original') for st in b.get('stages') or []]
        tree_refs = [(h, k) for h, k in refs if h[k] in o]
        if not tree_refs: continue
        h, k = max(tree_refs, key=lambda hk: o[hk[0][hk[1]]]['depth'])
        old = o[h[k]]
        # the relay that feeds the SAME taps: the taps below the old deepest relay are found again in the new tree by site
        # (nearest tap relay), and the new relay is the parent they vote for (the bind reads the landing consumer's parent
        # from its tap node, so this is the actual parent at the intended depth for any core move)
        kids = [x for x in T0['relays'] if x['d'] == old['q'] and x.get('kind') == 'tap']
        taps1 = [x for x in T1['relays'] if x.get('kind') == 'tap']
        votes = {}
        lc = (t.get('clock') or {}).get('landing_contract') or {}
        own = {x.get('node') for x in lc.get('collector_local_sources') or [] if x.get('name') == 'ft0_i'}
        kids = [k for k in kids if k['q'] in own] or kids      # the branch feeds ft0_i: its reset node's parent is the one to follow
        for k in kids:
            old_i = k['q'].replace('rst_n_t', '')
            nn = tapmap.get('clk_t' + old_i)
            m = n.get('rst_n_t' + nn[0].replace('clk_t', '')) if nn else None
            if m is None:
                m = min(taps1, key=lambda x: abs(x['xy'][0] - k['xy'][0]) + abs(x['xy'][1] - k['xy'][1]))
            votes[m['d']] = votes.get(m['d'], 0) + 1
        if votes and n.get(max(votes, key=votes.get), {}).get('depth') == old['depth']:
            best = n[max(votes, key=votes.get)]
        else:
            best = min((x for x in cand if x['depth'] == old['depth']),
                       key=lambda x: abs(x['xy'][0] - old['xy'][0]) + abs(x['xy'][1] - old['xy'][1]))
        log.append(dict(rule='LANDING-VOTE', branch=b['name'], votes=votes, best=best['q']))
        for h2, k2 in tree_refs:
            od = o[h2[k2]]['depth']
            new_q = anc(best['q'], old['depth'] - od)
            log.append(dict(rule='LANDING-BRANCH', type=tn, branch=b['name'], was=h2[k2], now=new_q, depth=od))
            h2[k2] = new_q
# self-gate: hard-core boxes disjoint, outline unchanged, both outer strips at least base + requested
bad, strips = [], {}
for tn, mv in MOVES.items():
    t, b0 = raw['partition_types'][tn], base_raw['partition_types'][tn]
    def outer(tt):
        pr = [h for h in tt['hard_cores'] if h['module'] == 'kv3_pv_pair']
        return (min(h['origin_um'][0] for h in pr), tt['outline_um'][0] - max(h['origin_um'][0] + h['outline_um'][0] for h in pr))
    hc = t['hard_cores']
    ov = [(a['inst'], b['inst']) for i, a in enumerate(hc) for b in hc[i + 1:]
          if a['origin_um'][0] < b['origin_um'][0] + b['outline_um'][0] - 1e-6 and b['origin_um'][0] < a['origin_um'][0] + a['outline_um'][0] - 1e-6
          and a['origin_um'][1] < b['origin_um'][1] + b['outline_um'][1] - 1e-6 and b['origin_um'][1] < a['origin_um'][1] + a['outline_um'][1] - 1e-6]
    strips[tn] = dict(west_um=[round(outer(b0)[0], 3), round(outer(t)[0], 3)], east_um=[round(outer(b0)[1], 3), round(outer(t)[1], 3)], overlaps=ov)
    cells = sorted((round(q[0], 3), round(q[1], 3)) for s_ in t.get('ft_slots') or [] for st in s_.get('bit_sites_um') or [] for q in st)
    clash = 0
    for i, a_ in enumerate(cells):
        for b_ in cells[i + 1:]:
            if b_[0] - a_[0] >= 1.404 - 1e-3: break
            if abs(a_[1] - b_[1]) < 0.27 - 1e-3: clash += 1
    strips[tn]['ft_bit_clash'] = clash
    if ov or t['outline_um'] != b0['outline_um'] or outer(t)[0] < outer(b0)[0] - 1e-6 or outer(t)[1] < outer(b0)[1] - 1e-6:
        bad.append(tn)
log.append(dict(rule='SELF-GATE', strips=strips))
if bad or fails:
    raise SystemExit('PVCONG SELF-GATE FAIL %s hop-fails(%d): %s' % (strips, len(fails), '; '.join(fails[:8])))
# landing origin reset node the strict bind emits at the gated default widths
ORIGIN = {'kv3_pv_v12e': 'EMIT kv3_pv_v12e: kv3_pv_v12e: origin reset phase/equation differs: rst_n_t10 != rst_n_t19',
          'kv3_pv_v7': 'EMIT kv3_pv_v7: kv3_pv_v7: origin reset phase/equation differs: rst_n_t24 != rst_n_t21'}
if not os.environ.get('PVCONG_BIND_ERRORS') and not any(k.startswith(('PVCONG_v7_', 'PVCONG_v12e_')) and float(os.environ[k]) != dict(PVCONG_v7_E=25.92, PVCONG_v7_W=34.56, PVCONG_v12e_E=34.56, PVCONG_v12e_W=0).get(k) for k in os.environ):
    import raw_origin_sync as ROS
    sy = ROS.sync(raw, [ORIGIN[t] for t in MOVES], set(MOVES))
    if not sy or any(v['unfixed'] or not v['changed'] for v in sy.values()):
        raise SystemExit('PVCONG-SYNC unfixed: %s' % sy)
    log.append(dict(rule='RAW-ORIGIN-SYNC', rec=sy))
    print('PVCONG-SYNC', sy)
if os.environ.get('PVCONG_BIND_ERRORS'):      # the landing origin reset node the previous gate's strict bind emitted
    import raw_origin_sync as ROS
    errs = [e['error'] if isinstance(e, dict) else e for e in json.load(open(os.environ['PVCONG_BIND_ERRORS']))['errors']]
    sy = ROS.sync(raw, errs, set(MOVES))
    if not sy or any(v['unfixed'] or not v['changed'] for v in sy.values()):
        raise SystemExit('PVCONG-SYNC unfixed: %s' % sy)
    log.append(dict(rule='RAW-ORIGIN-SYNC', rec=sy))
    print('PVCONG-SYNC', sy)
json.dump(raw, open(out, 'w'), indent=1)
json.dump(dict(rows='rows_kv_pvcong', types=sorted(MOVES), cycles_changed=0, log=log,
               intended_drops=['DROP clock.tap_offset.per_port_ps.%s.clk_t*  # the moved column re-solves the tap set; stale offset rows go' % t for t in MOVES],
               normalize_drops=['partition_types.%s.clock.added_taps*  # density added taps renumber with the tap base' % t for t in MOVES]
                              + ['DROP clock.tap_offset.per_port_ps.%s.clk_t*  # taps re-solve after the core move; stale offset rows go' % t for t in MOVES]),
          open(rep, 'w'), indent=1)
print('PVCONG strips:', strips)
