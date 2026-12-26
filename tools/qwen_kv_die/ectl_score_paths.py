#!/usr/bin/env python3
"""ectl_score_paths.py ELAB_ASBUILT.json ASBUILT.json LANDING.json MAP_BINDER2.json OUT.json PAD_TABLE.json [..]
Added cycles from the tile / epoch outputs of every head controller (qkd_ectl3_kiss_st) through its heads back to each score input s0..s3, read from the
bound netlist: landed cycles of the plan minus cycles of the netlist, 0 inside a partition.  Input of ectl_values.py (HXK = 15 + this + the type's own
relay_depth).  LANDING = r8_landing of the plan; the pad tables (vport_pads, pv_col_pads, pv_v_pads) replace the landing of their bits.
Fail closed, bit by bit: a score bit not reached or reached with two sums, a crossing without a table entry, delay stages of the netlist that differ from the
table's 'asbuilt', and a cell outside THRU that joins the path all stop.  Only connections that lie between a controller and its own score inputs count."""
import collections, hashlib, json, re, sys
CTRL, PORTS = 'qkd_ectl3_kiss_st', ('s0', 's1', 's2', 's3')
SKIP = re.compile(r'(^|_)(rst|reset|por|ck|clk)(_|\d|$)', re.I)
THRU = ('qkh', 'head', 'fts', 'rly')


class Net:
    """cells of the top module; transport cells (delay lines of the binder) are followed through with their stages"""
    def __init__(self, elab, asbuilt):
        J = elab['modules']; top = J[asbuilt['top']]
        TR = [(re.compile(t['module'] + r'\Z'), t) for t in asbuilt['transport']]
        self.cells, self.drv = {}, {}
        for n, c in top['cells'].items():
            b = (J.get(c['type']) or {}).get('attributes', {}).get('hdlname') or re.sub(r'^\$paramod(\$[0-9a-f]+)?\\', '', c['type']).split('\\')[0]
            tr = next((t for r, t in TR if r.match(b)), None); con = c['connections']
            d = c.get('port_directions') or {p: v['direction'] for p, v in J[c['type']]['ports'].items()}
            self.cells[n] = (b, con, d, tr)
            for o, i in (tr['map'].items() if tr else ()):
                for k, x in enumerate(con.get(o, ())):
                    if k < len(con.get(i) or ()):
                        self.drv[x] = ('t', con[i][k], tr['stages'])
            if not tr:
                self.drv.update({x: ('c', n, p, k) for p, bits in con.items() if d.get(p) == 'output' for k, x in enumerate(bits)})

    def src(self, x):
        s = 0
        for _ in range(5000):
            e = self.drv.get(x) if isinstance(x, int) else None
            if e is None:
                return None
            if e[0] == 'c':
                return e[1], e[2], e[3], s
            x = e[1]; s += e[2]


def score_paths(elab, asbuilt, tables, parts):
    N = Net(elab, asbuilt); land = {}; edge = collections.defaultdict(set); into = collections.defaultdict(set)
    for t in tables:
        for m in t['members']:
            for a, b in m['sink_bits']:
                land.update({(m['sink'], m['sink_port'], k): (m['landed'], m['asbuilt']) for k in range(a, b + 1)})
    for n, (b, con, d, tr) in N.cells.items():
        for p, bits in (() if tr else con.items()):
            if d.get(p) == 'output' or SKIP.search(p):
                continue
            for k, x in enumerate(bits):
                s = N.src(x)
                if not s or SKIP.search(s[1]):
                    continue
                e = land.get((n, p, k)); why = None
                if e is None:
                    why = None if parts.get(n) == parts.get(s[0]) else f'{n}.{p}[{k}] from {s[0]}.{s[1]}: no entry in the lane tables'
                elif e[1] != s[3]:
                    why = f'{n}.{p}[{k}] from {s[0]}.{s[1]}: {s[3]} delay stages in the netlist, {e[1]} in the table'
                c = (n, p, k if n in N.cells and b == CTRL and p in PORTS else -1, e[0] - e[1] if e else 0, why)
                edge[s[0]].add(c); into[n].add((s[0], c))
    thru = lambda c: any(w in N.cells[c][0] for w in THRU)
    rows = []
    for n in sorted(n for n, c in N.cells.items() if c[0] == CTRL):
        # cells between: forwards from the controller and backwards from its score inputs, both through THRU cells only
        fwd, st = {n}, [n]
        while st:
            for t, *_ in edge.get(st.pop(), ()):
                if t not in fwd and thru(t):
                    fwd.add(t); st.append(t)
        first = {(s, c) for s, c in into[n] if c[1] in PORTS}; back, st = set(), []
        for s, c in first:
            if s != n and s not in back:
                back.add(s); st.append(s)
        for c in sorted(x for x in back if not thru(x)):
            raise ValueError(f'{n}: {c} ({N.cells[c][0]}) drives a score input and is no head or relay cell')
        while st:
            c = st.pop()
            for s, _ in into[c]:
                if s != n and s not in back and thru(s):
                    back.add(s); st.append(s)
        mid = fwd & back
        # a chain of foreign cells, however long, from a cell of the path back into it
        prev = {t: y for y in sorted(fwd) for t, *_ in edge.get(y, ()) if t not in fwd}; st = sorted(prev)
        for c in st:                                            # grows while it is read: breadth first
            for t, *_ in edge.get(c, ()):
                if t in back:
                    ch = [c]
                    while ch[-1] in prev:
                        ch.append(prev[ch[-1]])
                    raise ValueError(f'{n}: ' + ' <- '.join(f'{x} ({N.cells[x][0]})' for x in ch) + f' lies in the score path before {t} and is no head or relay cell')
                if t not in prev and t not in fwd:
                    prev[t] = c; st.append(t)
        use = {(y, e) for y in mid | {n} for e in edge.get(y, ()) if e[0] in mid or (e[0] == n and e[1] in PORTS)}
        bad = sorted({e[4] for _, e in use if e[4]})
        if bad:
            raise ValueError(f'{n}: {len(bad)} connections of the score path not covered: ' + '; '.join(bad[:4]))
        st, seen, got = [(n, 0)], set(), collections.defaultdict(set)
        nxt = collections.defaultdict(list)
        for y, e in use:
            nxt[y].append(e)
        while st:
            c, x = st.pop()
            for t, p, k, dl, _ in nxt[c]:
                if t == n:
                    got[p, k].add(x + dl)
                elif (t, x + dl) not in seen:
                    seen.add((t, x + dl)); st.append((t, x + dl))
                    if len(seen) > 4000:
                        raise ValueError(f'{n}: more than 4000 steps, a loop')
        for p in PORTS:
            v = set()
            for k in range(len(N.cells[n][1].get(p, ()))):
                if len(got[p, k]) != 1:
                    raise ValueError(f'{n}.{p}[{k}]: added cycles {sorted(got[p, k])}, exactly one value expected')
                v |= got[p, k]
            if len(v) != 1:
                raise ValueError(f'{n}.{p}: added cycles {sorted(v)}, exactly one value expected')
            rows.append(dict(ectl=n, port=p, partition=parts.get(n), added_now=next(iter(v))))
    return rows


if __name__ == '__main__':
    L = lambda f: json.load(open(f))
    aj, am, rl, mf, out = sys.argv[1:6]
    rows = score_paths(L(aj), L(am), [L(f) for f in [rl] + sys.argv[6:]], {k: v[0] for k, v in L(mf)['parts'].items()})
    if not rows:
        raise SystemExit('no head controller in the netlist')
    sha = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest()
    json.dump(dict(table=rl, table_sha256=sha(rl), netlist_sha256=sha(aj), asbuilt_sha256=sha(am), map_sha256=sha(mf), pad_tables={f: sha(f) for f in sys.argv[6:]}, rows=rows), open(out, 'w'), indent=1)
    print(len(rows), 'score inputs', dict(collections.Counter(f"{r['port']}:{r['added_now']}" for r in rows)))
