#!/usr/bin/env python3
"""AUTOCLOSE: add-only retiming (cut-set pipelining) after placement. Pure-python core.

Subcommands: solve, apply-graph, merge, pad, cert, classify.   (stdlib; numpy/scipy optional for max-flow)

JSON formats (SPEC.md plus the design-review corrections; FORMATS.md on epyc9 is the same text)
graph.json[.gz]: {"nodes":[{"id","name","kind":comb|seq|macro|icg|in|out|tie|latch,"master","x","y",
                   optional "clk":domain,"neg":1,"clkfree":1}],
                  "nets":[{"id","name","drv":[node,pin],"sinks":[[node,pin,role]],
                   optional "drivers":[[node,pin]..] (extra drivers) / "inout":1  -> all nodes of net rigid,
                   optional "clk_free":1}]}      role = data|clk|areset|static
paths.json: {"period_ps","target_ps","paths":[{"slack","start","end","launch_clk","capture_clk",
             "points":[{"node","net","arr","x","y"}]}]}   arr = arrival at that node's output pin (ps, from launch edge);
             last point = endpoint node, net -1, arr = arrival at its input pin.
eco.json: {"iter","cuts":[{"net","name","drv","t_sinks":[[node,pin]],"x","y","clk_like":node|null,
             "clk_net":net|null (UNGATED clock net the new flop must use),"clk_icg":icg node|null,
             "stages":int (optional, default 1; pad only)}],
           "lag":{bundle:int},"core_port_lag":{piece:int},"loop_bound":[{...,"witness":[names]}],
           "deferred":[...],"skipped":[{"path","start","end","slack","class","reason"}],
           "assumptions":[...],"opts":{...},"stats":{flops_added,nets_cut,paths_cut,max_flow,domains,...}}
           names of inserted flops: acl_<iter>_<n> (stage s>=1: acl_<iter>_<n>_<s>); an inverter after the flop,
           if the kit needs one, is named acl_<iter>_<n>_inv (counts as part of the same non-inverting register).
state.json: {"iter":int,"lag":{bundle:int},"core_port_lag":{},"inserts":[{"iter","name","net","net_name","drv",
             "x","y","n_sinks","stages"}],"opts":{...},"iters":[stats...]}
classes.tsv: idx start end slack class, then SUMMARY<TAB>class<TAB>count<TAB>worst<TAB>tns lines.
"""
import argparse, copy, gzip, json, os, re, sys, time
from array import array
from collections import Counter

NO_CUT = set()         # net names the apply side could not take a register on (solve --no-cut-nets FILE): rigid like the P2 nets
INF = 10 ** 8          # finite INF; every flow < INF is checked
ACL = 'acl_'

def load_json(p):
    op = gzip.open if str(p).endswith('.gz') else open
    with op(p, 'rt') as f:
        return json.load(f)

def dump_json(o, p):
    op = gzip.open if str(p).endswith('.gz') else open
    with op(p, 'wt') as f:
        json.dump(o, f)

DEF_OPTS = dict(port_in='skip', clk_latency='skip', reset_free=False, static_re=None, elastic_re=None, bundle_re=None, bundles=None,
                async_re=None, recovery='skip', latch='skip', latch_frac=0.5, arc_wire=False,
                lane_keys=None, lane_groups=None, static_set=None)

def mkopts(**kw):
    o = dict(DEF_OPTS); o.update({k: v for k, v in kw.items() if k in DEF_OPTS and v is not None}); return o

def port_bundle(nm, o):
    bm = o.get('bundles')
    if bm:
        if nm in bm and isinstance(bm[nm], str): return bm[nm]
        for b, l in bm.items():
            if isinstance(l, list) and nm in l: return b
    if o.get('bundle_re'):
        m = re.search(o['bundle_re'], nm)
        if m: return m.group(1) if m.groups() else m.group(0)
        return nm
    return re.sub(r'\[\d+\]$', '', nm)

def clock_family(names, periods=None):
    """{domain: family}: the per-tap clocks '<base>_t<N>' of one root clock are one domain when <base> is a domain too (or has a
    period) and the periods agree.  SIGN-S81 12-08 (leaf t10): each tap counted as its own domain, so comb edges between taps became
    rigid ties whose set depended on the order the domains propagated in: iteration 2/3 cut where the certificate (iteration-0 model)
    held a tie -> 'FAIL inconsistent lag'."""
    per = periods or {}
    known = {n for n in names if n} | set(per)
    out = {}
    for n in names:
        m = re.match(r'(.+)_t\d+$', n or '')
        base = m.group(1) if m else None
        same = base in known and per.get(n, per.get(base)) == per.get(base, per.get(n))
        out[n] = base if same else n
    return out


# ------------------------------------------------------------------ model
def build_model(g, o):
    nodes = g['nodes']; nets = g['nets']; N0 = len(nodes)
    idx = {n['id']: i for i, n in enumerate(nodes)}
    kind = [n.get('kind', 'comb') for n in nodes]
    name = [n.get('name', '') for n in nodes]
    fam = clock_family([n.get('clk') for n in nodes], o.get('domain_period'))
    dom = [fam.get(n.get('clk')) for n in nodes]
    latch = [n.get('kind') == 'latch' or bool(n.get('neg')) or bool(re.search(r'DLL|DHL', n.get('master', '') or ''))
             for n in nodes]
    sre = re.compile(o['static_re']) if o.get('static_re') else None
    ere = re.compile(o['elastic_re']) if o.get('elastic_re') else None
    lkeys = set(o.get('lane_keys') or ())
    are = re.compile(o['async_re']) if o.get('async_re') else None
    sset = set(o.get('static_set') or ())       # net names that are not data edges at all (clock / reset distribution): never retimed
    piece = {}
    def mk(i, pin):
        if kind[i] == 'macro' and ((ere is not None and ere.search(name[i])) or
                                   (lkeys and name[i] + '/' + re.sub(r'\[\d+\]$', '', pin) in lkeys)):
            key = (i, re.sub(r'\[\d+\]$', '', pin))
            p = piece.get(key)
            if p is None:
                p = len(kind); piece[key] = p; kind.append('macro'); name.append(name[i] + '/' + key[1])
                dom.append(None); latch.append(False)
            return p
        return i
    ties = []; nsrc = []; ns = [0]; ev = array('i'); esk = array('i'); esn = array('i'); erole = bytearray()
    netid = []; nclk = {}; domains = set(d for d in dom if d); static_nets = 0
    for j, net in enumerate(nets):
        netid.append(net['id'])
        for s in net['sinks']:
            if s[2] == 'clk': nclk[idx[s[0]]] = j
        d = net.get('drv')
        extra = net.get('drivers') or []
        if not d or kind[idx[d[0]]] == 'tie' or (sre and sre.search(net.get('name', ''))) or (sset and net.get('name') in sset) or (are and are.search(net.get('name', ''))):
            nsrc.append(-1); ns.append(len(ev)); static_nets += 1; continue
        u0 = idx[d[0]]
        if extra or net.get('inout') or net.get('multi'):
            allm = [u0] + [idx[x[0]] for x in extra] + [idx[s[0]] for s in net['sinks'] if s[2] != 'clk']
            for a in allm[1:]: ties.append((allm[0], a))
            nsrc.append(-1); ns.append(len(ev)); continue
        u = mk(u0, d[1]); src_used = False
        for k, (sn, pin, role) in enumerate(net['sinks']):
            si = idx[sn]
            if role == 'clk':
                if kind[u0] == 'icg': ties.append((u0, si))
                continue
            if role == 'static': continue
            if role == 'areset' and o.get('reset_free'): continue
            ev.append(mk(si, pin)); esk.append(k); esn.append(si); erole.append(1 if role == 'areset' else 0)
        nsrc.append(u); ns.append(len(ev))
    pin_nodes = set(); dper = o.get('domain_period') or {}
    if len(domains) >= 2:   # propagate domains forward through comb nodes, merge nodes across domain boundaries
        fwd = {}
        for j in range(len(nsrc)):
            u = nsrc[j]
            if 0 <= u < N0:
                for e in range(ns[j], ns[j + 1]):
                    if ev[e] < N0: fwd.setdefault(u, []).append(ev[e])
        pd = list(dom[:N0]); q = [i for i in range(N0) if pd[i]]
        while q:
            v = q.pop()
            for w in fwd.get(v, ()):
                if pd[w] is None and kind[w] == 'comb': pd[w] = pd[v]; q.append(w)
        for j in range(len(nsrc)):
            u = nsrc[j]
            if 0 <= u < N0:
                for e in range(ns[j], ns[j + 1]):
                    v = ev[e]
                    if v < N0 and pd[u] and pd[v] and pd[u] != pd[v]:
                        ties.append((u, v))
                        pa, pb = dper.get(pd[u]), dper.get(pd[v])      # P8: crossing between domains of different period -> pinned to r=0
                        if pa is not None and pb is not None and pa != pb: pin_nodes.add(u); pin_nodes.add(v)
    pk = {name[p]: p for p in piece.values()}
    for grp in (o.get('lane_groups') or ()):          # lanes of one latency group: boundary pieces share one lag
        ps = [pk[k] for k in grp if k in pk]
        for a in ps[1:]: ties.append((ps[0], a))
    for i in range(N0):                                  # P1: gated/derived clocks: a seq node is rigid with the instance rooting its clock cone
        cr = nodes[i].get('clk_root')
        if cr is not None and kind[i] in ('seq', 'latch') and cr in idx and kind[idx[cr]] not in ('in', 'inout'):
            ties.append((i, idx[cr]))
    first = {}; nbund = {}
    for i in range(N0):
        if kind[i] in ('in', 'out'):
            b = port_bundle(name[i], o); nbund[i] = b
            f = first.setdefault((kind[i], b), i)
            if f != i: ties.append((f, i))
    return dict(g=g, N=len(kind), N0=N0, kind=kind, name=name, latch=latch, dom=dom, domains=domains, nsrc=nsrc, ns=ns,
                ev=ev, esk=esk, esn=esn, erole=erole, netid=netid, idx=idx, ties=ties, nclk=nclk, nbund=nbund,
                first=first, piece=piece, pin_nodes=pin_nodes, clkinv=[bool(n.get('clk_inv')) for n in nodes] + [False] * (len(kind) - N0), netpos={n: j for j, n in enumerate(netid)}, static_nets=static_nets)

def csr(n, us, vs):
    cnt = [0] * (n + 1)
    for u in us: cnt[u + 1] += 1
    for i in range(n): cnt[i + 1] += cnt[i]
    pos = cnt[:]
    adj = [0] * len(us)
    for u, v in zip(us, vs):
        adj[pos[u]] = v; pos[u] += 1
    return cnt, adj

def tarjan(N, start, adj, active):
    idx = [0] * N; low = [0] * N; comp = [-1] * N; onstk = bytearray(N); ptr = start[:-1]
    counter = 1; nc = 0; stack = []
    for r in active:
        if idx[r]: continue
        call = [r]; idx[r] = low[r] = counter; counter += 1; stack.append(r); onstk[r] = 1
        while call:
            v = call[-1]; p = ptr[v]
            if p < start[v + 1]:
                ptr[v] = p + 1; w = adj[p]
                if not idx[w]:
                    idx[w] = low[w] = counter; counter += 1; stack.append(w); onstk[w] = 1; call.append(w)
                elif onstk[w] and idx[w] < low[v]:
                    low[v] = idx[w]
            else:
                call.pop()
                if call and low[v] < low[call[-1]]: low[call[-1]] = low[v]
                if low[v] == idx[v]:
                    while True:
                        w = stack.pop(); onstk[w] = 0; comp[w] = nc
                        if w == v: break
                    nc += 1
    return comp, nc

def condense(M):
    N = M['N']; par = list(range(N))
    def find(x):
        r = x
        while par[r] != r: r = par[r]
        while par[x] != r: par[x], x = r, par[x]
        return r
    for a, b in M['ties']:
        ra, rb = find(a), find(b)
        if ra != rb: par[rb] = ra
    rep = [find(i) for i in range(N)]
    nsrc, ns, ev = M['nsrc'], M['ns'], M['ev']
    us = []; vs = []
    for j in range(len(nsrc)):
        u = nsrc[j]
        if u < 0: continue
        ru = rep[u]
        for e in range(ns[j], ns[j + 1]):
            rv = rep[ev[e]]
            if rv != ru: us.append(ru); vs.append(rv)
    st, adj = csr(N, us, vs)
    comp, nc = tarjan(N, st, adj, [i for i in range(N) if rep[i] == i])
    ccomp = [comp[rep[i]] for i in range(N)]
    cus = []; cvs = []
    for j in range(len(nsrc)):
        u = nsrc[j]
        if u < 0: continue
        cu = ccomp[u]
        for e in range(ns[j], ns[j + 1]):
            cv = ccomp[ev[e]]
            if cv != cu: cus.append(cu); cvs.append(cv)
    fs, fa = csr(nc, cus, cvs); rs, ra = csr(nc, cvs, cus)
    return dict(ccomp=ccomp, nc=nc, fs=fs, fa=fa, rs=rs, ra=ra, rep=rep)

def closure(start, adj, seed, mark):
    if mark[seed]: return
    mark[seed] = 1; st = [seed]
    while st:
        v = st.pop()
        for p in range(start[v], start[v + 1]):
            w = adj[p]
            if not mark[w]: mark[w] = 1; st.append(w)

# ------------------------------------------------------------------ max flow
def dinic(n, s, t, fu, fv, fc):
    m = len(fu); head = [-1] * n; nxt = [0] * (2 * m); to = [0] * (2 * m); cap = [0] * (2 * m)
    for i in range(m):
        u = fu[i]; v = fv[i]; a = 2 * i
        to[a] = v; cap[a] = fc[i]; nxt[a] = head[u]; head[u] = a
        b = a + 1; to[b] = u; nxt[b] = head[v]; head[v] = b
    flow = 0
    while True:
        dist = [-1] * n; dist[t] = 0; q = [t]; qi = 0; ds = -1
        while qi < len(q):
            v = q[qi]; qi += 1; dv = dist[v]
            if ds >= 0 and dv >= ds: break
            e = head[v]
            while e != -1:
                w = to[e]
                if dist[w] < 0 and cap[e ^ 1] > 0:
                    dist[w] = dv + 1; q.append(w)
                    if w == s: ds = dv + 1
                e = nxt[e]
        if dist[s] < 0:
            mask = bytearray(n)
            for i in range(n):
                if dist[i] >= 0: mask[i] = 1
            return flow, mask
        it = head[:]; stack = []; v = s
        while True:
            if v == t:
                b = min(cap[e] for e in stack)
                for e in stack: cap[e] -= b; cap[e ^ 1] += b
                flow += b
                k = next(i for i, e in enumerate(stack) if cap[e] == 0)
                del stack[k:]; v = s if k == 0 else to[stack[k - 1]]
                continue
            e = it[v]; dv = dist[v]
            while e != -1 and not (cap[e] > 0 and dist[to[e]] == dv - 1): e = nxt[e]
            it[v] = e
            if e != -1:
                stack.append(e); v = to[e]
            else:
                if v == s: break
                dist[v] = -3
                e2 = stack.pop(); v = to[e2 ^ 1]; it[v] = nxt[it[v]]

def have_scipy():
    try:
        import numpy, scipy.sparse.csgraph  # noqa
        return True
    except Exception:
        return False

def maxflow(n, s, t, fu, fv, fc, use_scipy=None):
    """returns (flow value, bytearray mask of nodes that can still reach t in the residual graph = minimal T side)"""
    if use_scipy is None: use_scipy = have_scipy()
    if use_scipy and have_scipy() and len(fu):
        import numpy as np
        from scipy.sparse import csr_matrix
        from scipy.sparse.csgraph import maximum_flow, breadth_first_order
        m = csr_matrix((np.array(fc, dtype=np.int32), (np.array(fu), np.array(fv))), shape=(n, n)); m.sum_duplicates()
        res = maximum_flow(m, s, t, method='dinic')
        fl = res.flow if hasattr(res, 'flow') else res.residual
        R = (m - fl).tocsr(); R.data[R.data < 0] = 0; R.eliminate_zeros()
        order = breadth_first_order(R.T.tocsr(), t, directed=True, return_predecessors=False)
        mask = bytearray(n)
        for i in order: mask[int(i)] = 1
        return int(res.flow_value), mask
    return dinic(n, s, t, fu, fv, fc)

# ------------------------------------------------------------------ windows
def compute_window(path, Pp, clk2q, min_gain, win_ps=None, margin=0.0):
    """returns (i0,i1,None) or (None,None,class). nets i0..i1 = indices of path points whose output net may take the flop"""
    pts = path['points']; m = len(pts) - 1
    if m < 1: return None, None, 'ARC-BOUND'
    arr = [p['arr'] for p in pts]; B1 = arr[m] + path['slack'] - margin; B2 = Pp - clk2q   # margin: guard band (Pp is already reduced by it)
    feas = [i for i in range(m) if arr[i] <= B1 and arr[m] - arr[i] <= B2]
    if feas:
        if win_ps:
            ts = (arr[feas[0]] + arr[feas[-1]]) / 2.0
            f2 = [i for i in feas if abs(arr[i] - ts) <= win_ps]
            feas = f2 or [min(feas, key=lambda i: abs(arr[i] - ts))]
        return feas[0], feas[-1], None
    cand = [i for i in range(m) if arr[i] <= B1 and arr[i] - clk2q >= min_gain]
    if not cand: return None, None, 'ARC-BOUND'
    h = max(cand); return h, h, None

def ungated_clknet(M, node_i):
    j = M['nclk'].get(node_i)
    nets = M['g']['nets']
    for _ in range(8):
        if j is None: return None
        d = nets[j].get('drv')
        if d and M['kind'][M['idx'][d[0]]] == 'icg':
            j = M['nclk'].get(M['idx'][d[0]]); continue
        return nets[j]['id']
    return None

# ------------------------------------------------------------------ names / structural walks
def stem(nm):
    s = re.sub(r'\$_[A-Za-z0-9_]*$', '', nm or '')
    return re.sub(r'(\\?\[\d+\\?\])+$', '', s)

def stem2(nm): return re.sub(r'\d+', '#', stem(nm))

def pinbase(p): return re.sub(r'\[\d+\]$', '', p or '')

def _data_in(M):
    d = M.get('_din')
    if d is None:
        d = M['_din'] = {}; nets = M['g']['nets']; ns, esn, esk, erole = M['ns'], M['esn'], M['esk'], M['erole']
        for j in range(len(M['nsrc'])):
            if M['nsrc'][j] < 0: continue
            for e in range(ns[j], ns[j + 1]):
                if erole[e] == 0: d.setdefault(esn[e], []).append((j, nets[j]['sinks'][esk[e]][1]))
    return d

def _data_out(M):
    d = M.get('_dout')
    if d is None:
        d = M['_dout'] = {}; nets = M['g']['nets']
        for j in range(len(M['nsrc'])):
            if M['nsrc'][j] >= 0 and nets[j].get('drv'): d.setdefault(M['idx'][nets[j]['drv'][0]], []).append(j)
    return d

def _walk_back(M, L, maxn=64):
    """from node L back through single-fan-in comb nodes and station flops; returns ((node, drv pin)|None, [stations upstream of L, nearest first])"""
    din = _data_in(M); nets = M['g']['nets']; kind = M['kind']; idx = M['idx']; st = []; seen = {L}; cur = L
    for _ in range(maxn):
        ins = din.get(cur, [])
        if len(ins) != 1: return None, st
        d = nets[ins[0][0]]['drv']; dn = idx[d[0]]
        if kind[dn] in ('macro', 'in'): return (dn, d[1]), st
        if dn in seen: return None, st
        seen.add(dn)
        if kind[dn] in ('seq', 'latch'): st.append(dn)
        elif kind[dn] != 'comb': return None, st
        cur = dn
    return None, st

def _walk_fwd(M, E, pin=None, maxn=64):
    """from capture node E forward through single-fanout station flops / buffers; returns ((node, sink pin)|None, [stations incl. E])"""
    kind = M['kind']; nets = M['g']['nets']; idx = M['idx']; din = _data_in(M); dout = _data_out(M)
    if kind[E] in ('macro', 'out'): return (E, pin), []
    st = [E] if kind[E] in ('seq', 'latch') else []; cur = E; seen = {E}
    for _ in range(maxn):
        outs = dout.get(cur, [])
        if len(outs) != 1: return None, st
        sk = [s for s in nets[outs[0]]['sinks'] if s[2] == 'data']
        if len(sk) != 1: return None, st
        sn = idx[sk[0][0]]
        if kind[sn] in ('macro', 'out'): return (sn, sk[0][1]), st
        if sn in seen: return None, st
        seen.add(sn)
        if kind[sn] in ('seq', 'latch'): st.append(sn)
        elif kind[sn] == 'comb':
            if len(din.get(sn, [])) != 1: return None, st
        else: return None, st
        cur = sn
    return None, st

def _end(M, n, pin, o=None):
    """(inst, bus, key) of a macro pin bundle / top port bundle"""
    nm = M['name'][n]
    if M['kind'][n] in ('in', 'out'):
        b = M['nbund'].get(n) or port_bundle(nm, o or {})
        return dict(inst='<port>', bus=b), b
    b = pinbase(pin)
    return dict(inst=nm, bus=b), nm + '/' + b

def hop_info(M, pj, pi, o=None):
    p = pj['paths'][pi]; pts = p['points']; idx = M['idx']; kind = M['kind']; nets = M['g']['nets']; nm = M['name']
    L = idx[pts[0]['node']]; E = idx[pts[-1]['node']]
    j0 = M['netpos'].get(pts[0]['net']); srcpin = nets[j0]['drv'][1] if j0 is not None and nets[j0].get('drv') else ''
    jl = M['netpos'].get(pts[-2]['net']) if len(pts) > 1 else None
    dstpin = next((s[1] for s in nets[jl]['sinks'] if idx[s[0]] == E), '') if jl is not None else ''
    if kind[L] in ('macro', 'in'): cs = (L, srcpin); up = []
    else: cs, up = _walk_back(M, L)
    if kind[E] in ('macro', 'out'): cd = (E, dstpin); dn = []
    else: cd, dn = _walk_fwd(M, E)
    chain = list(reversed(up)) + ([L] if kind[L] in ('seq', 'latch') else [])
    for x in dn:
        if x not in chain: chain.append(x)
    if kind[L] in ('macro', 'in'): s_end = _end(M, L, srcpin, o)[0]; skey = _end(M, L, srcpin, o)[1]
    else: s_end = dict(inst=stem(nm[L]), bus='Q'); skey = stem(nm[L])
    if kind[E] in ('macro', 'out'): d_end = _end(M, E, dstpin, o)[0]; dkey = _end(M, E, dstpin, o)[1]
    else: d_end = dict(inst=stem(nm[E]), bus='D'); dkey = stem(nm[E])
    cse = _end(M, cs[0], cs[1], o) if cs else (None, None); cde = _end(M, cd[0], cd[1], o) if cd else (None, None)
    return dict(src=s_end, dst=d_end, src_key=skey, dst_key=dkey, chain_src=cse[0], chain_dst=cde[0], chain_src_key=cse[1],
                chain_dst_key=cde[1], stations=[stem(nm[x]) for x in chain], hop=len(up) if kind[L] not in ('macro', 'in') else 0,
                src_core=(cs[0] if cs and kind[cs[0]] == 'macro' else None), dst_core=(cd[0] if cd and kind[cd[0]] == 'macro' else None))

def lane_requests(M, pj, status, Pp, clk2q, o=None):
    B2 = Pp - clk2q; groups = {}; kind = M['kind']; idx = M['idx']
    for pi, cls in status.items():
        if cls.startswith('LATCH'): continue
        p = pj['paths'][pi]; L = idx[p['points'][0]['node']]; E = idx[p['points'][-1]['node']]
        if not (cls == 'LOOP-VIA-CORE' or kind[L] in ('macro', 'in') or kind[E] in ('macro', 'out')): continue
        h = hop_info(M, pj, pi, o); key = (h['src_key'], h['dst_key'], h['hop'], h['chain_src_key'], h['chain_dst_key'])
        r = groups.get(key)
        d = p['points'][-1]['arr']
        if r is None:
            r = groups[key] = dict(src=h['src'], dst=h['dst'], src_key=h['src_key'], dst_key=h['dst_key'], chain_src=h['chain_src'],
                                   chain_dst=h['chain_dst'], chain_src_key=h['chain_src_key'], chain_dst_key=h['chain_dst_key'], hop=h['hop'],
                                   station_flops=dict(Counter(h['stations'])), n_station_flops=len(h['stations']), bits=0,
                                   worst_slack=p['slack'], path_delay_ps=d, classes={}, paths=[])
        r['bits'] += 1; r['worst_slack'] = min(r['worst_slack'], p['slack']); r['path_delay_ps'] = max(r['path_delay_ps'], d)
        r['classes'][cls] = r['classes'].get(cls, 0) + 1; r['paths'].append(pi)
    out = []
    for r in groups.values():
        r['stages_needed'] = max(1, int(-(-r['path_delay_ps'] // B2)) - 1) if B2 > 0 else 1
        out.append(r)
    out.sort(key=lambda r: r['worst_slack'])
    return out

def port_decomp(p, Pp, ideal=False, margin=0.0):
    """judge a port-start path by data delay relative to its launch clock, never by absolute arrival.
    cls: PORT-IN (cuttable; shift = launch latency to subtract), PORT-IN-BUDGET (in_delay alone exceeds the budget),
    CLK-LATENCY (would pass with capture_clk == launch_clk: the miss is a clock-latency difference of this frame).
    The dump gives launch_clk 0 for port starts when the clocks are ideal: then the latency is unknown (inferred=True)."""
    pts = p['points']; arr0 = pts[0]['arr']; launch = p.get('launch_clk') or 0.0; cap = p.get('capture_clk') or 0.0
    indel = p.get('in_delay'); d = dict(launch_clk=launch, capture_clk=cap, skew_ps=cap - launch, inferred=False, shift=0.0)
    if indel is None and launch: indel = arr0 - launch
    if launch or cap:
        if p['slack'] - cap + launch >= margin:
            d.update(cls='CLK-LATENCY', in_delay_ps=indel, frame_artefact_suspect=bool(ideal)); return d
    if indel is None:
        d['inferred'] = True
        if arr0 > Pp:       # an input delay above the period is not plausible: the excess is clock latency of this frame
            d.update(cls='CLK-LATENCY', in_delay_ps=None, latency_est_ps=arr0 - Pp, frame_artefact_suspect=True); return d
        indel = arr0
    d['in_delay_ps'] = indel
    if indel > Pp: d['cls'] = 'PORT-IN-BUDGET'
    else: d['cls'] = 'PORT-IN'; d['shift'] = launch
    return d

def arc_split(p, nodes, idx):
    """over-budget arc of a path that has no feasible window: ('wire', k, delay, node) when it is the last (pure net) arc, else ('cell', k, delay, node)"""
    pts = p['points']; m = len(pts) - 1; arr = [q['arr'] for q in pts]
    arcs = [(arr[0], 0, 'cell')] + [(arr[k] - arr[k - 1], k, 'cell') for k in range(1, m)] + [(arr[m] - arr[m - 1], m, 'wire')]
    d, k, t = max(arcs, key=lambda a: (a[0], a[1]))
    return t, k, d, idx[pts[min(k, m - 1) if t == 'wire' else k]['node']]

def parse_lanes(lanes):
    if lanes is None: return []
    if isinstance(lanes, dict): lanes = lanes.get('lanes', [])
    out = []
    for l in lanes:
        if isinstance(l, str):
            inst, _, bus = l.rpartition('/'); out.append(dict(inst_re=re.escape(inst), bus=bus, dir=None, group=None))
        else: out.append(dict(inst_re=l.get('inst_re') or l.get('inst'), bus=l['bus'], dir=l.get('dir'), group=l.get('group')))
    return out

def lane_match(spec, inst, bus):
    return [l for l in spec if l['bus'] == bus and (l['inst_re'] == inst or re.fullmatch(l['inst_re'], inst))]

def forbidden_nets(M, latch_cut):
    """P2: nets that must not take a register because of falling-phase elements (latch / neg-edge flop / clk_inv).
    latch_cut=False: any net whose launch cone starts at, or whose capture side ends at, a falling-phase element.
    latch_cut=True: only nets that feed a falling-phase element (latch/neg -> posedge nets stay cuttable)."""
    kind = M['kind']; N0 = M['N0']; nets = M['g']['nets']; idx = M['idx']
    nocut = {j for j, net in enumerate(nets) if NO_CUT and net.get('name') in NO_CUT and M['nsrc'][j] >= 0}
    neg = [bool(M['latch'][i] or M['clkinv'][i]) for i in range(N0)]
    if not any(neg): return nocut
    din = _data_in(M); dout = _data_out(M); ln = set(); cn = set(); q = [i for i in range(N0) if neg[i]]
    st = list(q)
    while st:
        v = st.pop()
        for j in dout.get(v, ()):
            for sk in nets[j]['sinks']:
                if sk[2] not in ('data', 'areset'): continue
                w = idx[sk[0]]
                if kind[w] == 'comb' and w not in ln: ln.add(w); st.append(w)
    st = list(q)
    while st:
        v = st.pop()
        for (j, pin) in din.get(v, ()):
            d = idx[nets[j]['drv'][0]]
            if kind[d] == 'comb' and d not in cn: cn.add(d); st.append(d)
    fb = set()
    for j, net in enumerate(nets):
        if M['nsrc'][j] < 0: continue
        d = idx[net['drv'][0]]
        lneg = neg[d] or (kind[d] == 'comb' and d in ln)
        cneg = False
        for sk in net['sinks']:
            if sk[2] in ('data', 'areset'):
                w = idx[sk[0]]
                if neg[w] or (kind[w] == 'comb' and w in cn): cneg = True; break
        if cneg or (lneg and not latch_cut): fb.add(j)
    return fb | nocut

def _check_layer(C, T, baseA):
    """P7: a unit layer must be forward-closed (no T->S data edge) and must not contain S-pinned components"""
    fs, fa = C['fs'], C['fa']
    for c in range(C['nc']):
        if not T[c]: continue
        if baseA[c]: raise RuntimeError('layer contains a pinned (input/budget/domain) component')
        for p in range(fs[c], fs[c + 1]):
            if not T[fa[p]]: raise RuntimeError('layer is not forward-closed (T->S connection)')

# ------------------------------------------------------------------ solve
def _flow_cut(M, C, baseA, seeds, price, blocked_out, use_scipy):
    nc = C['nc']; ccomp = C['ccomp']; nsrc, ns, ev = M['nsrc'], M['ns'], M['ev']; fbd = blocked_out.get('fbd') or ()
    markA = bytearray(baseA); markT = bytearray(nc)
    for a, b in seeds:
        closure(C['rs'], C['ra'], a, markA); closure(C['fs'], C['fa'], b, markT)
    fid = {}; cnt = [2]; fu = []; fv = []; fc = []; infset = set(); forced = 0
    def nid(c):
        i = fid.get(c)
        if i is None: i = fid[c] = cnt[0]; cnt[0] += 1
        return i
    def add(u, v, c): fu.append(u); fv.append(v); fc.append(c)
    def addinf(u, v):
        if (u, v) not in infset: infset.add((u, v)); add(u, v, INF)
    for j in range(len(nsrc)):
        u = nsrc[j]
        if u < 0: continue
        dc = ccomp[u]
        if markT[dc]: continue
        dS = markA[dc]; hasT = False; fs = set()
        for e in range(ns[j], ns[j + 1]):
            c = ccomp[ev[e]]
            if c == dc: continue
            if markT[c]: hasT = True
            elif markA[c]: continue
            else: fs.add(c)
        if not hasT and not fs: continue
        dn = 0 if dS else nid(dc)
        tg = [nid(c) for c in fs]
        if not dS:
            for x in tg: addinf(x, dn)
        if hasT: tg.append(1)
        cp = INF if j in fbd else 1
        if len(tg) == 1:
            if dn == 0 and tg[0] == 1: forced += cp
            else: add(dn, tg[0], cp)
        else:
            x = cnt[0]; cnt[0] += 1; add(dn, x, cp)
            for y in tg: addinf(x, y)
    for c, b in blocked_out['comps'].items():
        if markT[c] or markA[c]: continue
        add(0, nid(c), price.get(b, price['*']))
    flow, mask = maxflow(cnt[0], 0, 1, fu, fv, fc, use_scipy)
    if flow >= INF: raise RuntimeError('flow overflow: infeasible forcing')
    T = bytearray(markT)
    for c, i in fid.items():
        if mask[i]: T[c] = 1
    return T, flow + forced, markA, markT

def _extract(M, C, T):
    nsrc, ns, ev, esn = M['nsrc'], M['ns'], M['ev'], M['esn']; ccomp = C['ccomp']; out = []
    for j in range(len(nsrc)):
        u = nsrc[j]
        if u < 0 or T[ccomp[u]]: continue
        ts = [e for e in range(ns[j], ns[j + 1]) if T[ccomp[ev[e]]]]
        if ts: out.append((j, ts))
    return out

def find_witness(M, C, a_node, b_node, limit=200000):
    w = find_witness_idx(M, C, a_node, b_node, limit)
    return [M['name'][i] for i in w] if w else None

def find_witness_idx(M, C, a_node, b_node, limit=200000):
    """path of node names from b_node (T seed) back to a_node (S seed) inside their common comp; None when rigid only"""
    cc = C['ccomp']; c = cc[a_node]; nsrc, ns, ev = M['nsrc'], M['ns'], M['ev']
    cache = M.setdefault('_wit', {})
    if c not in cache:
        if len(cache) >= 64: return None         # witness search is capped to 64 distinct SCCs per solve
        adj = {}
        for j in range(len(nsrc)):
            u = nsrc[j]
            if u < 0 or cc[u] != c: continue
            for e in range(ns[j], ns[j + 1]):
                if cc[ev[e]] == c and ev[e] != u: adj.setdefault(u, []).append(ev[e])
        cache[c] = adj
    adj = cache[c]
    prev = {b_node: None}; q = [b_node]; qi = 0
    while qi < len(q) and qi < limit:
        v = q[qi]; qi += 1
        if v == a_node: break
        for w in adj.get(v, ()):
            if w not in prev: prev[w] = v; q.append(w)
    if a_node not in prev: return None
    p = []; v = a_node
    while v is not None: p.append(v); v = prev[v]
    return p

def loop_class(M, C, a_node, b_node):
    """LOOP-VIA-CORE when the witness cycle passes through a macro node, else LOOP-STDCELL; returns (class, node idx list)"""
    w = find_witness_idx(M, C, a_node, b_node)
    ids = w if w else [a_node, b_node]
    return ('LOOP-VIA-CORE' if any(M['kind'][i] == 'macro' for i in ids) else 'LOOP-STDCELL'), ids

def _solve1(g, pj, o=None, budget=None, state=None, it=None, price=64, unc=60, setup=25, clk2q=60, win_ps=None,
          maxp=20000, use_scipy=None, min_gain=100, max_fpp=64, M=None, C=None, lane_price=16, path_cost=16):
    o = o or mkopts(); t0 = time.time(); tm = {}
    M = M or build_model(g, o)
    fbd = forbidden_nets(M, o.get('latch', 'skip') == 'cut')
    if fbd and not M.get('_fbd'):
        # P2: an uncuttable net is a rigid connection (driver and all data sinks equal lag); exact, and keeps every closure consistent with the flow
        for j in fbd:
            for e in range(M['ns'][j], M['ns'][j + 1]): M['ties'].append((M['nsrc'][j], M['ev'][e]))
        M['_fbd'] = True; C = None
    C = C or condense(M); tm['model'] = time.time() - t0
    ccomp = C['ccomp']; nc = C['nc']; nsrc, ns, ev, esn, erole = M['nsrc'], M['ns'], M['ev'], M['esn'], M['erole']
    nodes = g['nodes']; nets = g['nets']; kind = M['kind']
    lag0 = (state or {}).get('lag', {}); it = it if it is not None else (state or {}).get('iter', 0) + 1
    period = pj.get('period_ps', 1000); target = pj.get('target_ps', 0); margin = max(0.0, float(target or 0)); Pp = period - unc - setup - margin   # target_ps > 0: guard band, every segment must end with slack >= target
    # bundles
    outb = {}
    for (k, b), i in M['first'].items():
        if k == 'out': outb[ccomp[i]] = b
    bud = budget or {}
    blocked = set(); prices = {'*': price}
    for c, b in outb.items():
        L = bud.get(b, bud.get('*'))
        if L is not None and L - lag0.get(b, 0) <= 0: blocked.add(c)
    baseA = bytearray(nc)
    for (k, b), i in M['first'].items():
        if k == 'in': baseA[ccomp[i]] = 1
    noT = bytearray(nc)
    for c in blocked: closure(C['rs'], C['ra'], c, noT)
    for (k, b), i in M['first'].items():                 # P7: an input group forces all its predecessors into S
        if k == 'in': closure(C['rs'], C['ra'], ccomp[i], noT)
    for n_ in M['pin_nodes']: closure(C['rs'], C['ra'], ccomp[n_], noT)    # P8
    for c in range(nc):
        if noT[c]: baseA[c] = 1
    skipped = []; loop_bound = []; deferred = []; accepted = []
    markA = bytearray(baseA); markT = bytearray(nc)
    paths = sorted([(p['slack'], i) for i, p in enumerate(pj['paths']) if p['slack'] < target])[:maxp]
    wirecut = {}; latch_sum = {}; arc_cell = []; portcut = {}
    def rec(i, cls, reason='', **extra):
        p = pj['paths'][i]
        skipped.append(dict(path=i, start=p.get('start'), end=p.get('end'), slack=p['slack'], cls=cls, reason=reason))
        skipped[-1]['class'] = skipped[-1].pop('cls'); skipped[-1].update(extra)
    for sl, i in paths:
        p = pj['paths'][i]; pts = p['points']; idx = M['idx']
        si, ei = idx.get(p.get('start', pts[0]['node'])), idx.get(p.get('end', pts[-1]['node']))
        if si is None or ei is None: rec(i, 'BAD-PATH'); continue
        Pp_i = Pp
        if M['latch'][si] or M['latch'][ei]:
            la = M['latch'][si]; nd = nodes[si if la else ei]
            if o.get('latch', 'skip') != 'cut':
                c_ = 'LATCH-START' if la else 'LATCH-END'
                rec(i, c_, 'latch skipped (--latch=cut to retime)', latch_master=nd.get('master'), latch_inst=nd.get('name'))
                ls = latch_sum.setdefault(stem2(nd.get('name')), dict(master=nd.get('master'), start=0, end=0, worst=0, ends=set()))
                ls['start' if la else 'end'] += 1; ls['worst'] = min(ls['worst'], p['slack']); ls['ends'].add(ei)
                continue
            Pp_i = o.get('latch_frac', 0.5) * period - unc - setup
        if len(pts) < 2: rec(i, 'ARC-CELL', 'single point', inst=nodes[si].get('name'), master=nodes[si].get('master')); continue
        pw = p; force_port = False
        lc_, cc_ = p.get('launch_clk') or 0.0, p.get('capture_clk') or 0.0
        if M['kind'][ei] == 'out' and p.get('out_delay') is not None and p['out_delay'] > Pp_i:
            rec(i, 'PORT-OUT-BUDGET', 'output delay %.0f ps alone exceeds the budget %.0f ps' % (p['out_delay'], Pp_i), out_delay_ps=p['out_delay'], launch_clk=lc_, capture_clk=cc_); continue
        if M['kind'][si] != 'in' and pj.get('ideal_clocks') and (lc_ or cc_) and p['slack'] - cc_ + lc_ >= margin and o.get('clk_latency', 'skip') != 'cut':
            rec(i, 'CLK-LATENCY', 'passes with capture_clk == launch_clk: the miss is the clock-latency difference of this ideal-clock frame',
                launch_clk=lc_, capture_clk=cc_, skew_ps=cc_ - lc_, inferred=False, frame_artefact_suspect=True); continue
        if M['kind'][si] == 'in':
            dd = port_decomp(p, Pp_i, bool(pj.get('ideal_clocks')), margin)
            ex = {k: v for k, v in dd.items() if k not in ('cls', 'shift')}
            if dd['cls'] == 'CLK-LATENCY' and o.get('clk_latency', 'skip') != 'cut':
                rec(i, 'CLK-LATENCY', 'miss is the launch/capture clock latency difference of this frame (not cuttable)', port=nodes[si].get('name'), **ex)
                continue
            if dd['cls'] == 'PORT-IN-BUDGET':
                if o.get('port_in', 'skip') != 'force':
                    rec(i, 'PORT-IN-BUDGET', 'input delay %.0f ps alone exceeds the budget %.0f ps' % (dd['in_delay_ps'], Pp_i), port=nodes[si].get('name'), **ex); continue
                force_port = True
            if dd.get('shift'):
                pw = dict(p); pw['points'] = [dict(q, arr=q['arr'] - dd['shift']) for q in pts]
        jl = M['netpos'].get(pts[-2]['net'])
        if jl is not None and nsrc[jl] >= 0:
            if any(esn[e] == ei and erole[e] == 1 for e in range(ns[jl], ns[jl + 1])) and o.get('recovery', 'skip') != 'cut':
                rec(i, 'RECOVERY', 'areset capture pin'); continue
        if force_port: i0 = i1 = 0; cls = None; portcut[i] = M['nbund'].get(si) or nodes[si].get('name')
        else: i0, i1, cls = compute_window(pw, Pp_i, clk2q, min_gain, win_ps, margin)
        if cls:
            t_, k_, d_, an_ = arc_split(pw, nodes, M['idx'])
            if t_ == 'wire' and o.get('arc_wire'):
                i0 = i1 = k_ - 1; wirecut[i] = k_ - 1
            else:
                nd = nodes[an_]
                rec(i, 'ARC-WIRE' if t_ == 'wire' else 'ARC-CELL', 'over-budget arc %.0f ps into %s' % (d_, nd.get('name')),
                    master=nd.get('master'), inst=nd.get('name'), arc_ps=d_)
                if t_ == 'cell': arc_cell.append((i, an_))
                continue
        j0 = M['netpos'].get(pts[i0]['net']); j1 = M['netpos'].get(pts[i1]['net'])
        if j0 is None or j1 is None or nsrc[j0] < 0 or nsrc[j1] < 0: rec(i, 'STATIC', 'window net has no data edge'); continue
        tn = idx.get(pts[i1 + 1]['node']); bn = None
        for e in range(ns[j1], ns[j1 + 1]):
            if esn[e] == tn: bn = ev[e]; break
        if bn is None: rec(i, 'BAD-PATH', 'no data edge on window net to next point'); continue
        if fbd and all(M['netpos'].get(pts[k]['net']) in fbd for k in range(i0, i1 + 1)):
            rec(i, 'PHASE-BOUND', 'every net in the window touches a latch / neg-edge element'); continue
        a_node = nsrc[j0]; A = ccomp[a_node]; B = ccomp[bn]
        if A == B:
            wi = find_witness_idx(M, C, a_node, bn)
            lcls = 'LOOP-VIA-CORE' if any(kind[x] == 'macro' for x in (wi or [a_node, bn])) else 'LOOP-STDCELL'
            loop_bound.append(dict(path=i, start=p.get('start'), end=p.get('end'), slack=p['slack'], **{'class': lcls},
                                   regs=sum(1 for x in (wi or []) if kind[x] in ('seq', 'latch')), delay_ps=pts[-1]['arr'],
                                   witness=[M['name'][x] for x in wi] if wi else ['RIGID-GROUP ' + M['name'][a_node]]))
            continue
        if noT[B]: rec(i, 'BUDGET-BOUND', 'output bundle budget exhausted downstream'); continue
        if markA[B] or markT[A]:
            deferred.append(dict(path=i, start=p.get('start'), end=p.get('end'), slack=p['slack'], reason='layer-conflict')); continue
        closure(C['rs'], C['ra'], A, markA); closure(C['fs'], C['fa'], B, markT)
        accepted.append((i, A, B, a_node, bn))
    tm['select'] = time.time() - t0
    blockedout = dict(comps={c: b for c, b in outb.items()})
    lk = set(o.get('lane_keys') or ())
    for p_ in M['piece'].values():
        if M['name'][p_] in lk:
            blockedout['comps'][ccomp[p_]] = 'lane:' + M['name'][p_]; prices['lane:' + M['name'][p_]] = lane_price
    def width(a):
        pp = pj['paths'][a[0]]
        return sum(ns[j + 1] - ns[j] for j in (M['netpos'].get(pp['points'][k]['net']) for k in range(len(pp['points']) - 1)) if j is not None)
    solo = {}
    def solo_cut(a):
        if a[0] not in solo:
            r = try_flow([a]); solo[a[0]] = len(_extract(M, C, r[0])) if r else 0
        return solo[a[0]]
    budget_n = [40]
    def try_flow(sel):
        if not sel: return None
        try: return _flow_cut(M, C, baseA, [(a[1], a[2]) for a in sel], prices, blockedout, use_scipy)
        except RuntimeError: return False
    def safe_flow(sel):
        """never abort on infeasible forcing: bisect the accepted set, drop the offending paths as CONFLICT"""
        r = try_flow(sel)
        if r is not False: return r, sel
        good = []; dropped = []
        def shrink(rest):
            nonlocal good
            if not rest: return
            if budget_n[0] <= 0: dropped.extend(rest); return
            budget_n[0] -= 1
            if try_flow(good + rest) is not False: good = good + rest; return
            if len(rest) == 1: dropped.append(rest[0]); return
            h = len(rest) // 2; shrink(rest[:h]); shrink(rest[h:])
        shrink(list(sel))
        for a in dropped: rec(a[0], 'CONFLICT', 'forced-T region reaches a forced-S / pinned region through an infinite arc')
        return try_flow(good), good
    seeds = [(a[1], a[2]) for a in accepted]; fanwide = []
    cuts_ = []; T = None; flow = 0
    if seeds:
        r_, accepted = safe_flow(accepted); seeds = [(a[1], a[2]) for a in accepted]
        if r_: T, flow, _, _ = r_
        else: T = None
        cuts_ = _extract(M, C, T) if T is not None else []
        if accepted and max_fpp is not None and len(cuts_) > max_fpp * len(accepted):
            # lag-explosion guard: solo solves of the widest candidates (<=16), drop those whose own cut is too wide
            cand = sorted(accepted, key=width, reverse=True)[:16]
            for a in cand:
                if solo_cut(a) > max_fpp:
                    fanwide.append(a)
            if fanwide:
                for a in fanwide: rec(a[0], 'FANIN-WIDE', 'solo cut > max_flops_per_path')
                accepted = [a for a in accepted if a not in fanwide]
                seeds = [(a[1], a[2]) for a in accepted]
                if seeds:
                    r_, accepted = safe_flow(accepted)
                    if r_: T, flow, _, _ = r_; cuts_ = _extract(M, C, T)
                    else: T = None; cuts_ = []; flow = 0
                else: T = None; cuts_ = []; flow = 0
    if T is not None: _check_layer(C, T, baseA)
    tm['flow'] = time.time() - t0
    # clk_like per cut from accepted paths
    clk_like = {}; cut_path = {}
    if T is not None:
        for (pi, A, B, an, bn) in accepted:
            p = pj['paths'][pi]; end = M['idx'][p['end']]
            for k in range(len(p['points']) - 1):
                j = M['netpos'].get(p['points'][k]['net'])
                if j is None or nsrc[j] < 0: continue
                if not T[ccomp[nsrc[j]]] and any(T[ccomp[ev[e]]] and esn[e] == M['idx'][p['points'][k + 1]['node']] for e in range(ns[j], ns[j + 1])):
                    clk_like.setdefault(j, end); cut_path.setdefault(j, pi)
    cuts = []; lagout = {}; cpl = {}
    for (j, ts) in cuts_:
        net = nets[j]; sinks = net['sinks']
        tsinks = [[sinks[M['esk'][e]][0], sinks[M['esk'][e]][1]] for e in ts]
        alld = ns[j + 1] - ns[j]
        dn = nodes[M['idx'][net['drv'][0]]]
        if len(ts) == alld: x, y = dn.get('x', 0), dn.get('y', 0)
        else:
            xs = [nodes[esn[e]].get('x', 0) for e in ts]; ys = [nodes[esn[e]].get('y', 0) for e in ts]
            x, y = sum(xs) / len(xs), sum(ys) / len(ys)
        cl = clk_like.get(j)
        if cl is None or kind[cl] not in ('seq', 'latch'):
            cl = next((esn[e] for e in ts if kind[esn[e]] in ('seq', 'latch')), None)
        if cl is None: cl = _clock_seed(M, M['idx'][net['drv'][0]], [esn[e] for e in ts])
        cn = ungated_clknet(M, cl) if cl is not None else None
        icg = None
        if cl is not None:
            jj = M['nclk'].get(cl)
            if jj is not None and nets[jj].get('drv') and kind[M['idx'][nets[jj]['drv'][0]]] == 'icg': icg = nets[jj]['drv'][0]
        cdict = dict(net=net['id'], name=net.get('name'), drv=net['drv'][0], t_sinks=tsinks, x=x, y=y,
                     clk_like=nodes[cl]['id'] if cl is not None else None, clk_icg=icg)
        cp = cut_path.get(j)
        if cp is not None:
            pp = pj['paths'][cp]; cdict['launch_clk'] = pp.get('launch_clk'); cdict['capture_clk'] = pp.get('capture_clk')
            for pi_, k_ in wirecut.items():
                if pi_ == cp and M['netpos'].get(pp['points'][k_]['net']) == j:
                    a_, b_ = pp['points'][k_], pp['points'][k_ + 1]
                    cdict.update(x=(a_.get('x', 0) + b_.get('x', 0)) / 2.0, y=(a_.get('y', 0) + b_.get('y', 0)) / 2.0, wire_cut=True)
        cuts.append(cdict)
    if T is not None:
        for c, b in outb.items():
            if T[c]: lagout[b] = 1
        for key, pi in M['piece'].items():
            if T[ccomp[pi]]: cpl[M['name'][pi]] = 1
    assumptions = []
    nar = sum(1 for (j_, ts_) in cuts_ for e_ in ts_ if erole[e_] == 1)
    if nar: assumptions.append('A-RESET-CUT: %d async-reset sink connection(s) are cut; the reset becomes clocked through the new flop' % nar)
    if o.get('static_re'): assumptions.append('A-STATIC: nets matching static_re treated as constants')
    if o.get('elastic_re'): assumptions.append('A-ELASTIC: macros matching elastic_re split per pin bundle (exact only for independent feedthrough bundles)')
    if o.get('reset_free'): assumptions.append('A-RESET: async reset connections dropped; lagged nodes with async reset are not re-timed')
    if o.get('async_re'): assumptions.append('A-ASYNC: nets matching async_re are domain crossings, not edges')
    stats = dict(flops_added=sum(c.get('stages', 1) for c in cuts), nets_cut=len(cuts), paths_cut=len(accepted), max_flow=flow,
                 paths_failing=len(paths), deferred=len(deferred), loop_bound=len(loop_bound), skipped=len(skipped),
                 domains=len(M['domains']), nodes=M['N'], comps=nc, time_s=tm)
    wc = Counter(); wex = {}; wsk = Counter()
    for c in cuts:
        dn_ = nodes[M['idx'][c['drv']]].get('name', ''); sk_ = stem2(dn_); wc[sk_] += 1; wsk[sk_] += len(c['t_sinks']); wex.setdefault(sk_, dn_)
    stats['wide_nets_by_stem'] = [dict(stem=k, nets=v, sinks=wsk[k], example=wex[k]) for k, v in wc.most_common(20)]
    pcost = []
    if accepted and path_cost:
        for a in sorted(accepted, key=width, reverse=True)[:path_cost]:
            sc = len(cuts_) if len(accepted) == 1 else solo_cut(a)
            if len(accepted) == 1: mg = sc
            else:
                rest = [(b[1], b[2]) for b in accepted if b is not a]
                r = try_flow([b for b in accepted if b is not a])
                mg = len(cuts_) - len(_extract(M, C, r[0])) if r else len(cuts_)
            pp = pj['paths'][a[0]]
            pcost.append(dict(path=a[0], start=pp.get('start'), end=pp.get('end'), slack=pp['slack'], width=width(a), solo_flops=sc, marginal_flops=mg))
    stats['path_cost'] = pcost
    stats['latch_by_stem'] = {k: dict(master=v['master'], as_start=v['start'], as_end=v['end'], paths=v['start'] + v['end'],
                                      endpoints=len(v['ends']), worst_slack=v['worst']) for k, v in sorted(latch_sum.items(), key=lambda kv: -(kv[1]['start'] + kv[1]['end']))}
    stats['skipped_by_class'] = dict(Counter(s_['class'] for s_ in skipped))
    inreg = sorted({b_ for pi_, b_ in portcut.items() if any(a_[0] == pi_ for a_ in accepted)})
    if inreg: stats['in_reg'] = inreg
    unf = {}
    ls = [lb for lb in loop_bound if lb['class'] == 'LOOP-STDCELL']
    if ls:
        ends = Counter(stem2(lb['end'] if isinstance(lb['end'], str) else M['name'][M['idx'][lb['end']]]) for lb in ls)
        unf['LOOP-STDCELL'] = dict(paths=len(ls), endpoints=len(set(lb['end'] for lb in ls)), top_stems=ends.most_common(5),
                                   loops=[dict(path=lb['path'], regs=lb['regs'], witness_nodes=len(lb['witness']), longest_segment_ps=lb['delay_ps'],
                                               note='exact remedy = run this loop at a lower rate (multi-cycle by schedule)') for lb in ls[:20]])
    if arc_cell:
        cs_ = Counter((stem2(nodes[n].get('name')), nodes[n].get('master')) for _, n in arc_cell)
        unf['ARC-CELL'] = dict(paths=len(arc_cell), endpoints=len(set(M['idx'][pj['paths'][i_]['points'][-1]['node']] for i_, _ in arc_cell)),
                               top_stems=[dict(stem=k[0], master=k[1], paths=v) for k, v in cs_.most_common(5)])
    stats['unfixable_by_cycles'] = unf
    status = {}
    for lb in loop_bound: status[lb['path']] = lb['class']
    for s_ in skipped: status[s_['path']] = s_['class']
    for d_ in deferred: status[d_['path']] = 'DEFERRED'
    for a in accepted: status[a[0]] = 'CUT'
    return dict(iter=it, cuts=cuts, lag=lagout, core_port_lag=cpl, loop_bound=loop_bound, deferred=deferred, skipped=skipped,
                assumptions=assumptions, opts={k: v for k, v in o.items()}, stats=stats, in_reg=inreg), M, C, status, Pp

def _witness_inputs(M, lb):
    """macro input pin bundles ('inst/bus') entered by the witness cycle of a loop-bound path (never output bundles)"""
    nmi = M.get('_nmi')
    if nmi is None:
        nmi = M['_nmi'] = {}
        for i in range(M['N0']): nmi.setdefault(M['name'][i], i)
    ids = [nmi[x] for x in lb['witness'] if x in nmi]; fwd = list(reversed(ids)); din = _data_in(M); nets = M['g']['nets']; idx = M['idx']; out = []
    for x, y in zip(fwd, fwd[1:]):
        if M['kind'][y] != 'macro': continue
        for (j, pin) in din.get(y, ()):
            if idx[nets[j]['drv'][0]] == x:
                k = M['name'][y] + '/' + pinbase(pin)
                if k not in out: out.append(k)
                break
    return out

def graph_sig(g):
    """design identity: original (non-acl) node count, original net count, design name"""
    acl = {n['id'] for n in g['nodes'] if n['name'].startswith(ACL)}
    return dict(nodes=len(g['nodes']) - len(acl), nets=sum(1 for n in g['nets'] if not (n.get('drv') and n['drv'][0] in acl)),
                design=g.get('design'))

def _clock_seed(M, drv, sinks, limit=3000):
    """a clocked seq node to take the new register's clock from: nearest upstream, else nearest downstream"""
    kind = M['kind']; din = _data_in(M); dout = _data_out(M); nets = M['g']['nets']; idx = M['idx']
    for fwd in (False, True):
        q = list(sinks) if fwd else [drv]; seen = set(q); qi = 0
        while qi < len(q) and qi < limit:
            v = q[qi]; qi += 1
            if kind[v] == 'seq' and v in M['nclk']: return v
            if fwd:
                if kind[v] not in ('comb', 'seq') and qi > len(sinks): continue
                nxt = [idx[sk[0]] for j in dout.get(v, ()) for sk in nets[j]['sinks'] if sk[2] == 'data']
            else:
                nxt = [idx[nets[j]['drv'][0]] for (j, _) in din.get(v, ())]
            for w in nxt:
                if w not in seen: seen.add(w); q.append(w)
    return next((i for i in M['nclk'] if kind[i] == 'seq'), None)       # last resort: any clocked flop of the design

def _lane_of_cut(M, cut, lk):
    """(src key|None, dst key|None, stations before) of a cut when it sits on a chain ending at an elastic lane bundle"""
    idx = M['idx']; ts = cut['t_sinks'][0]; E = idx[ts[0]]
    cd, _ = _walk_fwd(M, E, ts[1]) if M['kind'][E] in ('macro', 'out') else _walk_fwd(M, E)
    if M['kind'][E] not in ('macro', 'out') and cd is None: return None
    dk = _end(M, cd[0], cd[1])[1] if cd else None
    D = idx[cut['drv']]; nets = M['g']['nets']
    if M['kind'][D] in ('macro', 'in'):
        j = M['netpos'][cut['net']]; cs = (D, nets[j]['drv'][1]); up = []
    else: cs, up = _walk_back(M, D)
    sk = _end(M, cs[0], cs[1])[1] if cs else None
    if dk not in lk and sk not in lk: return None
    return sk, dk, len(up) + (1 if M['kind'][D] in ('seq', 'latch') else 0), (cs, cd)

def solve(g, pj, o=None, budget=None, state=None, it=None, price=64, unc=60, setup=25, clk2q=60, win_ps=None,
          maxp=20000, use_scipy=None, min_gain=100, max_fpp=64, M=None, C=None, lane_mode='off', lanes=None, lane_price=16,
          path_cost=16, lane_widen=4):
    """solve one layer; lane_mode off|declared|auto: LOOP-VIA-CORE hops between hard cores are re-solved with their pin bundles elastic"""
    o = dict(o or mkopts()); sopts = (state or {}).get('opts') or {}
    if pj.get('domains'): o['domain_period'] = dict(pj['domains'])
    o['lane_keys'] = sorted(set(o.get('lane_keys') or ()) | set(sopts.get('lane_keys') or ()))
    o['lane_groups'] = [list(x) for x in (o.get('lane_groups') or sopts.get('lane_groups') or [])]
    kw = dict(budget=budget, state=state, it=it, price=price, unc=unc, setup=setup, clk2q=clk2q, win_ps=win_ps, maxp=maxp,
              use_scipy=use_scipy, min_gain=min_gain, max_fpp=max_fpp, lane_price=lane_price, path_cost=path_cost)
    eco, M1, C1, status, Pp = _solve1(g, pj, o, M=M, C=C, **kw)
    reqs = lane_requests(M1, pj, status, Pp, clk2q, o)
    spec = parse_lanes(lanes); declared = set(); newkeys = set()
    if lane_mode in ('declared', 'auto'):
        for lb in eco['loop_bound']:
            if lb['class'] != 'LOOP-VIA-CORE': continue
            h = hop_info(M1, pj, lb['path'], o)
            for n_, k_ in ((h['dst_core'], h['chain_dst']),):       # P3: only the destination input bundle is elastic
                if n_ is None or k_ is None: continue
                key = k_['inst'] + '/' + k_['bus']
                if lane_match(spec, k_['inst'], k_['bus']): declared.add(key); newkeys.add(key)
                elif lane_mode == 'auto': newkeys.add(key)
        if newkeys and spec:                       # latency groups: every lane of a group of an activated lane is elastic and tied
            macros = [M1['name'][i] for i in range(M1['N0']) if M1['kind'][i] == 'macro']
            gm = {}
            for l in spec:
                if l['group'] is None: continue
                for inst in macros:
                    if inst == l['inst_re'] or re.fullmatch(l['inst_re'], inst): gm.setdefault(l['group'], {}).setdefault(l['dir'], []).append(inst + '/' + l['bus'])
            groups = list(o['lane_groups'])
            for gid, dd in gm.items():
                dd = {d_: v for d_, v in dd.items() if d_ != 'out'}
                allk = [k for v in dd.values() for k in v]
                if any(k in newkeys for k in allk):
                    newkeys.update(allk); declared.update(allk)
                    for v in dd.values():
                        if len(v) > 1 and sorted(v) not in [sorted(x) for x in groups]: groups.append(sorted(v))
            o['lane_groups'] = groups
    if newkeys - set(o['lane_keys']):
        o2 = dict(o); o2['lane_keys'] = sorted(set(o['lane_keys']) | newkeys)
        eco, M1, C1, status2, Pp = _solve1(g, pj, o2, **kw); o = o2
        eco['assumptions'].append('A-LANE: pin bundles %s are elastic lanes (stations absorbed by the plan lane table / compiler; lag not propagated into the macro)' % sorted(newkeys))
        for k in sorted(newkeys - declared): eco['assumptions'].append('lane-not-declared: %s' % k)
        eco['stats']['lane_pass'] = True
    widened = []
    if lane_mode == 'auto':
        for rnd in range(lane_widen):             # auto-widening: macro INPUT bundles on the witness cycle of the remaining LOOP-VIA-CORE paths
            rem = [lb for lb in eco['loop_bound'] if lb['class'] == 'LOOP-VIA-CORE']
            add = {}
            for lb in rem:
                for key in _witness_inputs(M1, lb)[:1]:         # nearest macro input after the failing hop; further rounds take the next ones
                    if key not in o['lane_keys'] and key not in add: add[key] = lb['path']
            if not add: break
            o2 = dict(o); o2['lane_keys'] = sorted(set(o['lane_keys']) | set(add))
            eco, M1, C1, status2, Pp = _solve1(g, pj, o2, **kw); o = o2
            for k_, p_ in add.items():
                widened.append(dict(bundle=k_, round=rnd + 1, path=p_, reason='macro input bundle on the witness cycle of LOOP-VIA-CORE path %d' % p_))
                eco['assumptions'].append('lane-not-declared: %s (widened round %d)' % (k_, rnd + 1))
            eco['stats']['lane_pass'] = True
        eco['stats']['lane_widened'] = len(widened)
    lk = set(o['lane_keys'])
    ll = {}
    if lk:
        for c in eco['cuts']:
            r = _lane_of_cut(M1, c, lk)
            if r is None: continue
            sk, dk, nb, (cs, cd) = r
            e = ll.setdefault((sk, dk), dict(src=_end(M1, cs[0], cs[1])[0] if cs else None, dst=_end(M1, cd[0], cd[1])[0] if cd else None,
                                             n=0, flops=0, station_flops_before=nb, xs=[], ys=[]))
            e['flops'] += c.get('stages', 1); e['n'] = max(e['n'], c.get('stages', 1)); e['xs'].append(c['x']); e['ys'].append(c['y'])
    grp_of = {}
    for l in spec:
        if l['group'] is not None:
            for inst in [M1['name'][i] for i in range(M1['N0']) if M1['kind'][i] == 'macro']:
                if inst == l['inst_re'] or re.fullmatch(l['inst_re'], inst): grp_of[inst + '/' + l['bus']] = l['group']
    nin = Counter()
    for j in range(len(M1['nsrc'])):
        for e in range(M1['ns'][j], M1['ns'][j + 1]):
            sn = M1['esn'][e]
            if M1['kind'][sn] == 'macro': nin[M1['name'][sn] + '/' + pinbase(M1['g']['nets'][j]['sinks'][M1['esk'][e]][1])] += 1
    lane_lag = []
    for (sk, dk), e in sorted(ll.items(), key=lambda kv: str(kv[0])):
        key = dk if dk in nin else sk
        lane_lag.append(dict(src=e['src'], dst=e['dst'], n=e['n'], bits=nin.get(dk, e['flops']), flops=e['flops'],
                             group=grp_of.get(dk) if grp_of.get(dk) is not None else grp_of.get(sk),
                             declared=(dk in declared or sk in declared), station_flops_before=e['station_flops_before'],
                             x=sum(e['xs']) / len(e['xs']), y=sum(e['ys']) / len(e['ys'])))
    covered = {dk for (sk, dk) in ll}; wmap = {w['bundle']: w for w in widened}
    for key in sorted(eco['core_port_lag']):
        if key in set(o['lane_keys']) and key not in covered:
            inst, _, bus = key.rpartition('/')
            lane_lag.append(dict(src=None, dst=dict(inst=inst, bus=bus), n=eco['core_port_lag'][key], bits=nin.get(key, 0), flops=0, group=grp_of.get(key),
                                 declared=key in declared, widened=key in wmap, station_flops_before=0, x=None, y=None,
                                 reason=wmap[key]['reason'] if key in wmap else 'destination bundle lagged; the registers sit on the S->T boundary upstream'))
    if lane_lag:
        for r in reqs:
            for e in lane_lag:
                if e['dst'] and r['chain_dst_key'] == e['dst']['inst'] + '/' + e['dst']['bus']: r['lane_lag_n'] = e['n']
    eco['widened'] = widened
    eco['in_reg'] = sorted(eco.get('in_reg') or [])
    eco['lane_requests'] = reqs; eco['lane_lag'] = lane_lag
    eco['graph_sig'] = graph_sig(g)
    eco['opts'] = {k: v for k, v in o.items()}
    eco['stats']['lane_requests'] = len(reqs); eco['stats']['lane_lag_flops'] = sum(e['flops'] for e in lane_lag)
    return eco


# ------------------------------------------------------------------ apply / merge / pad
def apply_graph(g, eco, inplace=False):
    g = g if inplace else copy.deepcopy(g)
    nodes = g['nodes']; nets = g['nets']
    ninfo = {n['id']: n for n in nodes}; neti = {n['id']: n for n in nets}
    nid = max(ninfo) + 1; nnet = max(neti) + 1
    clk_of = {}
    for net in nets:
        for s in net['sinks']:
            if s[2] == 'clk': clk_of[s[0]] = net['id']
    def ungated(nodeid):
        n = clk_of.get(nodeid)
        for _ in range(8):
            if n is None: return None
            d = neti[n].get('drv')
            if d and ninfo[d[0]].get('kind') == 'icg': n = clk_of.get(d[0]); continue
            return n
        return None
    it = eco['iter']
    for n, c in enumerate(eco['cuts']):
        net = neti[c['net']]; k = c.get('stages', 1)
        rem = Counter((a, b) for a, b in c['t_sinks']); keep = []; moved = []
        for s in net['sinks']:
            if s[2] in ('data', 'areset') and rem.get((s[0], s[1]), 0) > 0:
                rem[(s[0], s[1])] -= 1; moved.append(s)
            else: keep.append(s)
        if sum(rem.values()): raise ValueError('cut %s: t_sink not on net' % c['net'])
        cn = c.get('clk_net')
        if cn is None and c.get('clk_like') is not None: cn = ungated(c['clk_like'])
        prev = None; first_id = None
        for st in range(k):
            nm = '%s%d_%d' % (ACL, it, n) + ('' if st == 0 else '_%d' % st)
            node = dict(id=nid, name=nm, kind='seq', master='acl_dff', x=c.get('x', 0), y=c.get('y', 0)); nodes.append(node)
            nn = dict(id=nnet, name=nm + '_q', drv=[nid, 'Q'], sinks=[]); nets.append(nn)
            if st == 0: first_id = nid
            else: prev['sinks'].append([nid, 'D', 'data'])
            if cn is not None: neti[cn]['sinks'].append([nid, 'CK', 'clk'])
            ninfo[nid] = node; neti[nnet] = nn; prev = nn; nid += 1; nnet += 1
        prev['sinks'].extend(moved)
        net['sinks'] = keep + [[first_id, 'D', 'data']]
    return g

def empty_state(iteration=0):
    return dict(iter=iteration, lag={}, core_port_lag={}, inserts=[], opts={}, iters=[], lane_lag=[])


def resumed_state(graph):
    """Reserve the existing register, inverter, clock leaf and repeater names."""
    namespace = re.compile(r'^acl_(?:ck_(?:r_)?)?(\d+)_\d+(?:_\d+)?(?:_[iqyn])?$')
    last = 0
    for group in ('nodes', 'nets'):
        for item in graph[group]:
            match = namespace.fullmatch(item['name'])
            if match:
                last = max(last, int(match[1]))
    return empty_state(last) if last else None


def merge(state, eco):
    st = state or empty_state()
    if eco['iter'] != st.get('iter', 0) + 1: raise ValueError('merge: eco iter %s is not state iter %s + 1' % (eco['iter'], st.get('iter', 0)))
    if eco.get('graph_sig'):
        if st.get('graph_sig') and st['graph_sig'] != eco['graph_sig']: raise ValueError('merge: design/graph signature differs: %s vs %s' % (st['graph_sig'], eco['graph_sig']))
        st['graph_sig'] = eco['graph_sig']
    st['iter'] = eco['iter']
    for b, v in eco.get('lag', {}).items(): st['lag'][b] = st['lag'].get(b, 0) + v
    for b, v in eco.get('core_port_lag', {}).items(): st['core_port_lag'][b] = st['core_port_lag'].get(b, 0) + v
    for n, c in enumerate(eco['cuts']):
        st['inserts'].append(dict(iter=eco['iter'], name='%s%d_%d' % (ACL, eco['iter'], n), net=c['net'], net_name=c.get('name'),
                                  drv=c['drv'], x=c.get('x'), y=c.get('y'), n_sinks=len(c['t_sinks']), stages=c.get('stages', 1)))
    if not st.get('opts'): st['opts'] = dict(eco.get('opts', {}))
    eo = eco.get('opts', {}); so = st['opts']
    so['lane_keys'] = sorted(set(so.get('lane_keys') or ()) | set(eo.get('lane_keys') or ()))
    so['lane_groups'] = [list(x) for x in (so.get('lane_groups') or [])] + [list(x) for x in (eo.get('lane_groups') or [])
                                                                          if list(x) not in [list(y) for y in (so.get('lane_groups') or [])]]
    ll = st.setdefault('lane_lag', [])
    for e in eco.get('lane_lag', []):
        k = (json.dumps(e['src'], sort_keys=True), json.dumps(e['dst'], sort_keys=True))
        for x in ll:
            if (json.dumps(x['src'], sort_keys=True), json.dumps(x['dst'], sort_keys=True)) == k:
                x['n'] += e['n']; x['flops'] = x.get('flops', 0) + e.get('flops', 0); break
        else: ll.append(dict(e))
    st['iters'].append(eco.get('stats', {}))
    return st

def pad(g, state, budget, o=None):
    o = o or state.get('opts') or mkopts(); M = build_model(g, o); nets = g['nets']; nodes = g['nodes']
    lag = state.get('lag', {}); it = state.get('iter', 0) + 1; cuts = []; lagout = {}
    deferred = []; din = _data_in(M)
    def clock_flop(net):         # free-running seq upstream of the net through single-fan-in comb nodes
        cur = M['idx'][net['drv'][0]]
        for _ in range(64):
            if M['kind'][cur] == 'seq' and ungated_clknet(M, cur) is not None: return cur
            ins = din.get(cur, [])
            if M['kind'][cur] != 'comb' or len(ins) != 1: return None
            cur = M['idx'][nets[ins[0][0]]['drv'][0]]
        return None
    for (k, b), i in sorted(M['first'].items(), key=lambda x: str(x[0])):
        if k != 'out': continue
        L = budget.get(b, budget.get('*'))
        if L is None or L - lag.get(b, 0) <= 0: continue
        need = L - lag.get(b, 0); lagout[b] = need
        outs = {n for n, bb in M['nbund'].items() if M['kind'][n] == 'out' and bb == b}
        for j, net in enumerate(nets):
            if nsrc_ok(M, j) is False: continue
            ts = [[s[0], s[1]] for s in net['sinks'] if s[2] in ('data', 'areset') and M['idx'][s[0]] in outs]
            if ts:
                on = nodes[M['idx'][ts[0][0]]]; cf = clock_flop(net)
                if cf is None:
                    deferred.append(dict(net=net['id'], bundle=b, reason='no free-running driver flop to take the clock from')); continue
                cuts.append(dict(net=net['id'], name=net.get('name'), drv=net['drv'][0], t_sinks=ts, x=on.get('x', 0), y=on.get('y', 0),
                                 clk_like=nodes[cf]['id'], clk_icg=None, stages=need))
    return dict(iter=it, cuts=cuts, lag=lagout, core_port_lag={}, loop_bound=[], deferred=deferred, skipped=[], assumptions=[],
                opts=o, stats=dict(flops_added=sum(c['stages'] for c in cuts), nets_cut=len(cuts), paths_cut=0, max_flow=0),
                graph_sig=graph_sig(g))

def nsrc_ok(M, j):
    return M['g']['nets'][j].get('drv') is not None

# ------------------------------------------------------------------ certificate
POSEDGE_RE = re.compile(r'^(acl_dff|DFF(HQN?|ASRHQN|HQ)x|SDF(HQN?|LQN?)x)', re.I)
def master_parity(m):
    """0 non-inverting, 1 inverting, None unknown"""
    m = m or ''
    if re.match(r'(?i)INV|CKINV|CLKINV|NAND|NOR', m): return 1 if re.match(r'(?i)(CK|CLK)?INV', m) else None
    if re.match(r'(?i)(CK|CLK)?BUF|HB\d', m): return 0
    if re.match(r'(?i)DFFHQN|DFFASRHQN|SDFHQN', m): return 1
    if re.match(r'(?i)DFFHQ|acl_dff|SDFHQ', m): return 0
    return None

def is_register(n):
    """an inserted acl node counts as ONE register when it is sequential; its polarity inverter (kind comb, any name: _inv, _i) does not"""
    k = n.get('kind')
    if k in ('seq', 'latch'): return True
    if k == 'comb': return False
    return not re.search(r'_(inv|i)$', n['name'])

def cert(before, after, state, verbose=True, info=None):
    """returns (ok, message).  info (dict): filled with 'lag' = {output bundle: cycles} read from the netlist"""
    o = dict(state.get('opts') or mkopts())
    lanes_ = [e for e in state.get('lane_lag', []) if e.get('n', 0) > 0]      # declared exceptions: lag is absorbed by these lane bundles only
    lkeys = set()
    for e in lanes_:
        end = e.get('dst')                                              # P3: only the destination input bundle is elastic
        if end and end.get('inst') != '<port>' and end.get('bus'): lkeys.add(end['inst'] + '/' + end['bus'])
    o['lane_keys'] = sorted(lkeys)
    M = build_model(before, o); names = M['name']
    nm2i = {}
    for i, n in enumerate(names): nm2i.setdefault(n, i)
    bn = {n['name'] for n in before['nodes']}
    an = {n['id']: n for n in after['nodes']}
    added = {i for i, n in an.items() if n['name'] not in bn and n['name'].startswith(ACL)}
    ck = {i for i in added if an[i]['name'].startswith(ACL + 'ck_')}  # newly added clock leaf buffers
    acl = added - ck
    rest = {n['name'] for i, n in an.items() if i not in acl and i not in ck}
    if rest != bn:
        d = sorted(rest ^ bn)[:3]; return False, 'FAIL node sets differ: %s' % d
    warn = []
    drv_of = {}; in_of = {}
    for net in after['nets']:
        if net.get('drv'): drv_of[net['id']] = net['drv'][0]
        for sk in net['sinks']: in_of.setdefault(sk[0], []).append((net, sk))
    for i in ck:
        n = an[i]
        if n.get('kind') != 'comb': return False, 'FAIL clock buffer %s is not a comb cell' % n['name']
        for net in after['nets']:
            if net.get('drv') and net['drv'][0] == i:
                bad = [sk for sk in net['sinks'] if sk[2] != 'clk']
                if bad: return False, 'FAIL clock buffer %s drives a data-role sink %s' % (n['name'], bad[0][:2])
        if any(sk[2] != 'clk' for net_, sk in in_of.get(i, ())): return False, 'FAIL clock buffer %s has a non-clock input' % n['name']
        cur = i; par = master_parity(n.get('master')); ok_root = False
        if par is None: return False, 'FAIL clock buffer %s: unknown master %s' % (n['name'], n.get('master'))
        for _ in range(64):                       # own input: a clock net whose root is a port, even inversion, no gating on the way
            ins = [net_ for net_, sk in in_of.get(cur, ()) if sk[2] == 'clk']
            if len(ins) != 1 or ins[0].get('drv') is None: break
            d = an[ins[0]['drv'][0]]
            if d['kind'] in ('in', 'inout'): ok_root = True; break
            pm = master_parity(d.get('master'))
            if d['kind'] != 'comb' or pm is None: break
            par ^= pm; cur = d['id']
        if not ok_root or par: return False, 'FAIL clock buffer %s: input is not a port-rooted even-inversion clock net' % n['name']
    bm = {n['name']: n.get('master') for n in before['nodes']}        # P4: masters of all non-acl nodes unchanged
    for i, n in an.items():
        if i not in acl and i not in ck and bm.get(n['name']) != n.get('master'): return False, 'FAIL master of %s changed %s -> %s' % (n['name'], bm.get(n['name']), n.get('master'))
    clk_of_ = {}
    for net in after['nets']:
        for s in net['sinks']:
            if s[2] == 'clk': clk_of_[s[0]] = net
    graph_has_clk = bool(clk_of_)
    for i in acl:                                                      # P2: every inserted register is a free posedge flop with a clock
        n = an[i]
        if n.get('kind') in ('seq', 'latch'):
            if not POSEDGE_RE.match(n.get('master') or ''): return False, 'FAIL acl flop %s master %s is not a posedge flop' % (n['name'], n.get('master'))
            if graph_has_clk and i not in clk_of_: return False, 'FAIL acl flop %s has no clock connection' % n['name']
            if n.get('clk_inv'): return False, 'FAIL acl flop %s is on an inverted clock' % n['name']
            cr = n.get('clk_root')
            if cr is not None and an.get(cr, {}).get('kind') not in ('in', 'inout'): return False, 'FAIL acl flop %s clock root is not a port' % n['name']
            nb = [x for x in (n.get('clk'),) if x]
            if nb and clk_of_.get(i) is not None and n.get('clk_domain_of_neighbours') not in (None, n.get('clk')): return False, 'FAIL acl flop %s domain mismatch' % n['name']
    ecore = re.compile(o['elastic_re']) if o.get('elastic_re') else None
    for key, v in (state.get('core_port_lag') or {}).items():          # P3: macro port lag only on declared lane inputs / elastic macros
        if v and key not in lkeys and not (ecore and ecore.search(key.rsplit('/', 1)[0])):
            return False, 'FAIL core_port_lag %s=%s on a macro bundle that is neither a declared lane input nor elastic_re' % (key, v)
    # acl input nets
    anets = {n['id']: n for n in after['nets']}; acl_in = {}
    for net in after['nets']:
        for s in net['sinks']:
            if s[0] in acl and s[2] != 'clk':
                if s[0] in acl_in: return False, 'FAIL acl node %s has two data inputs' % an[s[0]]['name']
                acl_in[s[0]] = net['id']
    # clock check
    has_flag = any('clk_free' in n for n in after['nets']) or any('clkfree' in n for n in after['nodes'])
    if has_flag:
        for net in after['nets']:
            for s in net['sinks']:
                if s[0] in acl and s[2] == 'clk' and not (net.get('clk_free') or an[s[0]].get('clkfree')):
                    return False, 'FAIL acl flop %s clock net %s not free-running' % (an[s[0]]['name'], net.get('name'))
    else: warn.append('WARN clock-not-checked')
    perr = []
    def key_set(graph, strip):
        cs = Counter()
        gn = {n['id']: n for n in graph['nodes']}
        for net in graph['nets']:
            d = net.get('drv')
            if not d: continue
            k = 0; dd = d; nn = net; guard = 0; par = 0
            while strip and dd[0] in acl:
                if is_register(an[dd[0]]): k += 1
                pm = master_parity(an[dd[0]].get('master'))
                if pm is None: perr.append('FAIL unknown master %s of %s' % (an[dd[0]].get('master'), an[dd[0]]['name']))
                else: par ^= pm
                nn = anets[acl_in[dd[0]]]; dd = nn['drv']; guard += 1
                if guard > 10000: return None
            if par and any(sk[0] not in acl for sk in net['sinks']): perr.append('FAIL odd inversion parity on chain into %s' % net.get('name'))
            for s in net['sinks']:
                if strip and (s[0] in acl or s[0] in ck): continue
                cs[(gn[dd[0]]['name'], dd[1], gn[s[0]]['name'], s[1], s[2], k, nn.get('name'))] += 1
        return cs
    cb = key_set(before, False); ca = key_set(after, True)
    if ca is None: return False, 'FAIL acl chain loop'
    if perr: return False, perr[0]
    bk = Counter(); ak = Counter()
    for k, v in cb.items(): bk[k[:5]] += v
    for k, v in ca.items(): ak[k[:5]] += v
    if bk != ak:
        d = list((bk - ak).keys()) + list((ak - bk).keys())
        return False, 'FAIL connectivity differs at %s' % (d[0],)
    # r by weighted DSU
    N = M['N']; par = list(range(N + 1)); off = [0] * (N + 1); Z = N
    def find(x):
        path = []
        while par[x] != x: path.append(x); x = par[x]
        acc = 0
        for y in reversed(path): acc += off[y]; off[y] = acc; par[y] = x
        return x
    def union(u, v, k):  # r[v]-r[u]==k
        ru, rv = find(u), find(v)
        if ru == rv: return off[v] - off[u] == k
        par[rv] = ru; off[rv] = off[u] + k - off[v]; return True
    for a, b in M['ties']: union(a, b, 0)
    for i in range(M['N0']):
        if M['kind'][i] == 'in': union(Z, i, 0)
    elastic = M['piece']
    def modeli(nm, pin):
        i = nm2i[nm]
        if elastic and M['kind'][i] == 'macro': return M['piece'].get((i, re.sub(r'\[\d+\]$', '', pin)), i)
        return i
    sre = re.compile(o['static_re']) if o.get('static_re') else None
    are_ = re.compile(o['async_re']) if o.get('async_re') else None
    sset = set(o.get('static_set') or ())
    for (dn, dp, sn, sp, role, k, nname), v in ca.items():
        if (nname in sset) or (sre and sre.search(nname or '')) or (are_ and are_.search(nname or '')):      # P10: static / async nets are not edges
            if k: return False, 'FAIL flop on static/async connection %s->%s' % (dn, sn)
            continue
        if role == 'static' or (role == 'areset' and o.get('reset_free')):
            if role == 'static' and k: return False, 'FAIL flop on static connection %s->%s' % (dn, sn)
            continue
        if role == 'clk':
            if k: return False, 'FAIL flop on clock connection %s->%s' % (dn, sn)
            continue
        if k == 0 and False: pass
        u = modeli(dn, dp); w = modeli(sn, sp)
        if M['kind'][u] == 'tie': continue
        if sre and False: pass
        if not union(u, w, k): return False, 'FAIL inconsistent lag at node %s (edge %s->%s k=%d)' % (sn, dn, sn, k)
    # a given before-edge must have one k only
    seen = {}
    for k in ca:
        kk = k[:5]
        if kk in seen and seen[kk] != k[5]: return False, 'FAIL parallel connections %s->%s with different k' % (k[0], k[2])
        seen[kk] = k[5]
    # the registers per bit between two ends is the SUM over the entries that name them (one lane cut in several layers or on both
    # sides of an existing station); only declared lanes carry a contract, auto-widened ones are informational (the DSU above is the proof)
    declared = {}
    for e in lanes_:
        if not (e.get('src') and e.get('dst')) or e['src'].get('inst') == '<port>' or e['dst'].get('inst') == '<port>': continue
        k_ = (e['src']['inst'], e['src']['bus'], e['dst']['inst'], e['dst']['bus'])
        d_ = declared.setdefault(k_, dict(e, n=0, declared=False))
        d_['n'] += e['n']; d_['declared'] = d_['declared'] or e.get('declared', True)
    for e in declared.values():
        if not e['declared']: continue
        try: a_ = modeli(e['src']['inst'], e['src']['bus']); b_ = modeli(e['dst']['inst'], e['dst']['bus'])
        except KeyError: return False, 'FAIL lane %s unknown instance' % (e['dst'],)
        if find(a_) == find(b_) and off[b_] - off[a_] != e['n']:
            return False, 'FAIL lane %s/%s has %d registers per bit, declared n=%d' % (e['dst']['inst'], e['dst']['bus'], off[b_] - off[a_], e['n'])
    rz = find(Z); base = off[Z] if rz != Z else 0
    # absolute r: relative to component root of Z
    def rabs(i):
        r = find(i)
        if r == rz: return off[i] - (off[Z] if Z != rz else 0)
        return None
    lagb = {}
    mins = {}
    for i in range(M['N0']):
        r = find(i)
        if r != rz: mins[r] = min(mins.get(r, 10 ** 9), off[i])
    for i in range(M['N0']):
        if M['kind'][i] != 'out': continue
        r = find(i)
        v = rabs(i) if r == rz else off[i] - mins[r]
        b = M['nbund'][i]
        if b in lagb and lagb[b] != v: return False, 'FAIL output bundle %s bits have different lag (node %s)' % (b, names[i])
        lagb[b] = v
    if info is not None: info['lag'] = dict(lagb)
    for (k, b), i in M['first'].items():
        if k != 'out': continue
        if lagb.get(b, 0) != state.get('lag', {}).get(b, 0):
            return False, 'FAIL output bundle %s lag %s != state %s' % (b, lagb.get(b), state.get('lag', {}).get(b, 0))
    for i in range(M['N0']):
        if M['kind'][i] == 'in' and rabs(i) != 0: return False, 'FAIL input %s lag != 0' % names[i]
    return True, 'PASS ' + ' '.join(warn)

# ------------------------------------------------------------------ classify
def classify(g, pj, o=None, unc=60, setup=25, clk2q=60, min_gain=100):
    o = o or mkopts(); M = build_model(g, o); C = condense(M); cc = C['ccomp']; latch_ok = o.get('latch', 'skip') == 'cut'
    period = pj.get('period_ps', 1000); target = pj.get('target_ps', 0); margin = max(0.0, float(target or 0)); Pp = period - unc - setup - margin; out = []
    nodes = g['nodes']; idx = M['idx']; nsrc, ns, esn, erole, ev = M['nsrc'], M['ns'], M['esn'], M['erole'], M['ev']
    for i, p in enumerate(pj['paths']):
        if p['slack'] >= target: continue
        pts = p['points']; si = idx[pts[0]['node']]; ei = idx[pts[-1]['node']]; kd = M['kind']
        cls = None
        if (M['latch'][si] or M['latch'][ei]) and not latch_ok: cls = 'LATCH-START' if M['latch'][si] else 'LATCH-END'
        elif kd[si] == 'in': cls = port_decomp(p, Pp, bool(pj.get('ideal_clocks')), margin)['cls']
        elif kd[ei] == 'out' and p.get('out_delay') is not None and p['out_delay'] > Pp: cls = 'PORT-OUT-BUDGET'
        elif pj.get('ideal_clocks') and (p.get('launch_clk') or p.get('capture_clk')) and p['slack'] - (p.get('capture_clk') or 0) + (p.get('launch_clk') or 0) >= margin: cls = 'CLK-LATENCY'
        elif kd[ei] == 'out': cls = 'PORT-OUT'
        else:
            jl = M['netpos'].get(pts[-2]['net']) if len(pts) > 1 else None
            if jl is not None and nsrc[jl] >= 0 and any(esn[e] == ei and erole[e] == 1 for e in range(ns[jl], ns[jl + 1])): cls = 'RECOVERY'
        if cls is None:
            i0, i1, c2 = compute_window(p, Pp, clk2q, min_gain, None, margin)
            if c2 == 'ARC-BOUND':
                t_, k_, d_, an_ = arc_split(p, nodes, idx); cls = 'ARC-WIRE' if t_ == 'wire' else 'ARC-CELL'
            if c2 is None:
                j0 = M['netpos'].get(pts[i0]['net']); j1 = M['netpos'].get(pts[i1]['net'])
                if j0 is not None and j1 is not None and nsrc[j0] >= 0 and nsrc[j1] >= 0:
                    tn = idx.get(pts[i1 + 1]['node'])
                    bn = next((ev[e] for e in range(ns[j1], ns[j1 + 1]) if esn[e] == tn), None)
                    if bn is not None and cc[nsrc[j0]] == cc[bn]: cls = loop_class(M, C, nsrc[j0], bn)[0]
        if cls is None:
            arr_m = pts[-1]['arr']
            if abs(p.get('launch_clk', 0) - p.get('capture_clk', 0)) > 150 and arr_m <= Pp: cls = 'SKEW'
        if cls is None:
            mids = pts[1:-1]
            if all(re.search(r'(?i)buf|inv', nodes[idx[q['node']]].get('master', '') or '') or nodes[idx[q['node']]].get('fn') in ('buf', 'not') for q in mids):
                cls = 'WIRE'
            else: cls = 'LOGIC'
        out.append((i, p.get('start'), p.get('end'), p['slack'], cls))
    return out

def write_classes(rows, path):
    with open(path, 'w') as f:
        for r in rows: f.write('\t'.join(str(x) for x in r) + '\n')
        by = {}
        for r in rows: by.setdefault(r[4], []).append(r[3])
        for c, l in sorted(by.items()): f.write('SUMMARY\t%s\t%d\t%s\t%s\n' % (c, len(l), min(l), sum(l)))

# ------------------------------------------------------------------ CLI
def main(argv=None):
    ap = argparse.ArgumentParser(prog='autoclose'); sp = ap.add_subparsers(dest='cmd', required=True)
    def common(p):
        p.add_argument('--reset-free', action='store_true'); p.add_argument('--static-re'); p.add_argument('--elastic-re')
        p.add_argument('--bundle-re'); p.add_argument('--bundles'); p.add_argument('--async-re'); p.add_argument('--recovery', choices=['skip', 'cut'])
        p.add_argument('--latch', choices=['skip', 'cut']); p.add_argument('--latch-budget-frac', type=float, default=0.5)
        p.add_argument('--port-in', choices=['skip', 'cut', 'force'], help='force: also cut PORT-IN-BUDGET paths on the port net')
        p.add_argument('--clk-latency', choices=['skip', 'cut'], help='cut CLK-LATENCY paths anyway (default skip)')
        p.add_argument('--arc-wire', action='store_true', help='allow a cut ON the net of an over-budget wire arc (mid-wire flop)')
        p.add_argument('--profile', choices=['free'], help='free: recovery=cut latch=cut arc-wire no FANIN-WIDE drop lag-price 1 lanes auto')
    s = sp.add_parser('solve'); s.add_argument('graph'); s.add_argument('paths'); s.add_argument('--out', required=True)
    s.add_argument('--state'); s.add_argument('--budget'); s.add_argument('--lag-price', type=int)
    s.add_argument('--unc', type=float, default=60); s.add_argument('--setup', type=float, default=25)
    s.add_argument('--clk2q', type=float, default=60); s.add_argument('--win-ps', type=float); s.add_argument('--max-paths', type=int, default=20000)
    s.add_argument('--min-gain-ps', type=float, default=100); s.add_argument('--max-flops-per-path', type=int, help='default 64; 0 = unlimited')
    s.add_argument('--lanes'); s.add_argument('--lane-mode', choices=['off', 'declared', 'auto']); s.add_argument('--lane-price', type=int, default=16)
    s.add_argument('--path-cost', type=int, default=16); s.add_argument('--lane-widen', type=int, default=4)
    s.add_argument('--no-scipy', action='store_true'); s.add_argument('--no-cut-nets', help='file of net names (one per line) that must not take a register'); common(s)
    a = sp.add_parser('apply-graph'); a.add_argument('graph'); a.add_argument('eco'); a.add_argument('--out', required=True)
    m = sp.add_parser('merge'); m.add_argument('state'); m.add_argument('eco')
    pd = sp.add_parser('pad'); pd.add_argument('graph'); pd.add_argument('state'); pd.add_argument('--budget', required=True); pd.add_argument('--out', required=True)
    c = sp.add_parser('cert'); c.add_argument('before'); c.add_argument('after'); c.add_argument('state')
    k = sp.add_parser('classify'); k.add_argument('graph'); k.add_argument('paths'); k.add_argument('--out', required=True); common(k)
    k.add_argument('--min-gain-ps', type=float, default=100)
    A = ap.parse_args(argv)
    def opts(A):
        bj = load_json(A.bundles) if getattr(A, 'bundles', None) else None
        fr = getattr(A, 'profile', None) == 'free'
        return mkopts(reset_free=A.reset_free, static_re=A.static_re, elastic_re=A.elastic_re, bundle_re=A.bundle_re, bundles=bj,
                      async_re=A.async_re, recovery=A.recovery or ('cut' if fr else 'skip'), latch=A.latch or ('cut' if fr else 'skip'),
                      latch_frac=A.latch_budget_frac, arc_wire=A.arc_wire or fr, port_in=A.port_in or ('cut' if fr else 'skip'), clk_latency=A.clk_latency or 'skip')
    if A.cmd == 'solve':
        g = load_json(A.graph); pj = load_json(A.paths)
        if A.no_cut_nets and os.path.exists(A.no_cut_nets):
            with open(A.no_cut_nets) as fh: NO_CUT.update(l.strip() for l in fh if l.strip())
        existing_state = A.state and os.path.exists(A.state)
        seed = resumed_state(g) if A.state and not existing_state else None
        st = load_json(A.state) if existing_state else seed
        bud = load_json(A.budget) if A.budget else None
        fr = A.profile == 'free'
        mf = A.max_flops_per_path if A.max_flops_per_path is not None else (0 if fr else 64)
        eco = solve(g, pj, opts(A), bud, st, price=A.lag_price if A.lag_price is not None else (1 if fr else 64), unc=A.unc, setup=A.setup,
                    clk2q=A.clk2q, win_ps=A.win_ps, maxp=A.max_paths, use_scipy=not A.no_scipy and None, min_gain=A.min_gain_ps,
                    max_fpp=mf or None, lane_mode=A.lane_mode or ('auto' if fr else 'off'), lanes=load_json(A.lanes) if A.lanes else None,
                    lane_price=A.lane_price, path_cost=A.path_cost, lane_widen=A.lane_widen)
        if seed is not None and eco['cuts']:
            dump_json(seed, A.state)
        dump_json(eco, A.out); print(json.dumps({k: v for k, v in eco['stats'].items() if k not in ('wide_nets_by_stem', 'path_cost', 'latch_by_stem')}))
    elif A.cmd == 'apply-graph':
        dump_json(apply_graph(load_json(A.graph), load_json(A.eco), True), A.out)
    elif A.cmd == 'merge':
        st = load_json(A.state) if os.path.exists(A.state) else None
        dump_json(merge(st, load_json(A.eco)), A.state)
    elif A.cmd == 'pad':
        dump_json(pad(load_json(A.graph), load_json(A.state), load_json(A.budget)), A.out)
    elif A.cmd == 'cert':
        if not os.path.exists(A.state):
            print('PASS-NOCHANGE (no state.json: no cut made)'); return 0
        ok, msg = cert(load_json(A.before), load_json(A.after), load_json(A.state)); print(msg)
        return 0 if ok else 1
    elif A.cmd == 'classify':
        rows = classify(load_json(A.graph), load_json(A.paths), opts(A), min_gain=A.min_gain_ps); write_classes(rows, A.out)
    return 0

if __name__ == '__main__':
    sys.exit(main())
