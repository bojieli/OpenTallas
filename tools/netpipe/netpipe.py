#!/usr/bin/env python3
"""NETPIPE: automatic register insertion on long wires of a placed (or floorplanned) ASAP7 kit DB.  stdlib only.

Host entry   : netpipe.py run KITDIR MODE OUTDIR     (MODE pre | post | iter; netpipe_run.sh wraps this)
AUTOLOOP hook: netpipe.py apply --request cut_request.json --out DIR
In-container : netpipe.py solve | pairs | scale | prepaths  (called by netpipe.tcl)
The cut solver, the retiming certificate and the classifier are tools/die_plan/autoclose.py (not re-implemented).
Equivalence is not a gate (owner 2026-12-03): every output carries EQUIVALENCE_PENDING.json."""
import argparse, functools, hashlib, json, os, re, shutil, subprocess, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
for _d in (HERE, os.path.join(HERE, '..', 'die_plan')):
    if os.path.exists(os.path.join(_d, 'autoclose.py')): sys.path.insert(0, _d); break
import autoclose as ac

def np_names(f):
    """run f with the solver's inserted-instance prefix set to np_ (restored afterwards: autoclose keeps acl_ for its own users)"""
    @functools.wraps(f)
    def g(*a, **k):
        old = ac.ACL; ac.ACL = 'np_'
        try: return f(*a, **k)
        finally: ac.ACL = old
    return g

REACH_UM = 405.0                    # plan reach per registered hop, every layer (METHODOLOGY 1.3 / 12 e, [M:reach-405 10-17])
PERIOD_PS = 833.0
DEF_GUARD = dict(pre=0.0, post=100.0, iter=0.0)   # post 100 ps: ASSUMPTION (no measured per-kit file); NP_GUARD_PS / netpipe_guard.json override
# second net of safety (the first is the structural async set/reset cone): reset as a word in a net / instance / pin name ('first', 'burst'
# do not match), the kit's relay names, scan / test controls
RESET_RE = r'(?i)((?<![a-z])(a|n|s|po)?(rst|reset)(n|b|s)?(?![a-z])|u_rrl_|rrelay|(?<![a-z])rr_t\d)'
SCAN_RE = r'(?i)(?<![a-z])(scan_?en(able)?|scan_?mode|test_?en(able)?|test_?mode)(?![a-z])'

def jload(p): return ac.load_json(p)
def jdump(o, p, indent=None):
    with open(p, 'w') as f: json.dump(o, f, indent=indent)

def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''): h.update(b)
    return h.hexdigest()

# ------------------------------------------------------------------ never-cut set
def lib_async_pins(libs):
    """{cell: {pin base}} of the pins a liberty file gives recovery / removal / clear / preset arcs (hard macros' resets)"""
    out = {}
    for path in libs:
        cell = None; pin = None
        with open(path, errors='replace') as f:
            for line in f:
                m = re.match(r'\s*cell\s*\(\s*"?([^")]+)"?\s*\)', line)
                if m: cell = m.group(1); pin = None; continue
                m = re.match(r'\s*(?:pin|bus|bundle)\s*\(\s*"?([^")]+)"?\s*\)', line)
                if m: pin = re.sub(r'\[[\d:]+\]$', '', m.group(1)); continue
                if cell and pin and re.search(r'timing_type\s*:\s*"?(recovery|removal|clear|preset)', line): out.setdefault(cell, set()).add(pin)
    return out

class Cone:
    """transitive fan-in cone of every asynchronous set / reset pin, back to the reset source port / synchroniser"""
    def __init__(s, g, async_pins=None):
        s.nodes = {n['id']: n for n in g['nodes']}; s.in_nets = {}; s.rx = re.compile(RESET_RE); ap = async_pins or {}
        starts = []
        for net in g['nets']:
            for sk in net['sinks']:
                if sk[2] != 'clk': s.in_nets.setdefault(sk[0], []).append((net, sk))
                n = s.nodes[sk[0]]; base = ac.pinbase(sk[1])
                if sk[2] == 'areset' or (n.get('kind') == 'macro' and (base in ap.get(n.get('master'), ()) or s.rx.search(base))):
                    starts.append(net)
        s.start = {n['id'] for n in starts}
        s.nets = {}
        st = list(starts)
        while st:
            net = st.pop()
            if net['id'] in s.nets or not net.get('drv'): continue
            s.nets[net['id']] = net
            d = s.nodes[net['drv'][0]]; k = d.get('kind')
            if k in ('comb', 'icg'): st.extend(n for n, sk in s.in_nets.get(d['id'], ()))
            elif k in ('seq', 'latch') and s.distribution_flop(d['id']):
                st.extend(n for n, sk in s.in_nets.get(d['id'], ()))
    def distribution_flop(s, i):
        """a flop that only passes the reset on: it has an async set / reset itself, is reset-named, or its D comes through
        buffers / inverters alone from a flop, a port or a tie.  A flop with real logic on D is a control source: stop there."""
        ins = s.in_nets.get(i, [])
        if any(sk[2] == 'areset' for n, sk in ins) or s.rx.search(s.nodes[i].get('name', '')): return True
        cur = [n for n, sk in ins if sk[2] == 'data']
        for _ in range(64):
            if len(cur) != 1 or not cur[0].get('drv'): return False
            d = s.nodes[cur[0]['drv'][0]]
            if d.get('kind') in ('seq', 'latch', 'in', 'tie'): return True
            if d.get('kind') != 'comb': return False
            nx = [n for n, sk in s.in_nets.get(d['id'], ())]
            if len(nx) != 1: return False
            cur = nx
        return False

def protected_nets(g, extra_re=RESET_RE, async_pins=None, classes=None):
    """nets that never take a register -> (names, clock-network names).  Classes: clock network (any clk-role sink, or driving a
    cell that is part of it), async set/reset cone, reset by name, scan / test control.  classes (dict) gets the counts."""
    nodes = {n['id']: n for n in g['nodes']}
    clk = set(); st = []
    for net in g['nets']:
        if any(s[2] == 'clk' for s in net['sinks']): clk.add(net['id']); st.append(net)
    in_nets = {}
    for net in g['nets']:
        for s in net['sinks']: in_nets.setdefault(s[0], []).append(net)
    while st:                                    # walk back through clock buffers / inverters / gates
        net = st.pop()
        if not net.get('drv'): continue
        d = nodes[net['drv'][0]]
        if d.get('kind') not in ('comb', 'icg'): continue
        for n2 in in_nets.get(d['id'], ()):
            if n2['id'] in clk: continue
            if d['kind'] == 'icg' and not any(s[0] == d['id'] and s[2] == 'clk' for s in n2['sinks']): continue
            clk.add(n2['id']); st.append(n2)
    cone = Cone(g, async_pins).nets
    rx = re.compile(extra_re) if extra_re else None; sx = re.compile(SCAN_RE)
    names = set(); count = Counter()
    for net in g['nets']:
        if not net.get('drv'): continue
        drv = nodes[net['drv'][0]].get('name', '')
        if net['id'] in clk: c = 'clock'
        elif net['id'] in cone: c = 'async_reset_cone'
        elif rx and (rx.search(net['name']) or rx.search(drv)): c = 'reset_name'
        elif sx.search(net['name']) or sx.search(drv): c = 'scan_test'
        else: continue
        names.add(net['name']); count[c] += 1
    if classes is not None: classes.update(count)
    return names, {n['name'] for n in g['nets'] if n['id'] in clk}

def self_check(g, async_pins=None, prefix='np_'):
    """inserted flops whose D or Q side reaches an async set / reset pin or a clock pin -> list of (flop, why)"""
    nodes = {n['id']: n for n in g['nodes']}
    cone = Cone(g, async_pins)
    out_nets = {}; din = {}
    for net in g['nets']:
        if net.get('drv'): out_nets.setdefault(net['drv'][0], []).append(net)
        for sk in net['sinks']:
            if sk[2] == 'data': din.setdefault(sk[0], []).append(net)
    bad = []
    for i, n in nodes.items():
        if not (n['name'].startswith(prefix) and n.get('kind') == 'seq'): continue
        for net in din.get(i, []):
            if net['id'] in cone.nets: bad.append((n['name'], 'D net %s is in an async reset cone' % net['name']))
        st = list(out_nets.get(i, [])); seen = set()
        while st:                                       # Q side: through this register's inverter and plain logic
            net = st.pop()
            if net['id'] in seen: continue
            seen.add(net['id'])
            if net['id'] in cone.nets: bad.append((n['name'], 'Q side net %s reaches an async reset' % net['name'])); break
            if any(sk[2] in ('clk', 'areset') for sk in net['sinks']): bad.append((n['name'], 'Q side net %s drives a clock / reset pin' % net['name'])); break
            for sk in net['sinks']:
                if nodes[sk[0]].get('kind') == 'comb': st.extend(out_nets.get(sk[0], []))
    return bad

HOLD_NAME_RE = r'(ot_dp_dly|u_dly|\.dly_|dly_cnt|hold_pad|hold_buf|(?<![a-z])r\d+pad|_pad_|pad_u_|strap)'      # kit hold / delay structures: never split by a register
HOLD_MASTER_RE = r'^(HB\d|DLY)'

def hold_nets(g):
    nodes = {n['id']: n for n in g['nodes']}; rx = re.compile(HOLD_NAME_RE); mx = re.compile(HOLD_MASTER_RE); out = set()
    def hit(i): n = nodes[i]; return bool(rx.search(n.get('name', '')) or mx.search(n.get('master', '') or ''))
    for net in g['nets']:
        if net.get('drv') and (hit(net['drv'][0]) or any(hit(s[0]) for s in net['sinks'] if s[2] == 'data')): out.add(net['name'])
    return out

# ------------------------------------------------------------------ pre-CTS clock frame
def frame_artefacts(g, pj):
    """paths into / out of a hard macro whose clock has no ideal pre-CTS latency while the flop side has one: they read too tight
    (or too loose) by that latency.  Never cut.  -> (path indices, clock net names of the macros concerned)"""
    nodes = {n['id']: n for n in g['nodes']}; nbr = None; idx = []; clks = set()
    for i, p in enumerate(pj['paths']):
        a, b = nodes[p['points'][0]['node']], nodes[p['points'][-1]['node']]
        l, c = p.get('launch_clk') or 0.0, p.get('capture_clk') or 0.0
        m = None
        if a.get('kind') == 'macro' and abs(l) < 1 and c > 50 and b.get('kind') != 'macro': m = a
        elif b.get('kind') == 'macro' and abs(c) < 1 and l > 50 and a.get('kind') != 'macro': m = b
        if m is None: continue
        nbr = nbr or Nbr(g); idx.append(i); clks.add(nbr.ungated(m['id']) or m['name'])
    return idx, sorted(clks)

CONSTRUCT = {
    'LOOP': 'elastic/relay stage if valid-ready or schedule-regenerable, else multicycle / rate (ot_dc_mcp_port, ot_dc_phase)',
    'MACRO-ARC': 're-place: keep receiver/launcher flops at the macro pins; else multicycle access (ot_dc_mcp_port)',
    'ARC-CELL': 'one cell arc exceeds the cycle: re-place / resize, else multicycle (ot_dc_mcp_port)',
    'ARC-WIRE': 're-place the two endpoints closer; a single arc exceeds the cycle',
    'ARC-BOUND': 're-place the two endpoints closer; a single arc exceeds the cycle',
    'CLK-LATENCY': 'not a wire: clock latency difference of this frame (port / tap latency); fix in CTS or the clock plan, no register',
    'CLK-LATENCY-FRAME': 'pre-CTS SDC has no ideal latency on this macro clock: judge after CTS (iter); the kit SDC owner adds the latency',
    'LATCH-START': 'latch not retimed: re-place the endpoints or move the latch stage in the generator',
    'LATCH-END': 'latch not retimed: re-place the endpoints or move the latch stage in the generator',
    'PORT-IN-BUDGET': 'input delay alone exceeds the budget: port latency / die seam contract',
    'PORT-OUT-BUDGET': 'output delay alone exceeds the budget: port latency / die seam contract',
    'RECOVERY': 'reset recovery: registered reset tree in the generator',
    'STATIC': 'path through a protected (clock / reset / test) net: registered reset or control tree in the generator, never a netlist cut'}

def better(a, b, target):
    """accept test of a layer on the guarded target: fewer paths below it, or less total deficit below it"""
    def score(pj):
        d = [p['slack'] - target for p in pj['paths'] if p['slack'] < target]
        return len(d), sum(d)
    (na, ta), (nb, tb) = score(a), score(b)
    return nb < na or tb > ta + 0.5

# ------------------------------------------------------------------ clock of a new flop
class Nbr:
    def __init__(s, g):
        s.nodes = {n['id']: n for n in g['nodes']}; s.fwd = {}; s.bwd = {}; s.clk = {}; s.net = {n['id']: n for n in g['nets']}
        for net in g['nets']:
            d = net.get('drv')
            for sk in net['sinks']:
                if sk[2] == 'clk': s.clk[sk[0]] = net['id']
                elif d and sk[2] == 'data':
                    s.fwd.setdefault(d[0], []).append(sk[0]); s.bwd.setdefault(sk[0], []).append(d[0])
    def ungated(s, i):
        n = s.clk.get(i)
        for _ in range(8):
            if n is None: return None
            d = s.net[n].get('drv')
            if d and s.nodes[d[0]].get('kind') == 'icg': n = s.clk.get(d[0]); continue
            return s.net[n]['name']
        return None
    def seqs(s, seeds, adj, limit=4000):
        """nearest clocked flops reached from seeds through comb cells"""
        out = []; seen = set(seeds); q = list(seeds); i = 0
        while i < len(q) and i < limit:
            v = q[i]; i += 1; k = s.nodes[v].get('kind')
            if k in ('seq', 'latch'):
                if v in s.clk: out.append(v)
                continue
            if k != 'comb' and v not in seeds: continue
            for w in adj.get(v, ()):
                if w not in seen: seen.add(w); q.append(w)
        return out
    def neighbours(s, drv, tsinks):
        return s.seqs([t for t in tsinks], s.fwd), s.seqs([drv], s.bwd)

def pick_clock(nbr, drv, tsinks, x, y):
    """the ungated clock net used by the fan-out (else fan-in) flop nearest to (x,y): (net name, flop node) or (None, None)"""
    fo, fi = nbr.neighbours(drv, tsinks)
    for group in (fo, fi):
        cand = [(abs(nbr.nodes[f].get('x', 0) - x) + abs(nbr.nodes[f].get('y', 0) - y), f) for f in group if nbr.ungated(f)]
        if cand:
            f = min(cand)[1]; return nbr.ungated(f), f
    for group in (tsinks, [drv]):          # hard-macro to hard-macro / port: the macro's own clock net
        for i in group:
            if nbr.nodes[i].get('kind') == 'macro' and nbr.ungated(i): return nbr.ungated(i), i
    cand = [(abs(n.get('x', 0) - x) + abs(n.get('y', 0) - y), i) for i, n in nbr.nodes.items() if n.get('kind') == 'seq' and nbr.ungated(i)]
    if cand:
        f = min(cand)[1]; return nbr.ungated(f), f
    return None, None

# ------------------------------------------------------------------ eco (ids) -> layer (names)
def name_layer(g, eco, layer_no, never=frozenset(), place_frac=None, where=None):
    nbr = Nbr(g); nodes = nbr.nodes; nets = nbr.net
    cuts = []; dropped = []
    for c in eco['cuts']:
        net = nets[c['net']]
        if net['name'] in never or any(s[2] == 'clk' for s in net['sinks']):
            dropped.append(dict(net=net['name'], reason='PROTECTED')); continue
        drv = net['drv'][0]; ts = [t[0] for t in c['t_sinks']]
        dx, dy = nodes[drv].get('x', 0), nodes[drv].get('y', 0)
        sx = sum(nodes[t].get('x', 0) for t in ts) / len(ts); sy = sum(nodes[t].get('y', 0) for t in ts) / len(ts)
        k = c.get('stages', 1); f = place_frac if place_frac is not None else 1.0 / (k + 1)
        if where and c['net'] in where:          # pre mode: unplaced chain cells have no position, use the fixed ends
            dx, dy, sx, sy, need = where[c['net']]; f = 1.0 / (max(need, k) + 1)
        x, y = dx + (sx - dx) * f, dy + (sy - dy) * f
        clk, cf = pick_clock(nbr, drv, ts, x, y)
        if clk is None and c.get('clk_like') is not None: cf = c['clk_like']; clk = nbr.ungated(cf)
        if clk is None: dropped.append(dict(net=net['name'], reason='NO-CLOCK')); continue
        cuts.append(dict(name='np_%d_%d' % (layer_no, len(cuts)), net=net['name'],
                         drv=[nodes[drv]['name'], net['drv'][1], nodes[drv].get('kind')],
                         sinks=[[nodes[a]['name'], p, nodes[a].get('kind') in ('in', 'out', 'inout')] for a, p in c['t_sinks']],
                         clk_net=clk, flop=nodes[cf].get('master') if cf is not None else None, x=round(x, 3), y=round(y, 3),
                         sink_x=[round(dx + (sx - dx) * (i + 1) / (k + 1), 3) for i in range(k)],
                         sink_y=[round(dy + (sy - dy) * (i + 1) / (k + 1), 3) for i in range(k)],
                         stages=k, span_um=round(abs(sx - dx) + abs(sy - dy), 1)))
    return cuts, dropped

def check_clocks(g, prefix='np_'):
    """every inserted flop clocks on a net also used by one of its fan-in or fan-out flops (when it has any). -> bad list"""
    nbr = Nbr(g); bad = []
    for i, n in nbr.nodes.items():
        if not (n['name'].startswith(prefix) and n.get('kind') == 'seq'): continue
        mine = nbr.ungated(i)
        if mine is None: bad.append((n['name'], 'NO-CLOCK')); continue
        fo = nbr.seqs(list(nbr.fwd.get(i, ())), nbr.fwd); fi = nbr.seqs(list(nbr.bwd.get(i, ())), nbr.bwd)
        use = {nbr.ungated(f) for f in fo + fi if f != i}
        if use and mine not in use: bad.append((n['name'], 'clock %s not used by neighbours %s' % (mine, sorted(x for x in use if x)[:3])))
    return bad

# ------------------------------------------------------------------ solve one layer
def solver_opts(static=()):
    return ac.mkopts(static_set=sorted(static) or None, reset_free=True, arc_wire=True, latch='skip', recovery='skip', port_in='skip', clk_latency='skip')

def env_async(env=os.environ):
    p = env.get('NP_ASYNC_PINS')
    if p and os.path.exists(p): return {k: set(v) for k, v in jload(p).items()}
    return {}

@np_names
def solve_layer(g, pj, acst, layer_no, env=os.environ, never=None, request=None):
    """-> (layer dict, eco).  layer['cuts'] is name-based; layer['raw'] keeps what state merge / cert need"""
    if never is None: never = protected_nets(g, async_pins=env_async(env))[0]
    nocut = env.get('NP_NOCUT_FILE')
    extra = set()
    if nocut and os.path.exists(nocut):
        with open(nocut) as f: extra = {l.strip() for l in f if l.strip()}
    # protected nets (clock / reset distribution) are not data edges at all; NO_CUT (rigid tie) only for nets the apply refused
    ac.NO_CUT.clear(); ac.NO_CUT.update(extra); ac.NO_CUT.update(hold_nets(g) - never)
    hits = []
    if request:
        keys = request_keys(request); nm = {n['id']: n['name'] for n in g['nodes']}
        pj = filter_paths(g, pj, request)
        hits = sorted({i for p in pj['paths'] if p['slack'] < pj.get('target_ps', 0)
                       for i in match_request(keys, nm[p['points'][0]['node']], nm[p['points'][-1]['node']])})
    win = float(env.get('NP_WIN_PS', '120') or 0) or None
    fidx, fclks = frame_artefacts(g, pj) if env.get('NP_MODE', 'post') == 'post' else ([], [])
    full_paths = pj['paths']
    if fidx:
        drop = set(fidx); pj = dict(pj, paths=[p for i, p in enumerate(full_paths) if i not in drop])
        kept = [i for i in range(len(full_paths)) if i not in drop]
    eco = ac.solve(g, pj, solver_opts(never), None, acst, it=(acst or {}).get('iter', 0) + 1, price=1,
                   unc=float(env.get('NP_UNC_PS', 60)), setup=float(env.get('NP_SETUP_PS', 25)),
                   clk2q=float(env.get('NP_CLK2Q_PS', 60)), win_ps=win, maxp=int(env.get('NP_NPATH', 20000)),
                   max_fpp=None, lane_mode=env.get('NP_LANE_MODE', 'auto'), path_cost=0)
    where = {}
    if env.get('NP_MODE') == 'pre':
        byid = {n['id']: n for n in g['nodes']}
        for p in pj['paths']:
            a, b = byid[p['points'][0]['node']], byid[p['points'][-1]['node']]
            ends = (a.get('x', 0), a.get('y', 0), b.get('x', 0), b.get('y', 0), p.get('need', 1))
            for q in p['points'][:-1]: where.setdefault(q['net'], ends)
    cuts, dropped = name_layer(g, eco, layer_no, never | extra, where=where)
    if dropped:     # a partial cut is never applied
        cuts = []
    eco['stats']['flops_added'] = sum(c.get('stages', 1) for c in eco['cuts'])
    layer = dict(layer=layer_no, cuts=cuts, dropped=dropped, req_hits=hits,
                 unresolved=sorted({(kept[x['path']] if fidx else x['path']) for k_ in ('loop_bound', 'skipped', 'deferred') for x in eco[k_]}),
                 frame_paths=len(fidx), frame_clocks=fclks,
                 raw=dict(iter=eco['iter'], lag=eco.get('lag', {}), core_port_lag=eco.get('core_port_lag', {}),
                          lane_lag=eco.get('lane_lag', []), opts=eco.get('opts', {}), graph_sig=eco.get('graph_sig'),
                          cuts=[], stats=dict(flops_added=eco['stats']['flops_added'], nets_cut=len(eco['cuts']))),
                 skipped_by_class=eco['stats'].get('skipped_by_class', {}),
                 loop_bound=[dict(cls=l['class'], start=l.get('start'), end=l.get('end'), slack=l['slack']) for l in eco['loop_bound']],
                 assumptions=eco['assumptions'])
    return layer, eco

@np_names
def ac_state(layers):
    st = None
    for l in layers: st = ac.merge(st, dict(l['raw']))
    return st

# ------------------------------------------------------------------ measured paths (iter)
def pin_of(g_idx, p, which):
    """(node name, pin, is_port) of a dumped path's start (driver pin of its first net) or end (sink pin of its last net)"""
    nodes, nets = g_idx
    pts = p['points']
    if which == 'start':
        n = nodes[pts[0]['node']]; net = nets.get(pts[0]['net'])
        pin = net['drv'][1] if net and net.get('drv') else n['name']
    else:
        n = nodes[pts[-1]['node']]; net = nets.get(pts[-2]['net']) if len(pts) > 1 else None
        pin = next((s[1] for s in net['sinks'] if s[0] == n['id']), None) if net else None
    return n['name'], pin, n.get('kind') in ('in', 'out', 'inout')

def measured_pairs(g, pj, target):
    idx = ({n['id']: n for n in g['nodes']}, {n['id']: n for n in g['nets']})
    out = {}
    for p in pj['paths']:
        if p['slack'] >= target or len(p['points']) < 2: continue
        a = pin_of(idx, p, 'start'); b = pin_of(idx, p, 'end')
        if a[1] is None or b[1] is None: continue
        k = (a, b)
        if k not in out or p['slack'] < out[k]: out[k] = p['slack']
    return [dict(start=list(a), end=list(b), slack=s) for (a, b), s in sorted(out.items(), key=lambda kv: kv[1])]

def _esc(s):          # OpenDB instance names already carry the glob escapes (r\[1\]); only bare metacharacters get one
    return re.sub(r'(?<!\\)([\[\]\*\?])', r'\\\1', s)

def report_args(g, pairs, cap=2000):
    """report_checks argument lists (one per measured pair that exists by name in the current netlist), and the unmatched"""
    names = {n['name'] for n in g['nodes']}; out = []; miss = []
    for pr in pairs[:cap]:
        (an, ap, aport), (bn, bp, bport) = pr['start'], pr['end']
        if an not in names or bn not in names: miss.append(pr); continue
        a = '-from [get_ports {%s}]' % _esc(an) if aport else '-through [get_pins {%s/%s}]' % (_esc(an), _esc(ap))
        b = '-to [get_ports {%s}]' % _esc(bn) if bport else '-to [get_pins {%s/%s}]' % (_esc(bn), _esc(bp))
        out.append('%s %s' % (a, b))
    return out, miss

def scale_paths(g_cur, pj_cur, pairs, target):
    """take each current-frame path of a measured pair and stretch its arrivals so its slack equals the measured slack
    (required time kept).  -> paths json for the solver"""
    idx = ({n['id']: n for n in g_cur['nodes']}, {n['id']: n for n in g_cur['nets']})
    want = {(p['start'][0], p['end'][0]): p['slack'] for p in pairs}
    pj_cur = dict(pj_cur, paths=[p for p in pj_cur['paths'] if len(p['points']) >= 2])
    out = []; seen = set()
    for p in pj_cur['paths']:
        if len(p['points']) < 2: continue
        k = (idx[0][p['points'][0]['node']]['name'], idx[0][p['points'][-1]['node']]['name'])
        if k not in want or k in seen: continue
        seen.add(k)
        pts = p['points']; a0 = pts[0]['arr']; am = pts[-1]['arr']; req = am + p['slack']
        am2 = req - want[k]
        f = (am2 - a0) / (am - a0) if am > a0 and am2 > am else 1.0
        q = dict(p, slack=min(p['slack'], want[k]), scale=round(f, 3),
                 points=[dict(x, arr=a0 + (x['arr'] - a0) * f) for x in pts])
        out.append(q)
    # force-by-measurement: a pair the placed frame does not report (or reports as passing without a path) is still cut,
    # from a path found in the netlist graph, with the MEASURED slack and a delay spread over its geometry
    synth = 0
    for pr in pairs:
        k = (pr['start'][0], pr['end'][0])
        if k in seen: continue
        q = synth_path(g_cur, pr, pj_cur.get('period_ps', PERIOD_PS))
        if q: out.append(q); synth += 1
    return dict(pj_cur, target_ps=target, paths=out, matched=len(seen), wanted=len(want), synthesized=synth)

def synth_path(g, pr, period, unc=60.0, setup=25.0, maxn=200000):
    nodes = {n['id']: n for n in g['nodes']}
    if not hasattr(synth_path, '_c') or synth_path._c[0] is not g:
        nm = {}; fwd = {}
        for n in g['nodes']: nm.setdefault(n['name'], n['id'])
        for net in g['nets']:
            d = net.get('drv')
            if d:
                for sk in net['sinks']:
                    if sk[2] == 'data': fwd.setdefault(d[0], []).append((sk[0], net['id']))
        synth_path._c = (g, nm, fwd)
    _, nm, fwd = synth_path._c
    a, b = nm.get(pr['start'][0]), nm.get(pr['end'][0])
    if a is None or b is None: return None
    prev = {a: None}; q = [a]; i = 0
    while i < len(q) and i < maxn and b not in prev:
        v = q[i]; i += 1
        if v != a and nodes[v].get('kind') not in ('comb',): continue
        for w, nid in fwd.get(v, ()):
            if w not in prev: prev[w] = (v, nid); q.append(w)
    if b not in prev: return None
    chain = []; v = b
    while prev[v] is not None: u, nid = prev[v]; chain.append((u, nid)); v = u
    chain.reverse()
    Pp = period - unc - setup; end = Pp - pr['slack']
    pts = []; xs = [nodes[u].get('x', 0) for u, _ in chain] + [nodes[b].get('x', 0)]; ys = [nodes[u].get('y', 0) for u, _ in chain] + [nodes[b].get('y', 0)]
    tot = sum(abs(xs[i + 1] - xs[i]) + abs(ys[i + 1] - ys[i]) for i in range(len(chain))) or 1.0
    run = 0.0; t0 = 60.0
    for i, (u, nid) in enumerate(chain):
        pts.append(dict(node=u, net=nid, arr=t0 + (end - t0) * run / tot, x=xs[i], y=ys[i]))
        run += abs(xs[i + 1] - xs[i]) + abs(ys[i + 1] - ys[i])
    pts.append(dict(node=b, net=-1, arr=end, x=xs[-1], y=ys[-1]))
    return dict(slack=pr['slack'], start=a, end=b, end_role='data', launch_clk=0, capture_clk=0, in_delay=None, out_delay=None, points=pts, synthesized=True)

# ------------------------------------------------------------------ request filter (autoloop)
def _stem(s): return re.sub(r'\d+', '#', ac.stem(s or ''))

def request_keys(req):
    out = {}
    for r in req.get('requests', []):
        b = r.get('bundle', {}); f = (b.get('from') or {}).get('inst') or b.get('name', ''); t = (b.get('to') or {}).get('inst') or b.get('name', '')
        out[r['id']] = (_stem(f), _stem(t))
    return out

def match_request(keys, start_name, end_name):
    s, e = _stem(start_name), _stem(end_name)
    return [i for i, (f, t) in keys.items() if (not f or s.startswith(f)) and (not t or e.startswith(t))]

def filter_paths(g, pj, request):
    keys = request_keys(request); names = {n['id']: n['name'] for n in g['nodes']}
    if not keys: return dict(pj, paths=[])
    return dict(pj, paths=[p for p in pj['paths'] if match_request(keys, names[p['points'][0]['node']], names[p['points'][-1]['node']])])

# ------------------------------------------------------------------ pre-place paths
def pre_paths(g, reach=REACH_UM, period=PERIOD_PS, unc=60.0, setup=25.0, clk2q=60.0, max_nodes=20000):
    """paths between fixed objects (macro pins, ports) whose Manhattan span needs more registers than the netlist has.  Already
    inserted np_ flops count as stages (they are unplaced, never a position); pairs with the design's own flops in between are
    left to post mode; strap ports are static configuration, never staged.  Delay model: span * (budget per cycle / reach); arrivals only set where the solver may cut."""
    nodes = {n['id']: n for n in g['nodes']}; nets = {n['id']: n for n in g['nets']}
    fwd = {}; srcs = {}
    for net in g['nets']:
        d = net.get('drv')
        if not d: continue
        data = [s for s in net['sinks'] if s[2] == 'data']
        if not data: continue
        fwd.setdefault(d[0], []).extend((s[0], net['id'], s[1]) for s in data)
        n = nodes[d[0]]
        if n['kind'] in ('macro', 'in') and not (n['kind'] == 'in' and re.search(r'(?i)(?<![a-z])strap', n['name'])):
            k_ = (n['name'], ac.pinbase(d[1])) if n['kind'] == 'macro' else ('', re.sub(r'\[\d+\]$', '', n['name']))
            e_ = srcs.setdefault(k_, ([], set())); e_[0].append(d[0]); e_[1].add(net['id'])
    def fixed(n): return n['kind'] in ('macro', 'out')
    Pp = period - unc - setup; cyc = Pp - clk2q
    out = []; worst = {}
    for key, (ss, first_nets) in sorted(srcs.items()):
        ss = sorted(set(ss))
        prev = {s: None for s in ss}; regs = {s: 0 for s in ss}; root = {s: s for s in ss}
        dq0 = list(ss); dq1 = []; seen_n = 0; hits = []
        level = 0
        while dq0 or dq1:
            if not dq0: dq0, dq1 = dq1, []; level += 1
            v = dq0.pop(); seen_n += 1
            if seen_n > max_nodes: break
            if v not in ss and regs[v] != level: continue
            for w, nid, pin in fwd.get(v, ()):
                if prev[v] is None and v in ss and nid not in first_nets: continue     # only this source bundle's pins
                m = nodes[w]
                inc = 1 if m['kind'] in ('seq', 'latch') else 0
                r = regs[v] + inc
                if w in regs and regs[w] <= r: continue
                regs[w] = r; prev[w] = (v, nid); root[w] = root[v]
                if fixed(m): hits.append((w, pin)); continue
                if r > 8: continue
                (dq0 if r == level else dq1).append(w)
        for w, pin in hits:
            a, b = nodes[root[w]], nodes[w]
            span = abs(a.get('x', 0) - b.get('x', 0)) + abs(a.get('y', 0) - b.get('y', 0))
            chain = []; v = w
            while prev[v] is not None:
                u, nid = prev[v]; chain.append((u, nid)); v = u
            chain.reverse()
            regs_ = [nodes[u]['name'] for u, _ in chain[1:] if nodes[u]['kind'] in ('seq', 'latch')]
            if any(not x.startswith('np_') for x in regs_):   # existing station flops: placed with their neighbours, post mode judges
                continue
            need = int(-(-(span - 1e-6) // reach)) - 1 - len(regs_)
            if need < 1: continue
            m = len(chain)
            delay = span / reach * cyc
            pts = []
            for i, (u, nid) in enumerate(chain):
                t = clk2q + (delay * i / m)
                pts.append(dict(node=u, net=nid, arr=t, x=nodes[u].get('x', 0), y=nodes[u].get('y', 0)))
            end_arr = clk2q + delay
            pts.append(dict(node=w, net=-1, arr=end_arr, x=b.get('x', 0), y=b.get('y', 0)))
            out.append(dict(slack=Pp - end_arr, start=chain[0][0], end=w, end_role='data', launch_clk=0, capture_clk=0,
                            in_delay=None, out_delay=None, points=pts, span_um=round(span, 1), need=need))
    out.sort(key=lambda p: p['slack'])
    return dict(period_ps=period, target_ps=0, ideal_clocks=True, paths=out)

# ------------------------------------------------------------------ lag / bundles / residue / report
@np_names
def lag_report(g0, gN, layers):
    """cert + per port lag read back from the final netlist"""
    st = ac_state(layers)
    info = {}
    if st is None:
        return dict(verdict='PASS-NOCHANGE', detail='no cut made'), {}, st
    ok, msg = ac.cert(g0, gN, st, info=info)
    return dict(verdict='PASS' if ok else 'FAIL', detail=msg), info.get('lag', {}), st

def lag_json(g0, lag, cert, layers, typ, db_sha):
    dirs = {}
    for n in g0['nodes']:
        if n['kind'] in ('in', 'out'): dirs.setdefault(re.sub(r'\[\d+\]$', '', n['name']), [n['kind'], 0]); dirs[re.sub(r'\[\d+\]$', '', n['name'])][1] += 1
    known = cert['verdict'] != 'FAIL'
    ports = [dict(port=p, dir=k, bits=b, lag_cycles=(int(lag.get(p, 0)) if known else None)) for p, (k, b) in sorted(dirs.items())]
    bund = {}
    for l in layers:
        for c in l['cuts']:
            sinks = c['sinks']
            k = (_stem(c['drv'][0]), _stem(sinks[0][0]))
            e = bund.setdefault(k, {'from': ac.stem(c['drv'][0]), 'to': ac.stem(sinks[0][0]), 'bits': {}, 'span': 0.0})
            e['bits'][l['layer']] = e['bits'].get(l['layer'], 0) + 1; e['span'] = max(e['span'], c.get('span_um', 0))
    bundles = [{'from': e['from'], 'to': e['to'], 'bits': max(e['bits'].values()), 'stages': len(e['bits']), 'span_um': e['span']}
               for e in bund.values()]
    core = {}
    for l in layers:
        for k, v in l['raw'].get('core_port_lag', {}).items(): core[k] = core.get(k, 0) + v
    return {'schema': 'netpipe.lag.v1', 'type': typ, 'db_sha_in': db_sha, 'valid': known, 'ports': ports,
            'bundles': bundles, 'macro_port_lag': core,
            'note': 'lag_cycles relative to the type inputs (inputs 0); macro_port_lag = pin bundles treated as elastic lanes (consumers must follow)'}

def residue(g, pj, target, layers):
    """what is still failing, by class, with the construct to use"""
    opts = solver_opts(protected_nets(g, async_pins=env_async())[0])
    pj2 = dict(pj, target_ps=target)
    rows = ac.classify(g, pj2, opts)
    frame = set(frame_artefacts(g, pj)[0])
    nodes = {n['id']: n for n in g['nodes']}
    grp = {}
    for i, s, e, sl, cls in rows:
        p = pj['paths'][i]; a = nodes[p['points'][0]['node']]; b = nodes[p['points'][-1]['node']]
        if i in frame: c = 'CLK-LATENCY-FRAME'
        elif cls.startswith('LOOP'): c = 'LOOP'
        elif cls in ('ARC-CELL', 'ARC-WIRE', 'ARC-BOUND') and 'macro' in (a['kind'], b['kind']): c = 'MACRO-ARC'
        else: c = cls
        k = (c, _stem(a['name']), _stem(b['name']))
        r = grp.setdefault(k, {'class': c, 'autoclose_class': cls, 'from': ac.stem(a['name']), 'to': ac.stem(b['name']), 'bits': 0, 'worst_ps': sl,
                               'construct': CONSTRUCT.get(c, 'next pass (iter) or re-place')})
        r['bits'] += 1; r['worst_ps'] = min(r['worst_ps'], sl)
    return {'schema': 'netpipe.residue.v1', 'target_ps': target, 'entries': sorted(grp.values(), key=lambda r: r['worst_ps'])}

def frame_numbers(pj, target):
    fail = [p['slack'] for p in pj['paths'] if p['slack'] < target]
    return {'wns_ps': pj.get('wns'), 'tns_ps': pj.get('tns'), 'n_fail': len(fail), 'fail_tns_ps': round(sum(fail), 1), 'target_ps': target}

def pending_json(layers, lag, typ):
    changes = [{'kind': 'stage', 'where': '%s -> %s (%d bits)' % (b['from'], b['to'], b['bits']), 'cycles': b['stages']} for b in lag['bundles']]
    missing = []
    for p in lag['ports']:
        if p['lag_cycles']: missing.append('port %s lag %+d: no consumer wired' % (p['port'], p['lag_cycles']))
    for k, v in lag['macro_port_lag'].items(): missing.append('macro pin bundle %s lag %+d: no consumer wired' % (k, v))
    ass = sorted({a for l in layers for a in l.get('assumptions', [])})
    ass.append('inserted flops have no reset (reset arcs not retimed)')
    plan = hashlib.sha256(json.dumps([l['cuts'] for l in layers], sort_keys=True).encode()).hexdigest()[:12]
    return {'equivalence': 'PENDING', 'type': typ, 'changes': changes, 'lag_consumers_missing': missing, 'assumptions': ass,
            'plan_sha': plan, 'lane': 'NETPIPE'}

def cut_response(request, layers, res):
    keys = request_keys(request)
    results = []
    for r in request.get('requests', []):
        f, t = keys[r['id']]
        cuts = [c for l in layers if r['id'] in l.get('req_hits', ()) for c in l['cuts']]      # the solve was restricted to the requested paths
        left = [e for e in res['entries'] if _stem(e['from']).startswith(f) and _stem(e['to']).startswith(t)]
        if cuts:
            bits = len({c['net'] for c in cuts}); want = (r.get('bundle') or {}).get('bits') or bits
            results.append({'id': r['id'], 'status': 'WIDENED' if bits > want else 'APPLIED', 'reason': '' if not left else 'residue left: %s' % left[0]['class'],
                            'cut': {'bundles': [{'name': (r.get('bundle') or {}).get('name', ''), 'bits': bits}], 'instances': 'netlist cut of this type'},
                            'lag': [{'scope': (r.get('bundle') or {}).get('name', ''), 'delta_cycles': max(c['stages'] for c in cuts), 'rate': 1, 'access_cycles': 1}],
                            'x_action': 'stage', 'x_equivalence': {'missing_consumers': ['see EQUIVALENCE_PENDING.json']}})
        else:
            reason = 'LOOP-NEEDS-RATE' if any(e['class'] == 'LOOP' for e in left) else ('ALREADY' if not left else 'NO-GENERATOR-KNOB')
            results.append({'id': r['id'], 'status': 'ALREADY' if reason == 'ALREADY' else 'REFUSED', 'reason': '' if reason == 'ALREADY' else reason, 'lag': []})
    return {'schema': 'autoloop.cut_response.v1', 'die': request.get('die', ''), 'type': request.get('type', ''), 'iter': request.get('iter', 0),
            'request_sha': hashlib.sha256(json.dumps(request, sort_keys=True).encode()).hexdigest(), 'results': results,
            'exact': {}}

# ------------------------------------------------------------------ host orchestration
def kit_info(kit):
    import glob
    bases = sorted(glob.glob(os.path.join(kit, 'run', 'results', 'asap7', '*', 'base')))
    if len(bases) != 1: raise SystemExit('netpipe: expected one results base under %s, found %d' % (kit, len(bases)))
    base = bases[0]
    m = re.search(r'^export\s+DESIGN_NAME\s*=\s*(\S+)', open(os.path.join(kit, 'config.mk')).read(), re.M)
    return base, (m.group(1) if m else os.path.basename(os.path.dirname(base)))

def pick_db(base, names):
    for n in names:
        p = os.path.join(base, n)
        if os.path.isfile(p) and os.path.getsize(p) > 0: return p
    return None

def report_db(rep):
    if os.path.isdir(rep):
        import glob
        for n in ('6_final.odb', '5_1_grt.odb', '4_cts.odb'):
            hit = [p for p in glob.glob(os.path.join(rep, '**', n), recursive=True) if os.path.getsize(p) > 0]
            if hit: return hit[0]
        raise SystemExit('netpipe: no stage DB under NP_REPORT=%s' % rep)
    if not os.path.isfile(rep) or not os.path.getsize(rep): raise SystemExit('netpipe: NP_REPORT %s is not a DB' % rep)
    return rep

def pick_frame(kit_frame):
    """the kit's own TT frame when it has the cut marker and the post-place branch, else the repository frame"""
    if kit_frame and os.path.isfile(kit_frame):
        t = open(kit_frame).read()
        if 'return [list $max_hop $length $span $stages]' in t and 'OT_POSTPLACE_WORST' in t: return kit_frame
        sys.stderr.write('netpipe: %s has no post-place frame marker; using the repository frame\n' % kit_frame)
    return os.path.join(DIEPLAN, 'tt_setup_repair.tcl')

def compose_tcl(out, frame, body):
    lines = open(frame).read().split('\n')
    cut = next(i for i, l in enumerate(lines) if 'return [list $max_hop $length $span $stages]' in l)
    head = '\n'.join(lines[:cut + 2])
    with open(out, 'w') as f:
        f.write(head + '\n' + open(os.path.join(DIEPLAN, 'autoclose_dump.tcl')).read() + '\n' + open(os.path.join(HERE, body)).read())

DIEPLAN = next((d for d in (os.path.join(HERE, '..', 'die_plan'), HERE) if os.path.exists(os.path.join(d, 'autoclose_dump.tcl'))), HERE)

def docker(kit, out, script, env, log, repdir=None, name='np'):
    mem = os.environ.get('NP_MEM', '48'); th = os.environ.get('NP_THREADS', '8')
    cmd = ['docker', 'run', '--rm', '--name', '%s-%d' % (name, os.getpid()), '--cpus=' + th, '--memory=%sg' % mem, '--memory-swap=%sg' % mem,
           '--user', '%d:%d' % (os.getuid(), os.getgid()), '-e', 'HOME=/tmp', '-v', kit + ':/work:ro', '-v', out + ':/out']
    if repdir: cmd += ['-v', repdir + ':/rep:ro']
    for k, v in env.items(): cmd += ['-e', '%s=%s' % (k, v)]
    cmd += [os.environ.get('NP_IMAGE', 'openroad/orfs:asap7lock'), 'bash', '-c',
            'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /out; openroad -threads %s -exit /out/tool/%s > /out/%s 2>&1' % (th, script, log)]
    r = subprocess.run(cmd)
    if r.returncode:
        sys.stderr.write(subprocess.run(['tail', '-n', '25', os.path.join(out, log)], capture_output=True, text=True).stdout)
    return r.returncode

def guard_of(kit, mode):
    v = os.environ.get('NP_GUARD_PS', '')
    if v != '': return float(v), 'env NP_GUARD_PS'
    p = os.path.join(kit, 'netpipe_guard.json')
    if os.path.exists(p):
        d = jload(p)
        if mode + '_guard_ps' in d: return float(d[mode + '_guard_ps']), p
    return DEF_GUARD[mode], 'default (ASSUMPTION)'

def link_copy(a, b):
    if os.path.abspath(a) == os.path.abspath(b): return
    if os.path.exists(b): os.unlink(b)
    subprocess.run(['cp', '--reflink=auto', a, b], check=True)
    os.chmod(b, 0o644)

def run(kit, mode, out):
    kit = os.path.abspath(kit); out = os.path.abspath(out); os.makedirs(out, exist_ok=True)
    base, typ = kit_info(kit)
    target = float(os.environ.get('NP_TARGET_PS') or -42)
    guard, guard_src = guard_of(kit, mode)
    request = jload(os.environ['NP_REQUEST']) if os.environ.get('NP_REQUEST') else None
    state_p = os.environ.get('NP_STATE') or os.path.join(out, 'netpipe_state.json')
    state = jload(state_p) if os.path.exists(state_p) else None
    if mode == 'post' and state is not None and os.environ.get('NP_RESUME') != '1': state = None
    if mode == 'pre': db = os.environ.get('NP_DB') or pick_db(base, ['3_2_place_iop.odb', '2_floorplan.odb'])
    else: db = os.environ.get('NP_DB') or pick_db(base, ['3_place.odb'])
    if mode == 'iter' and state is not None and not os.environ.get('NP_DB'):
        for c in (os.path.join(os.path.dirname(state_p), 'orig.odb'), db):
            if c and os.path.isfile(c) and sha_file(c) == state['orig_db_sha']: db = c; break
        else: raise SystemExit('netpipe: original placed DB of the state not found (set NP_DB)')
    if not db: raise SystemExit('netpipe: no %s DB in %s' % ('floorplan' if mode == 'pre' else 'placed', base))
    db_sha = sha_file(db)
    if state is not None and state['orig_db_sha'] != db_sha: raise SystemExit('netpipe: state belongs to another original DB')
    tool = os.path.join(out, 'tool'); os.makedirs(tool, exist_ok=True)
    for f in ('netpipe.py', 'netpipe.tcl', 'netpipe_report.tcl'): shutil.copyfile(os.path.join(HERE, f), os.path.join(tool, f))
    shutil.copyfile(os.path.join(DIEPLAN, 'autoclose.py'), os.path.join(tool, 'autoclose.py'))
    frame = pick_frame(os.environ.get('WP_TT_FRAME'))
    link_copy(db, os.path.join(out, 'orig.odb'))
    sdc = os.path.splitext(db)[0] + '.sdc'
    if os.path.isfile(sdc): link_copy(sdc, os.path.join(out, 'orig.sdc'))
    for f in ('netpipe.odb', 'nochange', 'layers.json', 'uncut_nets.txt', 'final.txt'):
        p = os.path.join(out, f)
        if os.path.lexists(p): os.unlink(p)
    layers_in = (state or {}).get('layers', []) if mode == 'iter' else []
    jdump(layers_in, os.path.join(out, 'layers_in.json'))
    if request: jdump(request, os.path.join(out, 'request.json'))
    import glob
    apins = lib_async_pins(sorted(glob.glob(os.path.join(kit, 'macros', '**', '*_tt.lib'), recursive=True)))
    jdump({k: sorted(v) for k, v in apins.items()}, os.path.join(out, 'async_pins.json'))
    os.environ['NP_ASYNC_PINS'] = os.path.join(out, 'async_pins.json')
    maxit = int(os.environ.get('NP_MAXITER') or (6 if mode != 'iter' else 1))
    cenv = dict(ODB='/out/orig.odb', OT_POSTPLACE_WORST='1', OT_TT_SETUP_RC='placement', NP_MODE=mode, NP_MAXITER=maxit,
                ACL_TARGET=target + guard, NP_TARGET_PS=target, ACL_NPATH=os.environ.get('NP_NPATH', '20000'),
                NP_ASYNC_PINS='/out/async_pins.json')
    for k in ('NP_WIN_PS', 'NP_LANE_MODE', 'NP_REACH_UM', 'NP_UNC_PS', 'NP_SETUP_PS', 'NP_CLK2Q_PS', 'NP_FLOP'):
        if os.environ.get(k): cenv[k] = os.environ[k]
    if request: cenv['NP_REQUEST'] = '/out/request.json'
    measured = None
    if mode == 'pre':
        cenv['OT_POSTPLACE_WORST'] = '0'; cenv['OT_CTS_MULTISCENE'] = '0'
    if mode == 'iter':
        if not os.environ.get('NP_REPORT'): raise SystemExit('netpipe: iter needs NP_REPORT')
        rdb = report_db(os.path.abspath(os.environ['NP_REPORT']))
        rc_kind = os.environ.get('NP_REPORT_RC') or ('grt' if os.path.basename(rdb).startswith('5_') else 'placement')
        compose_tcl(os.path.join(tool, 'run_rep.tcl'), frame, 'netpipe_report.tcl')
        renv = dict(ODB='/rep/' + os.path.basename(rdb), OT_POSTPLACE_WORST='0', OT_TT_SETUP_RC=rc_kind, OT_CTS_MULTISCENE='0',
                    ACL_TARGET=target + guard, ACL_NPATH=os.environ.get('NP_NPATH', '20000'))
        if docker(kit, out, 'run_rep.tcl', renv, 'report.log', repdir=os.path.dirname(rdb), name='np-rep'): return 1
        pairs = measured_pairs(jload(os.path.join(out, 'graph_rep.json')), jload(os.path.join(out, 'paths_rep.json')), target + guard)
        measured = frame_numbers(jload(os.path.join(out, 'paths_rep.json')), target)
        measured.update(db=rdb, db_sha=sha_file(rdb), rc=rc_kind, pairs=len(pairs))
        jdump(pairs, os.path.join(out, 'pairs.json'))
    compose_tcl(os.path.join(tool, 'run.tcl'), pre_frame(frame, tool) if mode == 'pre' else frame, 'netpipe.tcl')
    rc = docker(kit, out, 'run.tcl', cenv, 'loop.log')
    if rc: sys.stderr.write('netpipe: OpenROAD failed rc=%d (see %s/loop.log)\n' % (rc, out)); return 1
    return finish(kit, mode, out, typ, db, db_sha, target, guard, guard_src, state, layers_in, request, measured)

def pre_frame(frame, tool):
    """floorplan DB: same libraries / SDC, no parasitics estimate (nothing placed)"""
    t = open(frame).read()
    n = t.replace('\not_tt_est\n# r222', '\nif {$::env(NP_MODE) ne "pre"} { ot_tt_est }\n# r222', 1)
    if n == t:
        t = open(os.path.join(DIEPLAN, 'tt_setup_repair.tcl')).read(); n = t.replace('\not_tt_est\n# r222', '\nif {$::env(NP_MODE) ne "pre"} { ot_tt_est }\n# r222', 1)
    if n == t: raise SystemExit('netpipe: frame changed, cannot disable the estimate for pre mode')
    p = os.path.join(tool, 'frame_pre.tcl'); open(p, 'w').write(n); return p

def finish(kit, mode, out, typ, db, db_sha, target, guard, guard_src, state, layers_in, request, measured):
    P = lambda f: os.path.join(out, f)
    new = jload(P('layers.json')) if os.path.exists(P('layers.json')) else []
    layers = layers_in + new
    changed = bool(layers)
    if not changed:
        link_copy(db, P('netpipe.odb'))                      # byte unchanged
    elif not os.path.exists(P('netpipe.odb')): sys.stderr.write('netpipe: cuts accepted but no netpipe.odb\n'); return 1
    if os.path.exists(P('orig.sdc')): link_copy(P('orig.sdc'), P('netpipe.sdc'))
    g0 = jload(P('graph_0.json'))
    final_g, final_p, before_p = (open(P('final.txt')).read().split() if os.path.exists(P('final.txt')) else ['graph_0.json', 'paths_0.json', 'paths_0.json'])
    gN = jload(P(final_g)); pN = jload(P(final_p)); pB = jload(P(before_p))
    cert, lag, _ = lag_report(g0, gN, layers)
    jdump(cert, P('cert.json'))
    apins = env_async(); pclasses = {}
    never, clknets = protected_nets(g0, async_pins=apins, classes=pclasses)
    bad_clk = check_clocks(gN)
    bad_rst = self_check(gN, apins)
    if bad_rst: pclasses['violations'] = len(bad_rst)
    cut_clock = [c['net'] for l in layers for c in l['cuts'] if c['net'] in clknets]
    lj = lag_json(g0, lag, cert, layers, typ, db_sha); jdump(lj, P('netpipe_lag.json'), 1)
    if mode == 'iter' and os.path.exists(P('paths_solve.json')) and os.path.exists(P('layer_1.json')):
        # residue of the MEASURED failing paths that got no register in this pass (the placed frame does not see them)
        ps = jload(P('paths_solve.json')); l1 = jload(P('layer_1.json'))
        idx = set(l1.get('unresolved', ())) if new else range(len(ps['paths']))
        res = residue(jload(P('graph_m.json')), dict(ps, paths=[p for i, p in enumerate(ps['paths']) if i in idx]), target, layers)
    else:
        res = residue(gN, pN, target, layers)
    jdump(res, P('netpipe_residue.json'), 1)
    jdump(pending_json(layers, lj, typ), P('EQUIVALENCE_PENDING.json'), 1)
    jdump({'schema': 'netpipe.state.v1', 'type': typ, 'orig_db': db, 'orig_db_sha': db_sha, 'target_ps': target,
           'passes': (state or {}).get('passes', []) + [{'mode': mode, 'new_layers': len(new), 'measured': measured}],
           'layers': layers}, P('netpipe_state.json'))
    masters = Counter()
    for n in gN['nodes']:
        if n['name'].startswith('np_'): masters[n['master']] += 1
    area = {}
    if os.path.exists(P('area.json')): area = jload(P('area.json'))
    rep = {'schema': 'netpipe.report.v1', 'type': typ, 'mode': mode, 'kit': kit, 'db_in': db, 'db_sha_in': db_sha,
           'db_out_sha': sha_file(P('netpipe.odb')), 'changed': changed, 'target_ps': target, 'guard_ps': guard, 'guard_source': guard_src,
           'frame': ('pre-place Manhattan model, reach %s um' % os.environ.get('NP_REACH_UM', REACH_UM)) if mode == 'pre' else 'post-place TT, ideal clocks (3_place.sdc), placement RC',
           'before': frame_numbers(pB, target), 'after': frame_numbers(pN, target), 'measured_report': measured,
           'layers': len(layers), 'new_layers': len(new), 'flops_added': sum(c['stages'] for l in layers for c in l['cuts']),
           'cells_added': sum(masters.values()), 'masters': dict(masters), 'area': area, 'cert': cert,
           'clock_check': {'bad_flops': len(bad_clk), 'examples': bad_clk[:5], 'cut_clock_nets': cut_clock},
           'protected_classes': pclasses, 'reset_check': {'bad': len(bad_rst), 'examples': bad_rst[:5]},
           'residue': dict(Counter(e['class'] for e in res['entries'])),
           'residue_paths': {c: sum(e['bits'] for e in res['entries'] if e['class'] == c) for c in {e['class'] for e in res['entries']}},
           'clocks_without_prects_latency': frame_artefacts(g0, pB)[1] if mode == 'post' else [],
           'refused_by_class': {str(l['layer']): l.get('skipped_by_class', {}) for l in layers[len(layers_in):]}}
    jdump(rep, P('netpipe_report.json'), 1)
    if request: jdump(cut_response(request, new, res), P('cut_response.json'), 1)
    print(json.dumps({k: rep[k] for k in ('type', 'mode', 'changed', 'flops_added', 'before', 'after', 'residue')} | {'cert': cert['verdict'], 'bad_clk': len(bad_clk)}))
    if cut_clock or bad_clk or bad_rst:                          # tool error: no netpipe.odb is left behind
        sys.stderr.write('netpipe: SELF-CHECK FAILED (%d flops badly clocked, %d clock nets cut, %d flops on reset / clock pins); no netpipe.odb\n'
                         % (len(bad_clk), len(cut_clock), len(bad_rst)))
        os.replace(P('netpipe.odb'), P('netpipe.REJECTED.odb')); return 1
    if mode == 'iter' and not new: return 3 if (measured and measured['pairs']) else 0   # no new cut: the iteration ends here
    return 3 if res['entries'] else 0

def apply_cmd(request_p, out):
    req = jload(request_p); k = req.get('kit', {}); kit = k.get('dir')
    if not kit or not os.path.isdir(kit): raise SystemExit('netpipe apply: kit dir %s not on this host' % kit)
    os.environ['NP_REQUEST'] = os.path.abspath(request_p)
    mode = 'post'
    if k.get('stage') in ('cts', 'grt', 'route') and k.get('db'): mode = 'iter'; os.environ['NP_REPORT'] = k['db']
    rc = run(kit, mode, out)
    if rc in (0, 3):
        resp = jload(os.path.join(out, 'cut_response.json'))
        return 3 if any(r['status'] == 'REFUSED' for r in resp['results']) else 0
    return rc

# ------------------------------------------------------------------ in-container sub-commands
def c_solve(A):
    g = jload(A.graph); pj = jload(A.paths)
    layers = jload(A.layers)
    req = jload(os.environ['NP_REQUEST']) if os.environ.get('NP_REQUEST') else None
    layer, eco = solve_layer(g, pj, ac_state(layers), len(layers) + 1, request=req)
    jdump(layer, A.out)
    print('NETPIPE solve layer %d: %d cut nets, %d dropped, skipped %s, loop_bound %d' % (layer['layer'], len(layer['cuts']), len(layer['dropped']), layer['skipped_by_class'], len(layer['loop_bound'])))
    return 0

def main(argv=None):
    ap = argparse.ArgumentParser(prog='netpipe'); sp = ap.add_subparsers(dest='cmd', required=True)
    r = sp.add_parser('run'); r.add_argument('kit'); r.add_argument('mode', choices=['pre', 'post', 'iter']); r.add_argument('out')
    a = sp.add_parser('apply'); a.add_argument('--request', required=True); a.add_argument('--out', required=True)
    s = sp.add_parser('solve'); s.add_argument('graph'); s.add_argument('paths'); s.add_argument('layers'); s.add_argument('--out', required=True)
    c = sp.add_parser('commit'); c.add_argument('layers'); c.add_argument('layer')
    tk = sp.add_parser('take'); tk.add_argument('layers'); tk.add_argument('i', type=int); tk.add_argument('--out', required=True)
    bt = sp.add_parser('better'); bt.add_argument('a'); bt.add_argument('b')
    p = sp.add_parser('pairs'); p.add_argument('graph'); p.add_argument('pairs'); p.add_argument('--out', required=True)
    sc = sp.add_parser('scale'); sc.add_argument('graph'); sc.add_argument('paths'); sc.add_argument('pairs'); sc.add_argument('--out', required=True)
    pp = sp.add_parser('prepaths'); pp.add_argument('graph'); pp.add_argument('--out', required=True)
    A = ap.parse_args(argv)
    if A.cmd == 'run': return run(A.kit, A.mode, A.out)
    if A.cmd == 'apply': return apply_cmd(A.request, A.out)
    if A.cmd == 'solve': return c_solve(A)
    if A.cmd == 'commit':
        l = jload(A.layers) if os.path.exists(A.layers) else []
        l.append(jload(A.layer)); jdump(l, A.layers); return 0
    if A.cmd == 'take': jdump(jload(A.layers)[A.i], A.out); return 0
    if A.cmd == 'better': return 0 if better(jload(A.a), jload(A.b), float(os.environ.get('ACL_TARGET', -42))) else 1
    tgt = float(os.environ.get('ACL_TARGET', -42))
    if A.cmd == 'pairs':
        args, miss = report_args(jload(A.graph), jload(A.pairs))
        with open(A.out, 'w') as f: f.write('\n'.join(args) + '\n')
        print('NETPIPE pairs: %d matched by name, %d unmatched' % (len(args), len(miss))); return 0
    if A.cmd == 'scale':
        pj = scale_paths(jload(A.graph), jload(A.paths), jload(A.pairs), tgt)
        jdump(pj, A.out); print('NETPIPE scale: %d of %d measured pairs re-timed in the placed frame' % (pj['matched'], pj['wanted'])); return 0
    if A.cmd == 'prepaths':
        pj = pre_paths(jload(A.graph), float(os.environ.get('NP_REACH_UM') or REACH_UM))
        jdump(pj, A.out); print('NETPIPE prepaths: %d over-reach fixed-object paths' % len(pj['paths'])); return 0

if __name__ == '__main__':
    sys.exit(main())
