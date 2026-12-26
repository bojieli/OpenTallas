#!/usr/bin/env python3
"""Per-leaf slice<->leaf transport terms, derived from the emitted leaf routes of a bound plan (never hand-written).

Input: the report of emitted_leaf_routes.py for the plan being compiled.  The DL 4 + 4 constants in lower_vpx.py,
lower_vs.py and entry_norm.py are the as-built case of these terms:
  lo send       LO_AFTER_CTL(leaf) = LO_LOCAL + dn + up   (lower_vpx.LO_AFTER_CTL at dn = up = DL; leg_program(lo_after_ctl=))
  Engram REDUCE issue offset(leaf) = max(dn + up) - (dn + up), leaves with one offset share one CTL (the mask carries them;
                the REDUCE body is the same on every leaf)
  norm NORMR    issue offset(leaf) = max(dn + up + pdsk) - (dn + up + pdsk); every NORMR needs its own CTL because its
                body differs per leaf (a1 = global beat), so two leaves on one offset cannot be issued.
"""
import json
import re

try:
    from . import lower_vpx as _LV
    from . import xtier_land as _XT
except ImportError:
    import lower_vpx as _LV
    import xtier_land as _XT

# lower_vpx edge chain with the slice's DL + DL leaf relays removed (S81-XTIER-FIX 11-11: was a hand 7 = 15 - 4 - 4, the
# unlanded ot_s81sl_xr value; the bound xrt lands lo one more edge -> 8; DL = ot_s81sl_slice default, from the RTL)
LO_LOCAL = _LV.LO_AFTER_CTL - 2 * _XT.form()['slice_dl']


def load(path):
    with open(path) as f:
        report = json.load(f)
    if report.get('schema') != 'opentallas.s81.emitted_leaf_boundary_routes.v1' or report.get('verdict') != 'PASS_SELECTED_BOUNDARY_WIRING':
        raise ValueError('actual emitted leaf boundary routes required')
    return report


def slices(report):
    """{slice: {'sid':, 'dn':[5], 'up':[5], 'pdsk':[5]}} for the complete 16-slice, 80-leaf cohort"""
    out = {}
    for row in report['leaves']:
        s = out.setdefault(row['slice'], dict(sid=row['sid'], dn=[None] * 5, up=[None] * 5, pdsk=[None] * 5))
        k = row['leaf']
        s['dn'][k], s['up'][k], s['pdsk'][k] = (row['xr_command_to_leaf_boundary_edges'],
                                               row['vn_b_partial_to_xr_input_edges'], row['pdsk_edges'])
    if len(out) != 16 or any(None in s[f] for s in out.values() for f in ('dn', 'up', 'pdsk')):
        raise ValueError('complete 16-slice 80-leaf route cohort required')
    return out


def inner(params):
    """the leaf's own stations per leaf from the slice's LF_CS_<name>_D parameters (five 4-bit depths, leaf 0 low), absent = 0"""
    out = {}
    for n in ('VNI', 'PVS', 'VSP', 'VE', 'VER', 'SW', 'SWR', 'RA', 'RAR'):
        hit = re.findall(r"\.LF_CS_" + n + r"_D\s*\(\s*(20\s*'h[0-9a-fA-F_]+|0)\s*\)", params or '')
        if f'.LF_CS_{n}_D' in (params or '') and len(hit) != 1:
            raise ValueError(f'LF_CS_{n}_D needs one explicit 20-bit hex literal')
        v = int(hit[0].split('h')[1].replace('_', ''), 16) if hit and hit[0] != '0' else 0
        out[n] = [v >> 4 * k & 15 for k in range(5)]
    return out


def with_inner(table, params):
    """add the stations inside the leaves to the slices() table: NORMR passes VNI once; REDUCE passes PVS with the command and with the
    read data, VSP with the read address, VE and VER around the mix unit (measured on ot_s81sl_leaf, tb_s81sl_leaf_eng)"""
    for name, s in table.items():
        i = inner(params[name])
        s['norm_in'] = i['VNI']
        s['eng_in'] = [2 * i['PVS'][k] + i['VSP'][k] + i['VE'][k] + i['VER'][k] for k in range(5)]
    return table


def eng_totals(s):
    return [s['dn'][k] + s['up'][k] + s.get('eng_in', [0] * 5)[k] for k in range(5)]


def norm_totals(s):
    return [s['dn'][k] + s['up'][k] + s['pdsk'][k] + s.get('norm_in', [0] * 5)[k] for k in range(5)]


def lo_after_ctl(s, leaf):
    return LO_LOCAL + s['dn'][leaf] + s['up'][leaf]


def _offsets(totals):
    high = max(totals)
    return [high - t for t in totals]


def eng_ctls(s):
    """Engram REDUCE CTLs: [(issue offset, leaf mask)], ascending offset; equal round trips share one CTL"""
    groups = {}
    for k, off in enumerate(_offsets(eng_totals(s))):
        groups[off] = groups.get(off, 0) | 1 << k
    return sorted(groups.items())


ENG_REDUCE_EDGES = 161   # REDUCE at the leaf boundary -> last partial at the leaf boundary, no stations (tb_s81sl_leaf_eng)
ENG_SHIFT_MAX = 4        # whole slices may start this much later so that no two CTL beats of a tier share an edge


def eng_shifts(tab, tier, avoid=frozenset(), limit=ENG_SHIFT_MAX):
    """{slice: edges after the REDUCE date for its first beat} for one tier of a summary() table.  Slices are lined up on the arrival of
    their partials (command line + leaf way, the longest of all slices leaves first), then moved by 0..limit so that every beat of the tier has its own
    edge and none is in avoid (edges relative to the REDUCE date).  Depth-first in a fixed order, so slices compiled one by one get
    the same answer.  No answer within the limit = ValueError, never a shared edge."""
    way = {n: max(eng_totals(s)) + s.get('ctl', 0) for n, s in tab.items()}
    lead = {n: max(way.values()) - w for n, w in way.items()}
    names = sorted((n for n in tab if n[-1] == tier), key=lambda n: (-len(tab[n]['eng_ctls']), n))
    offs = {n: [lead[n] + o for o, _ in tab[n]['eng_ctls']] for n in names}
    out, budget = {}, [200000]

    def place(i, used):
        if i == len(names):
            return True
        for d in range(limit + 1):
            budget[0] -= 1
            at = {d + o for o in offs[names[i]]}
            if budget[0] > 0 and not at & used and not at & avoid:
                out[names[i]] = lead[names[i]] + d
                if place(i + 1, used | at):
                    return True
        return False
    if not place(0, frozenset()):
        raise ValueError(f'Engram REDUCE: no slice shifts 0..{limit} keep {sum(map(len, offs.values()))} CTL beats of tier {tier} apart')
    return {n: out[n] for n in sorted(out)}


def eng_reduce_plan(tab, t, avoid=None, limit=ENG_SHIFT_MAX):
    """every REDUCE beat of all slices of a summary() table for one REDUCE date t: [{tier, slice, sid, issue, mask}], checked"""
    beats = []
    for tier in 'NS':
        part = {n: s['eng_ctls'] for n, s in tab.items() if n[-1] == tier}
        rel = frozenset(e - t for e in (avoid or {}).get(tier, ()))
        shift = eng_shifts(tab, tier, rel, limit)
        beats += [dict(tier=tier, slice=n, sid=tab[n]['sid'], issue=t + shift[n] + o, mask=m) for n in sorted(part) for o, m in part[n]]
    eng_check(tab, beats)
    return sorted(beats, key=lambda b: (b['issue'], b['tier']))


def eng_check(tab, beats):
    """refuses a REDUCE plan whose five partials of a slice do not reach the finish unit in one cycle, that leaves a leaf out or
    commands it twice, or that has two beats of a tier on one edge.  Reads issue and mask only, not the offsets they came from."""
    seen, arrive = {}, {n: {} for n in tab}
    for b in beats:
        key = (b['tier'], b['issue'])
        if key in seen:
            raise ValueError(f'Engram REDUCE: {seen[key]} and {b["slice"]} share edge {b["issue"]} of tier {b["tier"]}')
        seen[key] = b['slice']
        s = tab[b['slice']]
        for k in range(5):
            if b['mask'] >> k & 1:
                if k in arrive[b['slice']]:
                    raise ValueError(f'Engram REDUCE: {b["slice"]} leaf {k} commanded twice')
                arrive[b['slice']][k] = b['issue'] + s.get('ctl', 0) + s['dn'][k] + ENG_REDUCE_EDGES + s['eng_in'][k] + s['up'][k]
    for n, at in arrive.items():
        if sorted(at) != [0, 1, 2, 3, 4]:
            raise ValueError(f'Engram REDUCE: {n} commands leaves {sorted(at)}, not all five')
        if len(set(at.values())) != 1:
            raise ValueError(f'Engram REDUCE: the partials of {n} miss each other at the finish unit: {at}')
    return {n: at[0] for n, at in arrive.items()}


def eng_join(records):
    """the REDUCE beats of 16 slices compiled one by one, on their common CTL lines: [lowering.json 'eng_reduce' record] of one op.
    Each compile reserves only the line edges its own rows collided on, so the shifts of two slices can come from different lists:
    this check of what was really written decides, not that every slice used the same rule."""
    tab, beats = {}, []
    for r in records:
        if r['slice'] in tab:
            raise ValueError(f'Engram REDUCE: {r["slice"]} given twice')
        tab[r['slice']] = r['way']
        beats += r['beats']
    if len(tab) != 16:
        raise ValueError(f'Engram REDUCE: {len(tab)} slices given, the CTL lines are shared by all 16')
    return eng_check(tab, beats)


def norm_issue(s):
    """(NORMR issue offset per leaf, leaf groups that need one edge).  Groups must be empty for a slice to compile."""
    off = _offsets(norm_totals(s))
    return off, [[k for k in range(5) if off[k] == o] for o in sorted(set(off)) if off.count(o) > 1]


def summary(report, params=None, ctl=None):
    """the per-plan table a compile needs, plus the slices whose norm calendar has no legal issue.  params: {slice: its instance
    parameters}, for the stations inside the leaves; without them the dates hold only for leaves that have none.
    ctl: {slice: edges from the CTL issue to the slice}, lines the 16 slices up for the Engram REDUCE (eng_shifts)"""
    tab = {}
    table = slices(report)
    for name, s in sorted((with_inner(table, params) if params is not None else table).items()):
        off, clash = norm_issue(s)
        tab[name] = dict(sid=s['sid'], dn=s['dn'], up=s['up'], pdsk=s['pdsk'],
                         lo_after_ctl=[lo_after_ctl(s, k) for k in range(5)], eng_ctls=eng_ctls(s), eng_in=s.get('eng_in', [0] * 5),
                         norm_issue=off, norm_clash=clash, norm_total=norm_totals(s), ctl=(ctl or {}).get(name, 0))
    return tab


def report_from_offsets(offsets, top_sha256, view_sha256=None):
    """emitted_leaf_routes report from a per-plan offsets table (the dn/up/pdsk that a plan event moved, e.g.
    lanes/TYPE-SAFE-4-S81-LEAF-OFFSETS.json), bound to the emitted top it will compile against.  The derived columns of
    the table must equal what this module computes from its dn/up/pdsk, so a table from another formula is refused."""
    rows = []
    for name, s in sorted(offsets['slices'].items()):
        for leaf in range(5):
            rows.append(dict(slice=name, sid=s['sid'], leaf=leaf, xr_command_to_leaf_boundary_edges=s['dn'][leaf],
                             vn_b_partial_to_xr_input_edges=s['up'][leaf], pdsk_edges=s['pdsk'][leaf],
                             crossing_plus_pdsk_edges=s['dn'][leaf] + s['up'][leaf] + s['pdsk'][leaf]))
    report = dict(schema='opentallas.s81.emitted_leaf_boundary_routes.v1', verdict='PASS_SELECTED_BOUNDARY_WIRING',
                  source_top_sha256=top_sha256, source_view_sha256=view_sha256, leaves=rows,
                  derived_from_plan_offsets=dict(plan=offsets.get('plan'), tool=offsets.get('tool')),
                  scope='plan offsets table, not a trace of the emitted top', norm_producer_qualified=False,
                  go_readiness_qualified=False, full_token=False, added_rtl_cycles=0)
    for name, row in summary(report).items():
        for key in ('lo_after_ctl', 'eng_ctls', 'norm_issue', 'norm_clash'):
            if key in offsets['slices'][name] and json.loads(json.dumps(row[key])) != offsets['slices'][name][key]:
                raise ValueError(f'offsets table disagrees with leaf_transport on {name} {key}')
    return report


if __name__ == '__main__':
    import argparse
    import hashlib
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('routes')
    ap.add_argument('--from-offsets', action='store_true', help='routes is a per-plan offsets table; write a report to --out')
    ap.add_argument('--top', help='with --from-offsets: the emitted die top the compile will use (BoundDie die_sha is its sha256)')
    ap.add_argument('--view-sha', default=None)
    ap.add_argument('--out')
    a = ap.parse_args()
    if a.from_offsets:
        if not (a.top and a.out):
            ap.error('--from-offsets needs --top and --out')
        with open(a.top, 'rb') as f:
            sha = hashlib.sha256(f.read()).hexdigest()
        with open(a.routes) as f:
            rep = report_from_offsets(json.load(f), sha, a.view_sha)
        with open(a.out, 'w') as f:
            json.dump(rep, f, indent=1)
            f.write('\n')
        print(json.dumps(dict(out=a.out, source_top_sha256=sha, plan=rep['derived_from_plan_offsets']['plan'],
                              norm_blocked=[n for n, v in summary(rep).items() if v['norm_clash']])))
        raise SystemExit(0)
    t = summary(load(a.routes))
    print(json.dumps(dict(slices=t, norm_blocked=[n for n, v in t.items() if v['norm_clash']]), indent=1))
