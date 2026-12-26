"""clock_multi_driver: several equal drivers on one net of a stamped die clock tree (die_trial --tree-json).

Optional keys of a node of tree.json; a tree without them gives the same netlist as before, byte for byte:
  "drivers": [[x, y], ...]   ADDITIONAL drivers of the node's net (the node's own x y is the first driver); same meaning of x y, same cell type
  "cell": "CKINVDCx20_ASAP7_75t_R"   cell type of all drivers of the node; missing = the tree's clock cell
  "wire_um": 1.08            width of the net on the wide layers (ndr_groups(); no effect on the netlist)
A leg that needs several drivers in between is a chain of nodes; "snake" points stay single repeaters.
Names: b<id>, b<id>_p1, b<id>_p2, ...  All inputs on the node's input net, all outputs on n<id>.

  meta "inversions": 2       the number of inverting cells from the root to EVERY tap (missing: even)

check() reads the finished netlist and placement, not the nodes, so it also finds a fault of the writer."""
import re
from collections import defaultdict

INVERTING = re.compile(r"^(CK)?INV")
WIDTH_UM = {"BUFx24_ASAP7_75t_R": 1.62, "CKINVDCx16_ASAP7_75t_R": 1.62, "CKINVDCx20_ASAP7_75t_R": 2.052}
ROW_UM = 0.27
MAX_PER_ISLAND, MAX_PER_NET, MAX_SPREAD_UM = 4, 12, 130.0
KEYS = ("drivers", "cell", "wire_um")


def used(nodes):
    return any(nd.get(k) for nd in nodes.values() for k in KEYS)


def validate(nodes, site_moves=0):
    """form of the optional keys -> [finding]"""
    f = []
    for i, nd in sorted(nodes.items()):
        d = nd.get("drivers")
        if d is not None and not (isinstance(d, list) and all(isinstance(q, (list, tuple)) and len(q) == 2 and
                                  all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in q) for q in d)):
            f.append(f"node {i}: drivers must be a list of [x, y]")
        if nd.get("cell") is not None and nd["cell"] not in WIDTH_UM:
            f.append(f"node {i}: cell {nd['cell']!r} is not a die clock cell {sorted(WIDTH_UM)}")
        w = nd.get("wire_um")
        if w is not None and not (isinstance(w, (int, float)) and not isinstance(w, bool) and w > 0):
            f.append(f"node {i}: wire_um {w!r}")
        if nd.get("snake") and (nd.get("drivers") or nd.get("cell")):
            f.append(f"node {i}: snake together with drivers / cell: write the leg as nodes")
    if site_moves and used(nodes):
        f.append(f"{site_moves} nodes were moved to legal places: their additional drivers would stay behind; correct the tree")
    return f


def rows(i, nd, inst, src, out, cell):
    """-> ([netlist line], [(inst, x, y)]) of the additional drivers of node i"""
    c, p = [], []
    for k, (x, y) in enumerate(nd.get("drivers") or [], 1):
        c.append(f"  {cell} {inst}_p{k} (.A({src}), .Y({out}));")
        p.append((f"{inst}_p{k}", float(x), float(y)))
    return c, p


def islands_of(P):
    return [(c.get("name") or f"channel {i}", *c["rect_um"]) for i, c in enumerate((getattr(P, "die", None) or {}).get("channels") or [])
            if c.get("clock_channel") is True and c.get("reason") == "clock island"]


def check(verilog, place, tap_ports, islands=(), legal=None, inversions=None, spread_um=MAX_SPREAD_UM):
    """ctree.v text, [(inst, x, y)] lower-left corners, [tap port] -> [finding]"""
    cell, inp, out, by_net, loads = {}, {}, {}, defaultdict(list), defaultdict(int)
    for m in re.finditer(r"^\s+(\S+) (\S+) \(\.A\(([^()]*)\), \.Y\(([^()]*)\)\);", verilog, re.M):
        c, i, a, y = m.groups()
        cell[i], inp[i], out[i] = c, a, y
        by_net[y].append(i)
        loads[a] += 1
    asg = dict(re.findall(r"^\s+assign (\S+) = (\S+);", verilog, re.M))
    for n in asg.values():
        loads[n] += 1
    xy = {i: (x, y) for i, x, y in place}
    f = [f"{i}: in the netlist but not placed" for i in cell if i not in xy] + [f"{i}: placed but not in the netlist" for i in xy if i not in cell]
    isl_n = defaultdict(list)
    grid = defaultdict(list)
    for n, *r in islands:
        for a in range(int(r[0] // 50), int(r[2] // 50) + 1):
            for b in range(int(r[1] // 50), int(r[3] // 50) + 1):
                grid[a, b].append((n, r))
    where = {}
    for i, (x, y) in xy.items():
        if i not in cell:
            continue
        w = WIDTH_UM.get(cell[i], 1.62)
        for n, r in grid[int(x // 50), int(y // 50)]:
            if r[0] - 1e-6 <= x and x + w <= r[2] + 1e-6 and r[1] - 1e-6 <= y and y + ROW_UM <= r[3] + 1e-6:
                where[i] = n
                isl_n[n].append(i)
        if legal is not None and not legal((x, y)):
            f.append(f"{i}: place {x:g}, {y:g} is not legal")
    f += [f"island {n}: {len(v)} drivers, at most {MAX_PER_ISLAND}" for n, v in sorted(isl_n.items()) if len(v) > MAX_PER_ISLAND]
    for net, d in by_net.items():
        if not net:
            f += [f"{i}: output not connected" for i in d]
            continue
        if not loads.get(net):
            f.append(f"net {net}: no load (driver {d[0]})")
        if len(d) == 1:
            continue
        if len({inp[i] for i in d}) > 1:
            f.append(f"net {net}: drivers with different input nets {sorted({inp[i] for i in d})}")
        if len({cell[i] for i in d}) > 1:
            f.append(f"net {net}: drivers of different cell types {sorted({cell[i] for i in d})}")
        if len(d) > MAX_PER_NET:
            f.append(f"net {net}: {len(d)} drivers, at most {MAX_PER_NET}")
        q = [xy[i] for i in d if i in xy]
        s = max(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a in q for b in q) if q else 0
        if s > spread_um:
            f.append(f"net {net}: drivers {s:.1f} um apart, at most {spread_um:g}")
    f += [f"{i}: input net {n or '(none)'} has no driver" for i, n in inp.items() if n != "root" and not by_net.get(n)]
    b = defaultdict(list)                                       # overlapping cells
    for i, (x, y) in xy.items():
        w = WIDTH_UM.get(cell.get(i), 1.62)
        for a in range(int(x // 5), int((x + w) // 5) + 1):
            for c in {int(y // 5), int((y + ROW_UM) // 5)}:
                b[a, c].append((i, x, y, w))
    seen = set()
    for v in b.values():
        for k, p in enumerate(v):
            for q in v[k + 1:]:
                if p[1] < q[1] + q[3] - 1e-6 and q[1] < p[1] + p[3] - 1e-6 and abs(p[2] - q[2]) < ROW_UM - 1e-6 and (p[0], q[0]) not in seen:
                    seen.add((p[0], q[0]))
                    f.append(f"{p[0]} and {q[0]} overlap at {p[1]:g}, {p[2]:g}")
    inv = {"root": 0}

    def count(net):
        st = []
        while net not in inv:
            if net in st or not by_net.get(net):
                return None
            st.append(net)
            net = inp[by_net[net][0]]
        k = inv[net]
        for n in reversed(st):
            k += bool(INVERTING.match(cell[by_net[n][0]]))
            inv[n] = k
        return k
    for t in tap_ports:
        k = count(asg.get(t, ""))
        if k is None:
            f.append(f"tap {t}: no way back to the root")
        elif k % 2 if inversions is None else k != inversions:
            f.append(f"tap {t}: {k} inversions from the root, expected {'an even number' if inversions is None else inversions}")
    return f


def ndr_groups(nodes):
    """{wire width um: [net]} of the nodes that name one"""
    g = defaultdict(list)
    for i, nd in sorted(nodes.items()):
        if nd.get("wire_um"):
            g[float(nd["wire_um"])].append(f"n{i}")
    return dict(g)
