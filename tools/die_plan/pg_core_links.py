#!/usr/bin/env python3
"""pg_core_links (TOOLFIX 12-26; method of HEAD-REBUILD): supply links over hard cores whose supply pins are vertical M5 straps.

pdngen cuts the parent's M6 and M7 straps wherever the core has its own M6 / M7 wiring as obstructions, and drops the pieces
without a word: KV parents had 1.7-4 vias per 100 um on the core straps (23 on the parent's own) and stretches up to 259 um
without one.  This adds, in the free space, the missing M7 strap pieces (with block pins) and short M6 bars: V5 on the core
M5 strap, V6 on an M7 strap of the same net.  Metal only.  Then it judges every core strap and STOPS (exit 21) when one
still goes too far without a via from above (see verdict()).  `--judge-only` judges the grid as built (the old grid fails).

Input (one record per line, DBU, tab separated):
  U <dbu per um>
  C <inst> <x0> <y0> <x1> <y1>                  hard macro box
  S <net> <inst> <x0> <y0> <x1> <y1>            core supply pin shape on M5 (block frame)
  V <net> <x> <y>                               parent via from M5 up
  P <net> <x0> <y0> <x1> <y1>                   parent M7 supply wire
  W <5|6> <net> <x0> <y0> <x1> <y1>             parent M5 / M6 supply wire
  X <net> <x> <y>                               parent via M6 - M7
  O <6|7> <net|-> <x0> <y0> <x1> <y1>           metal or obstruction on M6 / M7
Output (--out): K <net> <x0> <y0> <x1> <y1> (new M7 piece), L <net> <cx> <mx> <y> (bar from the core strap at cx to M7 at mx),
T <net> <ax> <bx> <y> (M6 bar with a V6 at both ends: feeds an M7 piece from a fed one), Y <net> <x> <y> (V6 on a new piece
where it crosses a parent M6 strap).

FED means: connected, through parent and added metal only (never through a core), to the largest M5/M6/M7 supply network of
the net.  Only links onto fed M7 are made and counted, an added piece that cannot be fed is not added, and the result is
re-judged from the shapes: any added M7 piece or M6 bar that is not fed stops the step.
"""
import argparse
import collections
import sys

STOP_RC = 21
LIMIT_UM = 50.0     # longest stretch of a core strap without a via from above (same as the pg_macro_reach warning)
HARD_UM, MAX_SHORT = 150.0, 0.01    # no strap over HARD_UM, and at most this share of the straps over LIMIT_UM
# um: bar half height, spacing to other M6, spacing to other M7, wanted via pitch, longest bar, shortest new M7 piece
H, SP6, SP7, PITCH, REACH, MINPIECE, M7HALF = 0.144, 0.072, 0.096, 4.32, 45.0, 3.0, 0.144
M7PITCH, BUCKET = 8.64, 4.0


class Grid:
    """boxes bucketed on a square grid"""

    def __init__(self, size):
        self.size, self.cells = size, collections.defaultdict(list)

    def add(self, box):
        s = self.size
        for x in range(box[0] // s, box[2] // s + 1):
            for y in range(box[1] // s, box[3] // s + 1):
                self.cells[(x, y)].append(box)

    def touching(self, x0, y0, x1, y1):
        """boxes that overlap the open window (each may be returned more than once)"""
        s = self.size
        for x in range(x0 // s, x1 // s + 1):
            for y in range(y0 // s, y1 // s + 1):
                for q in self.cells.get((x, y), ()):
                    if q[0] < x1 and q[2] > x0 and q[1] < y1 and q[3] > y0:
                        yield q


def parse(lines):
    d = dict(u=1000, cores=[], straps=[], vias=collections.defaultdict(list), m7=collections.defaultdict(list), obs={6: [], 7: []},
             w={5: collections.defaultdict(list), 6: collections.defaultdict(list)}, x=collections.defaultdict(list))
    for line in lines:
        f = line.rstrip("\n").split("\t")
        if f[0] == "U":
            d["u"] = int(f[1])
        elif f[0] == "C":
            d["cores"].append((f[1], tuple(map(int, f[2:6]))))
        elif f[0] == "S":
            d["straps"].append((f[1], f[2], tuple(map(int, f[3:7]))))
        elif f[0] == "V":
            d["vias"][f[1]].append((int(f[2]), int(f[3])))
        elif f[0] == "P":
            d["m7"][f[1]].append(tuple(map(int, f[2:6])))
        elif f[0] == "W":
            d["w"][int(f[1])][f[2]].append(tuple(map(int, f[3:7])))
        elif f[0] == "X":
            d["x"][f[1]].append((int(f[2]), int(f[3])))
        elif f[0] == "O":
            d["obs"][int(f[1])].append(tuple(map(int, f[3:7])) + (f[2],))
    return d


def upright(box, u):
    return box[3] - box[1] >= 20 * u and box[3] - box[1] > box[2] - box[0]


EMPTY = dict(k={}, l=[], t=[], y=[])


class Net:
    """connectivity of the parent's and the added supply metal of one net (M5, M6, M7); .fed(layer, box) after build"""

    def __init__(self, d, net, add):
        u, self.u = d["u"], d["u"]
        h, via = int(H * u), int(0.060 * u)
        self.boxes, self.par = [], []
        self.g = {n: Grid(int(BUCKET * u)) for n in (5, 6, 7)}
        for layer, shapes in ((5, d["w"][5].get(net, [])), (6, d["w"][6].get(net, [])), (7, d["m7"].get(net, []))):
            for b in shapes:
                self.node(layer, b)
        for x, y in d["vias"].get(net, []):
            self.via(5, 6, x, y)
        for x, y in d["x"].get(net, []):
            self.via(6, 7, x, y)
        for b in add["k"].get(net, []):
            self.node(7, b)
        for n, cx, mx, y in add["l"]:
            if n == net:
                self.node(6, (min(cx, mx) - h, y - h, max(cx, mx) + h, y + h))
                self.via(6, 7, mx, y)
        for n, ax, bx, y in add["t"]:
            if n == net:
                self.node(6, (min(ax, bx) - h, y - h, max(ax, bx) + h, y + h))
                self.via(6, 7, ax, y)
                self.via(6, 7, bx, y)
        for n, x, y in add["y"]:
            if n == net:
                self.via(6, 7, x, y)
        size = collections.Counter()
        for i, (layer, b) in enumerate(self.boxes):
            if layer != 5:
                size[self.root(i)] += max(b[2] - b[0], b[3] - b[1])
        self.main = size.most_common(1)[0][0] if size else None
        del via

    def root(self, i):
        par = self.par
        while par[i] != i:
            par[i] = par[par[i]]
            i = par[i]
        return i

    def join(self, i, j):
        self.par[self.root(i)] = self.root(j)

    def node(self, layer, b):
        i = len(self.boxes)
        self.boxes.append((layer, b))
        self.par.append(i)
        for q in list(self.g[layer].touching(b[0] - 1, b[1] - 1, b[2] + 1, b[3] + 1)):
            self.join(i, q[4])
        self.g[layer].add(b + (i,))
        return i

    def at(self, layer, x, y):
        return [q[4] for q in self.g[layer].touching(x - 1, y - 1, x + 1, y + 1)]

    def via(self, lo, hi, x, y):
        ids = self.at(lo, x, y), self.at(hi, x, y)
        if ids[0] and ids[1]:
            for i in ids[0] + ids[1]:
                self.join(i, ids[0][0])

    def fed(self, i):
        return self.main is not None and self.root(i) == self.root(self.main)

    def fed_at(self, layer, x, y):
        return any(self.fed(i) for i in self.at(layer, x, y))


def nets_of(d, add):
    return {n: Net(d, n, add) for n in {s[0] for s in d["straps"]}}


def coverage(d, add=EMPTY):
    """[(net, inst, strap box, fed via count, longest stretch without a fed via in DBU)] of every core strap of 20 um or more"""
    u = d["u"]
    nets = nets_of(d, add)
    at = collections.defaultdict(lambda: Grid(5 * u))
    for net, nt in nets.items():
        for x, y in d["vias"].get(net, []):
            if nt.fed_at(6, x, y):
                at[net].add((x, y, x + 1, y + 1))
        for n, cx, mx, y in add["l"]:
            if n == net and nt.fed_at(7, mx, y):
                at[net].add((cx, y, cx + 1, y + 1))
    out = []
    for net, inst, b in d["straps"]:
        if max(b[2] - b[0], b[3] - b[1]) < 20 * u:
            continue
        ver = b[3] - b[1] >= b[2] - b[0]
        ys = sorted({(q[1] if ver else q[0]) for q in at[net].touching(b[0] - 1, b[1] - 1, b[2], b[3])})
        ends = [b[1] if ver else b[0]] + ys + [b[3] if ver else b[2]]
        out.append((net, inst, b, len(ys), max(q - p for p, q in zip(ends, ends[1:]))))
    return out


def floating(d, add):
    """added M7 pieces and M6 bars that are not fed (must be none)"""
    u = d["u"]
    nets = nets_of(d, add)
    bad = []
    for net, bs in add["k"].items():
        bad += [("M7", net, b) for b in bs if not nets[net].fed_at(7, (b[0] + b[2]) // 2, b[1] + 1)]
    for net, cx, mx, y in add["l"]:
        if not nets[net].fed_at(6, mx, y):
            bad.append(("M6", net, (cx, y, mx, y)))
    for net, ax, bx, y in add["t"]:
        if not nets[net].fed_at(6, ax, y):
            bad.append(("M6", net, (ax, y, bx, y)))
    del u
    return bad


def new_m7(d):
    """free M7 intervals at the x positions of the parent's own M7 straps of the net, over the cores and on to the far end of the
    column (a piece that leaves the core can meet the parent's metal there)"""
    u = d["u"]
    sp, half, pitch = int(SP7 * u), int(M7HALF * u), int(M7PITCH * u)
    g = Grid(int(BUCKET * u))
    for q in d["obs"][7]:
        g.add(q)
    out = collections.defaultdict(list)
    every = [b for bs in d["m7"].values() for b in bs] + [B for _i, B in d["cores"]]
    y0, y1 = min(b[1] for b in every), max(b[3] for b in every)
    for net in sorted({s[0] for s in d["straps"]}):
        phases = collections.Counter((b[0] + b[2]) // 2 % pitch for b in d["m7"].get(net, ()) if b[3] - b[1] > b[2] - b[0])
        if not phases:
            continue
        phase = phases.most_common(1)[0][0]
        columns = set()
        for _inst, B in d["cores"]:
            first = phase + pitch * ((B[0] - half - phase) // pitch)
            columns.update(x for x in range(first, B[2] + half + pitch, pitch) if B[0] - half < x < B[2] + half)
        for x in sorted(columns):
            blocked = []
            for q in set(g.touching(x - half - sp, y0 - sp, x + half + sp, y1 + sp)):
                m = 0 if q[4] == net else sp
                blocked.append((q[1] - m, q[3] + m))
            y = y0
            for lo, hi in sorted(blocked) + [(y1, y1)]:
                if min(lo, y1) - y >= MINPIECE * u:
                    out[net].append((x - half, y, x + half, min(lo, y1)))
                y = max(y, hi)
    return out


def solve_all(d, rounds=6):
    """solve; while a strap stays over the limit, solve again with the short ones first (bars of the two nets compete for M6 rows)"""
    first, best = set(), None
    for _ in range(rounds):
        add = solve(d, first)
        short = {(net, inst, b) for net, inst, b, _v, gap in coverage(d, add) if gap > LIMIT_UM * d["u"]}
        if best is None or len(short) < best[0]:
            best = len(short), add
        if not short or short <= first:
            break
        first |= short
    return best[1]


def m7_upright(b):
    return b[3] - b[1] > b[2] - b[0]


def feed_pieces(d, o6):
    """(add, fed M7 boxes): every new piece that can be fed, by abutment, a V6 on a crossing parent M6 strap, or an M6 tie from
    a fed M7 (repeated while anything new gets fed); the others are dropped"""
    u = d["u"]
    h, sp, reach, step = int(H * u), int(SP6 * u), int(REACH * u), max(int(0.048 * u), 1)
    via_end = int(0.060 * u)
    pieces = new_m7(d)
    add = dict(k=collections.defaultdict(list), l=[], t=[], y=[])
    fed = []
    for net in sorted({s[0] for s in d["straps"]}):
        base = Net(d, net, EMPTY)
        good = [b for b in d["m7"].get(net, []) if m7_upright(b) and base.fed_at(7, (b[0] + b[2]) // 2, (b[1] + b[3]) // 2)]
        todo = []
        for b in pieces.get(net, []):
            x = (b[0] + b[2]) // 2
            # touching the parent's own fed M7 of this column
            touch = any(q[1] <= b[3] and q[3] >= b[1] and q[0] < b[2] and q[2] > b[0] for q in good)
            cross = []
            for q in base.g[6].touching(b[0], b[1], b[2], b[3]):
                y = (q[1] + q[3]) // 2
                if base.fed(q[4]) and q[0] <= x - h and q[2] >= x + h and b[1] + h <= y <= b[3] - h:
                    cross.append(y)
            if touch or cross:
                add["k"][net].append(b)
                add["y"] += [(net, x, y) for y in sorted(set(cross))]
                good.append(b)
            else:
                todo.append(b)
        grid = Grid(int(BUCKET * u))
        for b in good:
            grid.add(b)
        more = True
        while more and todo:
            more, rest = False, []
            for b in todo:
                x, tie = (b[0] + b[2]) // 2, None
                near = sorted(set(grid.touching(x - reach, b[1], x + reach, b[3])),
                              key=lambda q: (abs((q[0] + q[2]) // 2 - x), q))
                for m in near:
                    mx = (m[0] + m[2]) // 2
                    y = (max(b[1], m[1]) + h + via_end + step - 1) // step * step
                    while mx != x and y <= min(b[3], m[3]) - h - via_end:
                        bar = (min(x, mx) - h, y - h, max(x, mx) + h, y + h)
                        hit = max((q[3] for q in o6.touching(bar[0] - sp, bar[1] - sp, bar[2] + sp, bar[3] + sp)), default=None)
                        if hit is None:
                            tie = (mx, y, bar)
                            break
                        y = (hit + sp + h + step - 1) // step * step
                    if tie:
                        break
                if tie:
                    add["k"][net].append(b)
                    add["t"].append((net, x, tie[0], tie[1]))
                    o6.add(tie[2] + (net,))
                    grid.add(b)
                    good.append(b)
                    more = True
                else:
                    rest.append(b)
            todo = rest
        fed += [b + (net,) for b in good]
    return add, fed


def solve(d, first=()):
    """dict(k={net: [new M7 piece]}, l=[(net, cx, mx, y)] links, t=[ties], y=[V6 on a crossing M6 strap])"""
    u = d["u"]
    h, sp, pitch, reach, step = int(H * u), int(SP6 * u), int(PITCH * u), int(REACH * u), max(int(0.048 * u), 1)
    via_end = int(0.060 * u)
    o6 = Grid(int(BUCKET * u))
    for q in d["obs"][6]:
        o6.add(q)
    add, fed = feed_pieces(d, o6)
    m7 = Grid(int(BUCKET * u))
    for b in fed:
        m7.add(b)
    have = collections.defaultdict(lambda: Grid(5 * u))
    for net, pts in d["vias"].items():
        for x, y in pts:
            have[net].add((x, y, x + 1, y + 1))
    links = []
    for net, _inst, s in sorted(d["straps"], key=lambda t: (t not in first, t)):     # `first`: straps that fell short last time
        if not upright(s, u):
            continue
        cx = (s[0] + s[2]) // 2
        near = sorted({q for q in m7.touching(cx - reach, s[1], cx + reach, s[3]) if q[4] == net},
                      key=lambda q: (abs((q[0] + q[2]) // 2 - cx), q))
        old = sorted({q[1] for q in have[net].touching(s[0] - 1, s[1] - 1, s[2], s[3])})
        y = (s[1] + h + via_end + step - 1) // step * step
        last = s[1] - pitch
        while y <= s[3] - h - via_end:
            while old and old[0] <= y:
                last = max(last, old.pop(0))
            if y - last < pitch // 2 or (old and old[0] - y < pitch // 2):
                y += step
                continue
            found, jump = None, None
            for m in near:
                mx = (m[0] + m[2]) // 2
                if not m[1] + h + via_end <= y <= m[3] - h - via_end:
                    continue
                bar = (min(cx, mx) - h, y - h, max(cx, mx) + h, y + h)
                hit = None
                for q in o6.touching(bar[0] - sp, bar[1] - sp, bar[2] + sp, bar[3] + sp):
                    if q[4] == net and q[1] == bar[1] and q[3] == bar[3]:
                        continue                                  # a bar of this net on the same row: one piece of metal
                    # the next row worth trying: the row of an own-net bar ahead (join it), else past the blocker
                    own = q[4] == net and q[3] - q[1] == 2 * h and q[1] + h > y
                    to = q[1] + h - sp - h if own else q[3]
                    hit = to if hit is None else max(hit, to)
                if hit is None:
                    found = (mx, bar)
                    break
                jump = hit if jump is None else min(jump, hit)
            if found:
                links.append((net, cx, found[0], y))
                o6.add(found[1] + (net,))
                last = y
                y += pitch
            else:
                nxt = y + step if jump is None else (jump + sp + h + step - 1) // step * step      # own-net row: to + sp + h
                y = max(y + step, min(nxt, y + pitch // 2))
    add["l"] = links
    return add


def verdict(cov, u):
    """(stop?, reason): STOP when a strap goes more than HARD_UM without a fed via, or more than MAX_SHORT of the straps go more
    than LIMIT_UM.  The allowance is for straps the core's own M6 wiring leaves almost no row for (measured: 2 of 688 on kv3_pc)."""
    over = [c for c in cov if c[4] > LIMIT_UM * u]
    hard = [c for c in over if c[4] > HARD_UM * u]
    return (bool(hard) or len(over) > MAX_SHORT * len(cov),
            f"{len(over)} of {len(cov)} strap(s) over {LIMIT_UM:g} um (allowed {MAX_SHORT:.0%}), {len(hard)} over {HARD_UM:g} um (allowed 0)")


def report(cov, u, tag):
    n = len(cov)
    length = sum(max(b[2] - b[0], b[3] - b[1]) for _n, _i, b, _v, _g in cov) / u
    vias = sum(c[3] for c in cov)
    worst = max(cov, key=lambda c: c[4])
    bad = [c for c in cov if c[4] > LIMIT_UM * u]
    print(f"PG_CORE_LINKS {tag}: {n} core straps, {vias / length * 100 if length else 0:.2f} vias/100um, longest stretch without a via "
          f"{worst[4] / u:.1f} um ({worst[1]} {worst[0]}), {len(bad)} strap(s) over {LIMIT_UM:g} um")
    return bad


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("dump", help="geometry file or - for stdin")
    ap.add_argument("--out", help="shapes to add")
    ap.add_argument("--judge-only", action="store_true")
    a = ap.parse_args(argv)
    with (sys.stdin if a.dump == "-" else open(a.dump)) as f:
        d = parse(f)
    cov = coverage(d)
    if not cov:
        print("PG_CORE_LINKS PASS: no hard core with M5 supply straps")
        if a.out:
            open(a.out, "w").close()
        return 0
    u = d["u"]
    bad = report(cov, u, "as built")
    loose, add = [], EMPTY
    if not a.judge_only:
        add = solve_all(d)
        if a.out:
            with open(a.out, "w") as f:
                f.writelines(f"K\t{net}\t" + "\t".join(map(str, b)) + "\n" for net, bs in sorted(add["k"].items()) for b in bs)
                for key, tag in (("t", "T"), ("y", "Y"), ("l", "L")):
                    f.writelines(tag + "\t" + "\t".join(map(str, r)) + "\n" for r in dict.fromkeys(add[key]))
        print(f"PG_CORE_LINKS added: {sum(map(len, add['k'].values()))} M7 piece(s), {len(add['t'])} M6 tie(s), {len(add['y'])} "
              f"V6 on parent straps, {len(add['l'])} M6 link(s)")
        bad = report(coverage(d, add), u, "after")
        loose = floating(d, add)
        for layer, net, box in loose[:10]:
            print(f"PG_CORE_LINKS   FLOATING {layer} {net} at {[v / u for v in box]}")
        print(f"PG_CORE_LINKS added metal not connected to the parent grid: {len(loose)}")
    for net, inst, b, vias, gap in sorted(bad, key=lambda c: -c[4])[:20]:
        print(f"PG_CORE_LINKS   SHORT-FED {inst} {net} strap x {b[0] / u:g} um y {b[1] / u:g}..{b[3] / u:g}: {vias} via(s), {gap / u:.1f} um without")
    stop, why = verdict(coverage(d, add) if not a.judge_only else cov, u)
    stop = stop or bool(loose)
    print(f"PG_CORE_LINKS {'STOP' if stop else 'PASS'}: {why}")
    return STOP_RC if stop else 0


if __name__ == "__main__":
    sys.exit(main())
