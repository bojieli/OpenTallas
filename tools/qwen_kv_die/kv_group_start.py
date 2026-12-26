#!/usr/bin/env python3
"""Start of every PC group of the KV die against the first K and V request that reaches it.

A PC group fetches its rows on a fixed calendar after ctrl_go / kgo / vgo; the attention side asks for them on another fixed calendar.  The
lanes between the two differ by group, so the first request reaches the 32 groups at different times after their own start word, and the
landing (64 rows) takes it only inside a window.  Measured on the bound split cores (KV-PC-LDPR, 2026-12-25, 576 runs over all 32 groups and
six edges each):

  first K request at the slice pin   305..322 cycles after kgo at the slice pin, centre 314
  first V request at the slice pin   243..491 after vgo (V read gap 8, one request every 2 cycles as the V ports send them)

A group's whole programme may start s cycles later (s < 0: earlier): commands, HBM reads, H0 of the front and of the landing move together,
and both windows move with them.  s puts the K request on its centre; V must then lie inside its window for every context.

Times are cycles after the layer start (token engine), from the compiled attention_run root and the released lane table:
  K request - kgo   = run + K_AFTER_RUN + stack start + Q lane + kreq lane - (start word chain) - kgo
  V request - vgo   = run + PV_START + V_AFTER_RUN + (E stacks 16) + (odd groups 1) + WP + DQ + vreq lane - (start word chain) - vgo
The start word runs through the groups of a stack one after the other; the 4 registers of each hop inside a slice are cancelled by the slice's
own delay (group_r2c_native.sv tap_of), so only the lanes count.

  kv_group_start.py propose BUS_GROUPS AGES --run 639 --stack-start WS=131,WN=70,ES=126,EN=66 --from TEXT --pc-stages 3,3 --pv-start 1359 --out FILE
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

SCHEMA = 'opentallas.kv_group_start.v1'
STACKS = ('WS', 'WN', 'ES', 'EN')
GROUPS = tuple(f'{s}_{g}' for s in STACKS for g in range(8))
K_CENTRE, K_WINDOW = 314, (305, 322)
V_WINDOW, V_SHAPE, K_SHAPE = (243, 491), (8, 8), (8, 2)
KV_GAP_MIN = 1000                          # vgo - kgo: smallest distance benched (KV-PC-LDPR); below it the K and V rows of a group were never tried
K_AFTER_RUN, V_AFTER_RUN = 3, -2           # registers of head / stack controller and of root + pair control + V port, minus those of the root block
E_PORT_LATE, ODD_LATE = 16, 1              # first request of the ES / EN ports, second slice of a port
H0_FRONT, H0_LANDING, H0_MAX = 211, 214, 255
SHIFT_TOP = 35                             # latest group; H0 of the landing reaches 255 at 41
LEAD_AT_0, LEAD_SPARE = 229, 3             # ctrl_go must lead kgo by 229 - (smallest shift)
LD_CORE, LD_STAGES, RC = 4, 6, 4           # landing LD = core 4 + stages to the PCs + stages back; benched for 6 stages only
HBM_CORE, HBM_ROUND, HBM_SPARE = 29, (29, 42), 3   # read command -> data at the core pins without lanes; benched window (KV-PC-LDPR, 32 groups, 5 contexts)
K_SPARE, V_SPARE = 5, 10                   # cycles that must be left at each end of a window


def lanes(bus_groups):
    """released bus groups -> {(sink, port): {source: stages}} (slowest member)"""
    L = {}
    for x in bus_groups['landing']:
        for m in x['members']:
            d = L.setdefault((x['sink'], m['sink_port']), {})
            d[m['source']] = max(m['landed_stages'], d.get(m['source'], 0))
    return L


def hbm_round(bus_groups, early=0, phy_regs=0):
    """{PC: edges from read command to data at the core pins} over the landed lanes PC -> PHY -> PC; phy_regs = registers inside the PHY.
    Reads started `early` edges before the fetch roots raise the upper limit by as much; the lower one stays (the core
    compares each read with its own calendar, earlier data are a core fault)."""
    out, back, err = {}, {}, []
    for x in bus_groups['landing']:
        for m in x['members']:
            a, b = re.fullmatch(r'(kvpc_(?:WS|WN|ES|EN)_\d+)\.pc__po', m['source']), re.fullmatch(r'kvpc_(?:WS|WN|ES|EN)_\d+', x['sink'])
            if a and x['sink'].startswith('phy_'):
                out.setdefault(a[1], []).append(m['landed_stages'])
            if b and m['sink_port'] == 'pc__pi':
                back.setdefault(b[0], []).append(m['landed_stages'])
    res, bottom, top = {}, HBM_ROUND[0] + HBM_SPARE, HBM_ROUND[1] + early - HBM_SPARE
    for pc in (f'kvpc_{st}_{i}' for st in STACKS for i in range(32)):
        if pc not in out or pc not in back:
            err.append(f'{pc}: no lane {"to" if pc not in out else "from"} the HBM PHY in the lane table')
            continue
        res[pc] = n = max(out[pc]) + HBM_CORE + phy_regs + max(back[pc])
        low = min(out[pc]) + HBM_CORE + phy_regs + min(back[pc])
        if low < bottom or n > top:
            err.append(f'{pc}: HBM data {low}..{n} edges after the read command, allowed {bottom}..{top} (reads {early} early)')
    if err:
        raise ValueError(f'HBM round trip, {len(err)} PCs: ' + '; '.join(err[:4]))
    return res


def lane_values(bus_groups, ages):
    """{group: dict(go, k, v, vport)}: lanes of the start word, of the first K request and of the first V request (DQ, WP included)"""
    L, out = lanes(bus_groups), {}

    def one(sink, port):
        if not L.get((sink, port)):
            raise ValueError(f'lane table: {sink}.{port} has no source')
        return L[sink, port]

    def even(sink, port):
        """a request word whose bits come over lanes of different length reaches the landing torn"""
        d = set(one(sink, port).values())
        if len(d) != 1:
            raise ValueError(f'{sink}.{port}: lanes of different length {sorted(d)}')
        return d.pop()
    for st in STACKS:
        arr = {}

        def start(i, seen=()):
            if i in seen:
                raise ValueError(f'start word chain of {st} is a loop at group {i}')
            if i not in arr:
                src = one(f'slg_{st}_{i}', 'i_ctl')
                if len(src) != 1:
                    raise ValueError(f'slg_{st}_{i}.i_ctl has {len(src)} sources')
                s, d = next(iter(src.items()))
                m = re.match(r'slg_\w\w_(\d)\.o_dn', s)
                arr[i] = d + (start(int(m[1]), seen + (i,)) if m else 0)
            return arr[i]
        root = max(one(f'kvs_hroot_{st}', 'i_ctl').values())
        for i in range(8):
            v = one(f'slg_{st}_{i}', 'vreq')
            val = [k for k in v if 'valid' in k]
            if len(val) != 1:
                raise ValueError(f'slg_{st}_{i}.vreq: {len(val)} valid lanes')
            if len(set(v.values())) != 1:
                raise ValueError(f'slg_{st}_{i}.vreq: lanes of different length {sorted(set(v.values()))}')
            port = val[0].split('.')[0]
            p = ages['vport'][port]
            out[f'{st}_{i}'] = dict(go=root + start(i), vport=port, v=p['WP'] + p['DQ'] + v[val[0]],
                                    k=even(f'astk_{st}__u_strip_u_strip_g_ep_{i}__u_ep', 'qi') + even(f'slg_{st}_{i}', 'kreq'))
    return out


def requests(vals, stack_start, run, kgo, vgo, pv_start):
    """{group: (first K request after its kgo, first V request after its vgo)}; pv_start counts PV_LAG, as qkd_attn_cal_gen_r18 does"""
    if set(stack_start) != set(STACKS):
        raise ValueError(f'stack_start needs {STACKS}')
    out = {}
    for g in GROUPS:
        st, i, x = g[:2], int(g[3]), vals[g]
        out[g] = (run + K_AFTER_RUN + stack_start[st] + x['k'] - x['go'] - kgo,
                  run + pv_start + V_AFTER_RUN + (E_PORT_LATE if st[0] == 'E' else 0) + (ODD_LATE if i % 2 else 0) + x['v'] - x['go'] - vgo)
    return out


def solve(doc, vals, run, lead, pv_starts):
    """doc (kgo, vgo, stack_start, pc_stages, optional shift) -> {group: shift, H0, LD, RC, margins}; every violated limit is named.
    pv_starts {context: PV_START}: the V window must hold for each of them."""
    err, out = [], {}
    kgo, vgo = doc['kgo'], doc['vgo']
    late, early = max(pv_starts.values()), min(pv_starts.values())
    if vgo - kgo < KV_GAP_MIN:
        err.append(f'vgo {vgo} only {vgo - kgo} after kgo {kgo}, benched from {KV_GAP_MIN}')
    hi = requests(vals, doc['stack_start'], run, kgo, vgo, late)
    lo = requests(vals, doc['stack_start'], run, kgo, vgo, early)
    given = doc.get('shift') or {}
    if given and set(given) != set(GROUPS):
        err.append('shift: 32 groups WS_0..EN_7 required')
        given = {}
    for g in GROUPS:
        s = given.get(g, hi[g][0] - K_CENTRE)
        k, v0, v1 = hi[g][0] - s, lo[g][1] - s, hi[g][1] - s
        mk = min(k - K_WINDOW[0], K_WINDOW[1] - k)
        mv = (v0 - V_WINDOW[0], V_WINDOW[1] - v1)
        if mk < K_SPARE:
            err.append(f'{g}: first K request {k} after kgo, window {K_WINDOW[0]}..{K_WINDOW[1]} with {K_SPARE} to spare')
        if min(mv) < V_SPARE:
            bad = [T for T, p in pv_starts.items() if not V_WINDOW[0] + V_SPARE <= v1 - late + p <= V_WINDOW[1] - V_SPARE]
            err.append(f'{g}: first V request {v0}..{v1} after vgo, window {V_WINDOW[0]}..{V_WINDOW[1]} with {V_SPARE} to spare; '
                       f'{len(bad)} contexts fail ({min(bad)}..{max(bad)})')
        if not -H0_FRONT < s or s > SHIFT_TOP:
            err.append(f'{g}: shift {s} above {SHIFT_TOP}')
        if lead < LEAD_AT_0 - s + LEAD_SPARE:
            err.append(f'{g}: shift {s} needs ctrl_go {LEAD_AT_0 - s + LEAD_SPARE} before kgo, compiled {lead}')
        stages = (doc.get('pc_stages') or {}).get(g)
        if not isinstance(stages, list) or len(stages) != 2 or sum(stages) != LD_STAGES:
            err.append(f'{g}: PC bus stages {stages} (to the PCs, back): only a sum of {LD_STAGES} is benched')
            stages = [LD_STAGES, 0]
        out[g] = dict(shift=s, h0_front=H0_FRONT + s, h0_landing=H0_LANDING + s, ld=LD_CORE + sum(stages), rc=RC, k_request=k, v_request=[v0, v1],
                      k_spare=mk, v_spare=list(mv))
        if out[g]['h0_landing'] > H0_MAX:
            err.append(f'{g}: H0 {out[g]["h0_landing"]} > {H0_MAX}')
    if err:
        raise ValueError('PC group starts: ' + '; '.join(err))
    return out


def rebase(doc, run):
    """doc moved to the attention run of this compile.  A longer QC layer moves the run in the layer; kgo, vgo and every request move with it,
    so shifts and windows stay.  A document without its own run (older files) is taken as it is; solve() stops if it doesn't fit."""
    d = run - doc['run'] if 'run' in doc else 0
    return dict(doc, kgo=doc['kgo'] + d, vgo=doc['vgo'] + d, run=run, moved=d) if d else doc


def load(path, bus_groups_path):
    doc = json.loads(Path(path).read_text())
    raw = Path(bus_groups_path).read_bytes()
    if doc.get('schema') != SCHEMA:
        raise ValueError(f'{path}: schema {doc.get("schema")!r}, expected {SCHEMA}')
    for k in ('kgo', 'vgo'):
        if type(doc.get(k)) is not int:
            raise ValueError(f'{path}: {k} missing')
    if 'run' in doc and type(doc['run']) is not int:
        raise ValueError(f'{path}: run (attention run the roots were made for) must be an integer')
    if not doc.get('stack_start_from'):
        raise ValueError(f'{path}: stack_start_from (the bench that measured the stack starts) missing')
    got = hashlib.sha256(raw).hexdigest()
    if doc.get('bus_groups_sha256') != got:
        raise ValueError(f'{path}: made for bus groups {str(doc.get("bus_groups_sha256"))[:12]}, this compile reads {got[:12]}')
    return doc, json.loads(raw)


def propose(vals, stack_start, run, pv_start):
    """kgo so that the latest group gets SHIFT_TOP, vgo so that the V requests sit in the middle of their window"""
    k = requests(vals, stack_start, run, 0, 0, pv_start)
    kgo = max(x[0] for x in k.values()) - K_CENTRE - SHIFT_TOP
    v = [x[1] - (x[0] - kgo - K_CENTRE) for x in k.values()]
    room = V_WINDOW[1] - V_WINDOW[0] - (max(v) - min(v))
    if room < 2 * V_SPARE:
        raise ValueError(f'V requests spread over {max(v) - min(v)} cycles, the window has {V_WINDOW[1] - V_WINDOW[0]}')
    return kgo, min(v) - V_WINDOW[0] - (room + 1) // 2


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=('propose',))
    ap.add_argument('bus_groups')
    ap.add_argument('ages')
    ap.add_argument('--run', type=int, required=True, help='attention_run after the layer start')
    ap.add_argument('--stack-start', required=True)
    ap.add_argument('--from', dest='src', required=True)
    ap.add_argument('--pc-stages', default='3,3')
    ap.add_argument('--pv-start', type=int, required=True, help='PV_START with PV_LAG (1024 + PV_START_FIX)')
    ap.add_argument('--kgo', type=int)
    ap.add_argument('--vgo', type=int)
    ap.add_argument('--lead', type=int, default=335)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    raw = Path(a.bus_groups).read_bytes()
    vals = lane_values(json.loads(raw), json.loads(Path(a.ages).read_text()))
    ss = {k: int(v) for k, v in (x.split('=') for x in a.stack_start.split(','))}
    kgo, vgo = propose(vals, ss, a.run, a.pv_start)
    kgo, vgo = a.kgo or kgo, a.vgo or vgo
    doc = dict(schema=SCHEMA, bus_groups_sha256=hashlib.sha256(raw).hexdigest(), stack_start=ss, stack_start_from=a.src, run=a.run, kgo=kgo, vgo=vgo,
               pc_stages={g: [int(x) for x in a.pc_stages.split(',')] for g in GROUPS})
    r = solve(doc, vals, a.run, a.lead, {8192: a.pv_start})
    Path(a.out).write_text(json.dumps(doc, indent=1) + '\n')
    for g in GROUPS:
        print(g, *(f'{k}={v}' for k, v in r[g].items()))
    print(f'kgo {kgo} vgo {vgo} shifts {min(x["shift"] for x in r.values())}..{max(x["shift"] for x in r.values())} '
          f'V spare {min(x["v_spare"][0] for x in r.values())} / {min(x["v_spare"][1] for x in r.values())}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
