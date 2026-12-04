"""loopgraph.py (AUTOLOOP/CORE): netlist facts for the failing endpoints (pure; used inside openroad by or_graph.py and
in tests): start / end pin masters and locations, the start point of endpoints a report lists without one (netlist
fan-in cone), register cycles and bus widths.  Loop theory and graph shape from TIMING-FUNDAMENTAL loop_census.py + depth census:
hard cores with a known internal in->out register depth (data/core_depth.tsv) are real arcs with that many registers;
an UNKNOWN core is only in the second ("transparent") graph, so a cycle through it is labelled "unknown", never true."""
import collections
import heapq
import json
import re

CLKPIN = re.compile(r"(^|_)(clk|ck|clock)", re.I)
SEQ = ("flop", "latch", "icg")


def fold(name):
    """Bus name: escapes, yosys cell suffix and bit / generate indices stripped."""
    n = name.replace("\\", "")
    n = re.sub(r"\$_[A-Z0-9_]*?_(?=[_./$]|$)", "", n)
    n = re.sub(r"\[\d+\]", "", n)
    n = re.sub(r"^_\d+_$", "_anon_", n)
    return n


def split_pin(p):
    p = p.replace("\\", "")
    k = p.rfind("/")
    return (p[:k], p[k + 1:]) if k >= 0 else ("", p)


def read_depth(path):
    d = collections.defaultdict(dict)
    with open(path) as f:
        for ln in f:
            if ln.startswith(("#", "master\t")) or not ln.strip():
                continue
            m, _ev, i, o, k = ln.rstrip("\n").split("\t")[:5]
            key = (fold(i), fold(o))
            d[m][key] = min(int(k), d[m].get(key, 1 << 30))
    return dict(d)


class Graph:
    def __init__(self):
        self.ids = {}
        self.succ = []
        self.w = []
        self.ew = {}

    def node(self, key, weight=0):
        i = self.ids.get(key)
        if i is None:
            i = self.ids[key] = len(self.succ)
            self.succ.append([])
            self.w.append(weight)
        return i

    def edge(self, u, v, k=0):
        self.succ[u].append(v)
        if k:
            self.ew[(u, v)] = min(k, self.ew.get((u, v), 1 << 30))

    def scc(self):
        n = len(self.succ)
        index = [0] * n
        low = [0] * n
        on = bytearray(n)
        comp = [-1] * n
        st = []
        c, nc = 1, 0
        for r in range(n):
            if index[r]:
                continue
            work = [(r, 0)]
            index[r] = low[r] = c
            c += 1
            st.append(r)
            on[r] = 1
            while work:
                v, pi = work[-1]
                sv = self.succ[v]
                if pi < len(sv):
                    work[-1] = (v, pi + 1)
                    w = sv[pi]
                    if not index[w]:
                        index[w] = low[w] = c
                        c += 1
                        st.append(w)
                        on[w] = 1
                        work.append((w, 0))
                    elif on[w] and index[w] < low[v]:
                        low[v] = index[w]
                    continue
                work.pop()
                if work and low[v] < low[work[-1][0]]:
                    low[work[-1][0]] = low[v]
                if low[v] == index[v]:
                    while True:
                        w = st.pop()
                        on[w] = 0
                        comp[w] = nc
                        if w == v:
                            break
                    nc += 1
        self.comp = comp
        self.size = collections.Counter(comp)

    def on_cycle(self, s, e):
        """is there a path e ->* s (so the failing arc s -> e closes a cycle)?"""
        if self.comp[s] != self.comp[e]:
            return False
        return self.size[self.comp[e]] > 1 or e in self.succ[e]

    def min_registers(self, s, e, cap=1500000):
        """fewest registers on a cycle  s -(failing arc)-> e ->* s ; None when the search is capped."""
        c = self.comp[e]
        if s == e:
            heap = [(self.ew.get((e, v), 0) + self.w[v], v) for v in self.succ[e] if self.comp[v] == c]
        else:
            heap = [(self.w[e], e)]
        heapq.heapify(heap)
        best = {v: d for d, v in heap}
        seen = 0
        while heap:
            d, u = heapq.heappop(heap)
            if u == s:
                return d
            if d > best.get(u, d):
                continue
            seen += 1
            if seen > cap:
                return None
            for v in self.succ[u]:
                if self.comp[v] != c:
                    continue
                nd = d + self.ew.get((u, v), 0) + self.w[v]
                if nd < best.get(v, 1 << 30):
                    best[v] = nd
                    heapq.heappush(heap, (nd, v))
        return None


def build(insts, nets, macro_pins, depth, transparent):
    g = Graph()

    def nd(inst, pin, out):
        k, _m = insts[inst]
        if k == "macro":
            return g.node((inst, fold(pin), out))
        return g.node(inst, 1 if k in SEQ else 0)

    for drv, snk in nets:
        for di, dp in drv:
            if not di:
                continue
            d = nd(di, dp, True)
            for si, sp in snk:
                if si:
                    g.edge(d, nd(si, sp, False))
    for inst, pins in macro_pins.items():
        master = insts[inst][1]
        ins = sorted({fold(p) for p, out in pins if not out and not CLKPIN.search(p)})
        outs = sorted({fold(p) for p, out in pins if out})
        arcs = depth.get(master)
        if arcs is not None:
            for i in ins:
                for o in outs:
                    if (i, o) in arcs:
                        g.edge(g.node((inst, i, False)), g.node((inst, o, True)), arcs[(i, o)])
        elif transparent:
            hub = g.node((inst, "*hub*", None))
            for i in ins:
                g.edge(g.node((inst, i, False)), hub)
            for o in outs:
                g.edge(hub, g.node((inst, o, True)), 1)
    g.scc()
    return g


class Netlist:
    """insts: name -> (kind, master); nets: [(drivers, sinks)] with terminals (inst, pin), a port terminal is ("", name)."""

    def __init__(self, insts, nets):
        self.insts = insts
        self.driver = {}
        self.inputs = collections.defaultdict(list)
        for drv, snk in nets:
            if not drv:
                continue
            for s in snk:
                self.driver[s] = drv[0]
                if s[0]:
                    self.inputs[s[0]].append(s)

    def cone(self, end, cap=20000):
        """sequential / macro / port sources reaching the terminal `end` through combinational cells"""
        out, seen, todo = [], set(), [end]
        while todo and len(seen) < cap:
            d = self.driver.get(todo.pop())
            if d is None or d in seen:
                continue
            seen.add(d)
            if d[0] and self.insts[d[0]][0] == "comb":
                todo.extend(self.inputs[d[0]])
            else:
                out.append(d)
        return sorted(out)


def terminal(insts, name):
    """report pin name -> (inst, pin); ("", name) = port; None = unknown instance"""
    i, p = split_pin(name)
    if i in insts:
        return (i, p)
    if name.replace("\\", "") in insts:
        return (name.replace("\\", ""), "")
    return ("", name.replace("\\", "")) if not i else None


def describe(insts, pos, t):
    inst, pin = t
    x, y = pos(inst, pin)
    if not inst:
        return dict(port=True, inst="", pin=pin, master="", kind="port", x=x, y=y)
    k, m = insts[inst]
    return dict(port=False, inst=inst, pin=pin, master=m, kind=k if k != "comb" else "other", x=x, y=y)


def path_length(insts, pos, pts):
    """summed driver -> load manhattan distance of a reported data path (pins of one instance are not a hop)"""
    total, prev = 0.0, None
    for q in pts:
        t = terminal(insts, q["pin"])
        if t is None:
            continue
        if prev is not None and prev[0] != t[0]:
            a, b = pos(*prev), pos(*t)
            if min(a + b) >= 0:
                total += abs(a[0] - b[0]) + abs(a[1] - b[1])
        prev = t
    return total


def pick_start(net, pos, end, cands, hints):
    """one source of the cone: one a report already named for this endpoint bus, else a hard core, else the farthest"""
    hit = [c for c in cands if fold(c[0] or c[1]) in hints]
    pool = hit or [c for c in cands if c[0] and net.insts[c[0]][0] == "macro"] or cands
    e = pos(*end)

    def dist(c):
        p = pos(*c)
        return abs(p[0] - e[0]) + abs(p[1] - e[1]) if min(p + e) >= 0 else 0.0
    return max(pool, key=lambda c: (dist(c), c))


def analyse(insts, nets, macro_pins, ports, depth, records, pos, max_bfs=1500):
    """-> {"facts": {pid: {start, end, derived, cone, path_um, lt, k}}, "widths": {bus: bits}, ...}"""
    true_g = build(insts, nets, macro_pins, depth, False)
    trans_g = build(insts, nets, macro_pins, depth, True)
    net = Netlist(insts, nets)
    hints = collections.defaultdict(set)
    for r in records:
        if r.get("start"):
            t = terminal(insts, r["start"])
            if t:
                hints[fold(split_pin(r["end"])[0] or r["end"])].add(fold(t[0] or t[1]))
    facts, cache, nbfs, unknown, missing, cones = {}, {}, 0, set(), 0, {}
    for r in records:
        end = terminal(insts, r["end"])
        if end is None:
            missing += 1
            continue
        derived, cone_buses = False, []
        start = terminal(insts, r["start"]) if r.get("start") else None
        if start is not None and start[0] and insts[start[0]][0] == "macro" and start[1] in ("", "clk", "ck", "CLK"):
            start = None
        if start is None:
            c = cones[end] = cones.get(end) or net.cone(end)
            if not c:
                missing += 1
                continue
            start = pick_start(net, pos, end, c, hints.get(fold(end[0] or end[1]), set()))
            derived = True
            cone_buses = sorted({fold(i + "." + p) if i and insts[i][0] == "macro" else fold(i or p) for i, p in c})[:20]
        sd, ed = describe(insts, pos, start), describe(insts, pos, end)
        res = dict(start=sd, end=ed, derived=derived, cone=cone_buses, lt=False, k=None,
                   path_um=round(path_length(insts, pos, r["pts"]), 1) if r.get("pts") else None)
        if start[0] and end[0]:
            sm, em = insts[start[0]][0] == "macro", insts[end[0]][0] == "macro"
            sk = (start[0], fold(start[1]), True) if sm else start[0]
            ek = (end[0], fold(end[1]), False) if em else end[0]
            for g, label in ((true_g, True), (trans_g, "unknown")):
                s, e = g.ids.get(sk), g.ids.get(ek)
                if s is None or e is None or not g.on_cycle(s, e):
                    continue
                res["lt"] = label
                if label is True:
                    ck = (fold(start[0]), fold(start[1]) if sm else "", fold(end[0]), fold(end[1]) if em else "")
                    if ck not in cache and nbfs < max_bfs:
                        nbfs += 1
                        cache[ck] = g.min_registers(s, e)
                    res["k"] = cache.get(ck)
                break
            if res["lt"] == "unknown":
                for t in (start, end):
                    k, m = insts[t[0]]
                    if k == "macro" and m not in depth:
                        unknown.add(m)
        facts[r["pid"]] = res
    widths = collections.Counter()
    for name, (k, _m) in insts.items():
        if k in SEQ:
            widths[fold(name)] += 1
    for name in ports:
        widths[fold(name)] += 1
    for inst, pins in macro_pins.items():
        for pin, _out in pins:
            widths[fold(inst) + "." + fold(pin)] += 1
    # a replicated instance folds to one name: the width is the sum over its replicas
    masters = sorted({m for k, m in insts.values() if k == "macro"})
    return dict(facts=facts, widths=dict(widths), macro_masters=masters, masters_without_depth=[m for m in masters if m not in depth],
                unknown_on_failing=sorted(unknown), unmatched_endpoints=missing, bfs=nbfs)


def write(res, path):
    with open(path, "w") as f:
        json.dump(res, f, separators=(",", ":"), sort_keys=True)
