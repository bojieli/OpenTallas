#!/usr/bin/env python3
"""AUTOLOOP/CONS-HEAD 2026-12-03: the HEAD LEP K-credit loops as a lag consumer.

The RX K link of region k is a credit loop between the pair (sender, in the region piece) and the hub u_lep RX FIFO
(receiver).  Its die lanes are TRACED in the plan (hub u_core.h2rK -> u_rgK.h2r = credit return, u_rgK.r2h ->
u_core.r2hK = forward), never typed in; their cycles are the re-bound die's lane table.  Round trip per lane
    rx = RX_RTT0[k] + 2 * native KRX[k] + sum(forward lanes) + sum(return lanes)
(RX_RTT0 / TX_RTT0: lep_calendar.Stages, measured by tb_head_lepk_stages).  The TX K loop is region-local (no die lane).
Rule: round trip <= KCRED (below it the pair A/B releases collide).  KCRED has a hard maximum read from the RTL
(32-word credit SRAM); a need above it is reported as a per-lane STATION BUDGET, not as a larger constant.

  head_loops.py derive --plan P [--lane-cycles F] [--out FILE]   F = {"lanes": {id: {"cycles": n}}} (gen.py latency /
                       bind format); default the plan's latency.lanes
  head_loops.py check  --record R --lane-cycles F                record fresh against the lane table, and the rule
  head_loops.py mutations --record R --lane-cycles F             +1 on each loop lane without regeneration
  head_loops.py bench [--record R]                               generated tb_head_lepk_stages -D parameters; the lep
                       bench takes them as case "die" (env HEAD_LANE_DEFS)
Stdlib only."""
import argparse
import copy
import hashlib
import json
import re
import sys
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
sys.dont_write_bytecode = True

SCHEMA = 'opentallas.s81_head.credit_loops.v1'
CREDIT_RX = 'rtl/common/ot_link_credit_rx_b64.sv'
SHOWAHEAD = 'rtl/lib/ot_sram_showahead_b64.sv'
DEPENDENTS = dict(
    follows_KCRED=['u_lep DR (RX FIFO depth) and CRED (hub u_core)', 'lane CORE_CRED of every pair (region pieces)',
                   'credit counter widths ($clog2, derived in RTL)'],
    does_not_follow=dict(BQ='mesh copy-B burst FIFO: lane-b replay stall and record spacing, no K link in it',
                         HOLD_EDGES='PMA warm-reset hold (>= 64 edges contract)',
                         coll_CREDITS='end-to-end collective credit (512), a different loop'))


class LoopError(Exception):
    pass


def need(c, msg):
    if not c:
        raise LoopError(msg)


def kcred_max(root=ROOT):
    """hard maximum of KCRED as the RTL states it: min of the credit SRAM shape guards of both ends"""
    a = re.search(r'DEPTH<2 \|\| DEPTH>(\d+)', (Path(root) / CREDIT_RX).read_text())
    b = re.search(r'AW>(\d+) \|\| AW<1', (Path(root) / SHOWAHEAD).read_text())
    need(a and b, 'KCRED shape guard not found in %s / %s' % (CREDIT_RX, SHOWAHEAD))
    return min(int(a[1]), 2 ** int(b[1]))


def _graph(raw):
    """directed graph of (partition, node) with the die lane id on lane edges"""
    ports = {p['id']: p for p in raw['ports']}
    ptype = {p['name']: p['type'] for p in raw['partitions']}
    g = {}

    def add(a, b, lane=None):
        g.setdefault(a, []).append((b, lane))

    for ln in raw['lanes']:
        s, d = ports[ln['ports'][0]]['src'], ports[ln['ports'][-1]]['dst']
        if s['part'] in ptype and d['part'] in ptype:
            add((s['part'], 'bus:' + s['bus']), (d['part'], 'bus:' + d['bus']), ln['id'])
    for part, tn in ptype.items():
        t = raw['partition_types'][tn]
        for c in t.get('contents', []):
            b = c.get('bind', {})
            if c.get('module') == 'ot_dp_feed':
                add((part, b['d']), (part, b['q']))
                continue
            for port, node in b.items():
                if str(node).startswith(('bus:', 'net:')):
                    add((part, 'pin:%s.%s' % (c['inst'], port)), (part, node))
                    add((part, node), (part, 'pin:%s.%s' % (c['inst'], port)))
        for bus in t.get('buses', []):
            if bus.get('leaf'):
                add((part, 'pin:' + bus['leaf']), (part, 'bus:' + bus['name']))
                add((part, 'bus:' + bus['name']), (part, 'pin:' + bus['leaf']))
        for st in t.get('internal_stations', []):
            launch, conn = str(st.get('launch', '')), str(st.get('conn', ''))
            if launch.startswith('bus ') and conn.startswith('bus:'):
                add((part, 'bus:' + launch[4:]), (part, conn))
        core = next((c for c in t.get('contents', []) if c['inst'] == 'u_core'), None)
        if core and 'hubc' in str(core.get('module')):       # the hub core passes the coll0 legs through its stages
            add((part, 'pin:u_core.coll_i0'), (part, 'pin:u_core.c0i_x'))
            add((part, 'pin:u_core.c0o_x'), (part, 'pin:u_core.coll_o0'))
        for c in t.get('contents', []):               # hoisted coll0 stages (ot_s81hd_lep0N_c0): the same two legs, in u_c0
            if str(c.get('module')) == 'ot_s81hd_lep0N_c0':
                add((part, 'pin:%s.coll_i' % c['inst']), (part, 'pin:%s.coll_ix' % c['inst']))
                add((part, 'pin:%s.coll_ox' % c['inst']), (part, 'pin:%s.coll_o' % c['inst']))
    return g


def _path(g, a, b):
    """lane ids on the shortest path a -> b; None if not connected"""
    seen, q = {a}, deque([(a, [])])
    while q:
        n, lanes = q.popleft()
        if n == b:
            return lanes
        for m, lid in g.get(n, []):
            if m not in seen:
                seen.add(m)
                q.append((m, lanes + ([lid] if lid else [])))
    return None


def _insts(raw, rx):
    out = []
    for p in raw['partitions']:
        for c in raw['partition_types'][p['type']].get('contents', []):
            if re.fullmatch(rx, str(c.get('module'))):
                out.append((p['name'], p['type'], c))
    return out


def trace(raw):
    """-> (hub (part, type, content), {k: dict(region..., ret=[lanes], fwd=[lanes])}, coll0 dict)"""
    hubs = _insts(raw, r'ot_s81hd_lep0N_\w*hub[cx]')
    need(len(hubs) >= 1, 'no hub core (ot_s81hd_lep0N_*hubc|hubx) in the plan')
    hub = hubs[0]                                   # every instance of the type has the same loop; the first is traced
    g = _graph(raw)
    regions = {}
    for part, tn, c in _insts(raw, r'ot_s81hd_lep0N_rgnl?'):
        k = int(c['params']['K'])
        h2r = _path(g, (hub[0], 'pin:u_core.h2r%d' % k), (part, 'pin:%s.h2r' % c['inst']))
        if h2r is None:
            continue                                # a region of another endpoint instance
        r2h = _path(g, (part, 'pin:%s.r2h' % c['inst']), (hub[0], 'pin:u_core.r2h%d' % k))
        if r2h is None:                             # binds are two-way edges; forward is the lane direction into the hub
            raise LoopError('lane %d: no forward path region -> hub' % k)
        need(k not in regions, 'two regions for lane %d' % k)
        regions[k] = dict(partition=part, type=tn, inst=c['inst'], ret=h2r, fwd=r2h)
    need(sorted(regions) == [0, 1, 2, 3], 'credit loop not traced for all four lanes: %s' % sorted(regions))
    coll = {}
    ci = _path(g, (_coll_entry(raw, g, 'coll_i0'), 'bus:coll_i0'), (regions[0]['partition'], 'pin:%s.coll_i' % regions[0]['inst']))
    coll['in_lanes'] = ci
    co_end = _coll_entry(raw, g, 'coll_o0')
    coll['out_lanes'] = _path(g, (regions[0]['partition'], 'pin:%s.coll_o' % regions[0]['inst']), (co_end, 'bus:coll_o0'))
    return hub, regions, coll


def _coll_entry(raw, g, bus):
    """the partition whose die-face bus `bus` is the provider's external coll0 leg (fed from outside the lep pieces)"""
    ptype = {p['name']: p['type'] for p in raw['partitions']}
    hit = [p for p, tn in ptype.items() if 'lep' in tn and any(b['name'] == bus for b in raw['partition_types'][tn].get('buses', []))]
    need(hit, 'no lep partition with bus %s' % bus)
    return sorted(hit)[0]


def _nib(word, k):
    return (int(str(word).split("'h")[-1], 16) >> (4 * k)) & 15


def derive(raw, cycles, root=ROOT, lanes_source='plan latency.lanes'):
    from s81_head.lep_calendar_1113 import lep_calendar as C
    hub, regions, coll = trace(raw)
    p = hub[2]['params']
    need(all(l in cycles for r in regions.values() for l in r['ret'] + r['fwd']), 'a loop lane is missing from the lane table')
    krx_n = [_nib(p['KRX'], k) for k in range(4)]
    loops = []
    for k in range(4):
        r = regions[k]
        ret = {l: cycles[l] for l in r['ret']}
        fwd = {l: cycles[l] for l in r['fwd']}
        rx = C.Stages.RX_RTT0[k] + 2 * krx_n[k] + sum(ret.values()) + sum(fwd.values())
        tx = C.Stages.TX_RTT0 + _nib(p['KTX'], k) + _nib(p.get('KTR', p['KTX']), k)
        loops.append(dict(lane=k, region=r['partition'] + '.' + r['inst'], return_lanes=ret, forward_lanes=fwd,
                          native_krx=krx_n[k], rx_rtt=rx, tx_rtt=tx))
    live = {int(c['params']['KCRED']) for _, _, c in _insts(raw, r'ot_s81hd_lep0N_\w+') if 'KCRED' in c.get('params', {})}
    need(len(live) == 1, 'live KCRED differs between the pieces: %s' % sorted(live))
    live = live.pop()
    worst = max(max(x['rx_rtt'], x['tx_rtt']) for x in loops)
    hi = kcred_max(root)
    if worst <= live:
        case, value = 'LIVE-SUFFICES', live
    elif worst <= hi:
        case, value = 'RAISE-CONSTANT', worst
    else:
        case, value = 'STATION-BUDGET', hi
    edits = []
    if value != live:
        edits = sorted({(tn, c['inst'], 'KCRED', live, value) for _, tn, c in _insts(raw, r'ot_s81hd_lep0N_\w+')
                        if 'KCRED' in c.get('params', {})})
    krx_eff = [krx_n[k] + (sum(loops[k]['return_lanes'].values()) + sum(loops[k]['forward_lanes'].values()) + 1) // 2 for k in range(4)]
    txi_eff = [_nib(p['TXI'], k) + sum(loops[k]['return_lanes'].values()) for k in range(4)]
    ccyc = {k: {l: cycles[l] for l in (v or [])} for k, v in coll.items()}
    return dict(schema=SCHEMA, lanes_source=lanes_source,
                kcred=dict(live=live, need=worst, value=value, hard_max=hi, case=case, margin=value - worst,
                           plan_edits=[dict(type=a, inst=b, param=c, old=d, new=e) for a, b, c, d, e in edits],
                           station_budget_cycles={str(x['lane']): hi - x['rx_rtt'] for x in loops}),
                loops=loops, coll0_provider_lanes=ccyc,
                die_effective=dict(KRX=krx_eff, TXI=txi_eff, note='native stages plus the seam lanes, per lane 0..3; '
                                   'the bench form of tb_head_lepk_stages',
                                   asymmetric_lanes=[x['lane'] for x in loops
                                                     if sum(x['return_lanes'].values()) != sum(x['forward_lanes'].values())]),
                dependents=DEPENDENTS)


BENCH_PARAMS = ('KTX', 'KTR', 'TXI', 'KRX', 'PIN', 'POUT', 'PLW', 'COL0', 'RXH', 'KCRED')


def bench_defines(record, native, base):
    """tb_head_lepk_stages defines of one die: native hub stages plus the die lanes inside the provider cut.
    native = hub u_core params (authority lep_stage_tuple); base = the record of the die the native COL0 was chosen on.
    KRX / TXI: record die_effective.  COL0: native + the largest coll0 leg growth over base (the bench has one count
    for both legs).  Coll0 lanes outside the provider cut (coll_*_d / _u) are not in it."""
    need(all(len(v) == 4 and max(v) <= 15 for v in (record['die_effective']['KRX'], record['die_effective']['TXI'])),
         'a lane needs more than 15 stages: not a tb_head_lepk_stages tuple')
    grow = [sum(record['coll0_provider_lanes'][k].values()) - sum(base['coll0_provider_lanes'][k].values())
            for k in ('in_lanes', 'out_lanes')]
    col0 = int(native['COL0']) + max(0, *grow)
    need(col0 <= 15, 'COL0 above 15')
    word = lambda v: "16'h" + ''.join('%x' % v[k] for k in (3, 2, 1, 0))
    val = dict(native, TXI=word(record['die_effective']['TXI']), KRX=word(record['die_effective']['KRX']), COL0=col0,
               KCRED=record['kcred']['value'])
    val.setdefault('KTR', val['KTX'])
    return ['-D%s_DUT=%s' % (k, val[k]) for k in BENCH_PARAMS]


def lane_table(path_or_raw):
    t = path_or_raw if isinstance(path_or_raw, dict) else json.loads(Path(path_or_raw).read_text())
    t = t.get('latency', {}).get('lanes') or t.get('lanes')
    need(isinstance(t, dict), 'no lane table')
    return {k: (v['cycles'] if isinstance(v, dict) else v) for k, v in t.items()}


def check(record, cycles):
    """-> dict(stale=[...], rule=[...]).  stale: the record against the die's lane table; rule: RTT <= KCRED <= max,
    recomputed from the lane table with the record's KCRED value."""
    stale, rule = [], []
    k = record['kcred']
    for x in record['loops']:
        now = 0
        base = x['rx_rtt'] - sum(x['return_lanes'].values()) - sum(x['forward_lanes'].values())
        for part in ('return_lanes', 'forward_lanes'):
            for lid, c in x[part].items():
                got = cycles.get(lid)
                if got != c:
                    stale.append('loop lane %d: die lane %s is %s cycles, record %d' % (x['lane'], lid, got, c))
                now += got if got is not None else 0
        if base + now > k['value']:
            rule.append('lane %d RX round trip %d > KCRED %d' % (x['lane'], base + now, k['value']))
    if k['value'] > k['hard_max']:
        rule.append('KCRED %d above the hard maximum %d' % (k['value'], k['hard_max']))
    if k['case'] == 'STATION-BUDGET':
        rule.append('station budget exceeded: %s' % k['station_budget_cycles'])
    return dict(stale=stale, rule=rule)


def mutations(record, cycles):
    """-> rows (lane of loop, die lane id, stale verdict, rule verdict) for +1 on each lane without regeneration"""
    clean = check(record, cycles)
    need(not clean['stale'], 'the record is already stale: %s' % clean['stale'])
    need(not clean['rule'], 'the rule already fails, a mutation would observe nothing: %s' % clean['rule'])
    rows = []
    for x in record['loops']:
        for part in ('return_lanes', 'forward_lanes'):
            for lid in x[part]:
                m = dict(cycles)
                m[lid] += 1
                got = check(record, m)
                rows.append((x['lane'], lid, 'FAIL' if got['stale'] else 'UNOBSERVED', 'FAIL' if got['rule'] else 'UNOBSERVED'))
    return rows


def dumps(o):
    return json.dumps(o, indent=1, sort_keys=True) + '\n'


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    d = sub.add_parser('derive'); d.add_argument('--plan', required=True); d.add_argument('--lane-cycles'); d.add_argument('--out')
    b = sub.add_parser('bench', help='generated tb_head_lepk_stages defines (default: the committed W14a record)')
    b.add_argument('--record'); b.add_argument('--base'); b.add_argument('--authority')
    for n in ('check', 'mutations'):
        c = sub.add_parser(n); c.add_argument('--record', required=True); c.add_argument('--lane-cycles', required=True)
    a = ap.parse_args(argv)
    try:
        if a.cmd == 'derive':
            blob = Path(a.plan).read_bytes()
            raw = json.loads(blob)
            cyc = lane_table(a.lane_cycles) if a.lane_cycles else lane_table(raw)
            r = derive(raw, cyc, lanes_source='lane-cycles file' if a.lane_cycles else 'plan latency.lanes')
            r['plan_sha256'] = hashlib.sha256(blob).hexdigest()
            if a.out:
                Path(a.out).write_text(dumps(r))
            k = r['kcred']
            print('HEAD_LOOPS KCRED live %d need %d value %d max %d %s; RX rtt %s' % (
                k['live'], k['need'], k['value'], k['hard_max'], k['case'], [x['rx_rtt'] for x in r['loops']]))
            return 1 if k['case'] == 'STATION-BUDGET' else 0
        if a.cmd == 'bench':
            lat = ROOT / 'physical/die_plan/s81_head/lat'
            base = json.loads(Path(a.base or lat / 's81_head_loops.json').read_text())
            rec = json.loads(Path(a.record).read_text()) if a.record else base
            native = json.loads(Path(a.authority or lat / 's81_head_authority.json').read_text())['lep_stage_tuple']
            print(' '.join(bench_defines(rec, native, base)))
            return 0
        rec, cyc = json.loads(Path(a.record).read_text()), lane_table(a.lane_cycles)
        if a.cmd == 'check':
            got = check(rec, cyc)
            for kind, v in got.items():
                print('HEAD_LOOPS %s %s' % (kind, 'PASS' if not v else 'FAIL'))
                for b in v:
                    print('    ' + b)
            return 1 if any(got.values()) else 0
        rows = mutations(rec, cyc)
        print('k\tdie lane\tstale-record check\tRTT<=KCRED rule')
        for r in rows:
            print('%d\t%s\t%s\t%s' % r)
        return 0 if all(r[2] == 'FAIL' for r in rows) else 1
    except LoopError as e:
        print('HEAD_LOOPS REFUSED %s' % e)
        return 1


if __name__ == '__main__':
    sys.exit(main())
