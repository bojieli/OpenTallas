#!/usr/bin/env python3
"""ectl_score_paths.py ELAB_ASBUILT.json ASBUILT.json LANDING.json MAP_BINDER2.json OUT.json PAD_TABLE.json [..]
Added cycles from the tile / epoch outputs of every head controller (qkd_ectl3_kiss_st) through its heads back to each score input s0..s3, read from the
bound netlist: landed cycles of the plan minus cycles of the netlist, 0 inside a partition.  Input of ectl_values.py (HXK = 15 + this + the type's own
relay_depth).  LANDING = r8_landing of the plan; the pad tables (vport_pads, pv_col_pads, pv_v_pads) replace the landing of their bits.
Stops when a score input is reached with two different sums or not at all."""
import collections, hashlib, json, re, sys
CTRL, PORTS = 'qkd_ectl3_kiss_st', ('s0', 's1', 's2', 's3')
SKIP = re.compile(r'(^|_)(rst|reset|por|ck|clk)', re.I)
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
    N = Net(elab, asbuilt); land = {}; edge = collections.defaultdict(set)
    for t in tables:
        for m in t['members']:
            for a, b in m['sink_bits']:
                land.update({(m['sink'], m['sink_port'], k): m['landed'] - m['asbuilt'] for k in range(a, b + 1)})
    for n, (b, con, d, tr) in N.cells.items():
        for p, bits in (() if tr else con.items()):
            if d.get(p) == 'output' or SKIP.search(p):
                continue
            for k, x in enumerate(bits):
                s = N.src(x)
                if not s or SKIP.search(s[1]):
                    continue
                dl = land.get((n, p, k))
                if dl is None and parts.get(n) == parts.get(s[0]):
                    dl = 0
                if dl is not None:                      # a crossing without an entry is no edge: the port is then not reached and stops below
                    edge[s[0]].add((n, p, dl))
    rows = []
    for n in sorted(n for n, c in N.cells.items() if c[0] == CTRL):
        st, seen, got = [(n, 0)], set(), collections.defaultdict(set)
        while st:
            c, x = st.pop()
            for t, p, dl in edge.get(c, ()):
                if t == n:
                    if p in PORTS:
                        got[p].add(x + dl)
                elif any(w in N.cells[t][0] for w in THRU) and (t, x + dl) not in seen:
                    seen.add((t, x + dl)); st.append((t, x + dl))
                    if len(seen) > 4000:
                        raise ValueError(f'{n}: more than 4000 steps, a loop')
        for p in PORTS:
            if len(got[p]) != 1:
                raise ValueError(f'{n}.{p}: added cycles {sorted(got[p])}, exactly one value expected')
            rows.append(dict(ectl=n, port=p, partition=parts.get(n), added_now=next(iter(got[p]))))
    return rows


if __name__ == '__main__':
    L = lambda f: json.load(open(f))
    aj, am, rl, mf, out = sys.argv[1:6]
    rows = score_paths(L(aj), L(am), [L(f) for f in [rl] + sys.argv[6:]], {k: v[0] for k, v in L(mf)['parts'].items()})
    if not rows:
        raise SystemExit('no head controller in the netlist')
    json.dump(dict(table=rl, table_sha256=hashlib.sha256(open(rl, 'rb').read()).hexdigest(), rows=rows), open(out, 'w'), indent=1)
    print(len(rows), 'score inputs', dict(collections.Counter(f"{r['port']}:{r['added_now']}" for r in rows)))
