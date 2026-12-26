#!/usr/bin/env python3
"""pg_core_links (TOOLFIX 12-26; method of HEAD-REBUILD): supply links over hard cores whose supply pins are vertical M5 straps.

pdngen cuts the parent's M6 and M7 straps wherever the core has its own M6 / M7 wiring as obstructions, and drops the pieces
without a word: KV parents had 1.7-4 vias per 100 um on the core straps (23 on the parent's own) and stretches up to 259 um
without one.  This adds, in the free space, the missing M7 strap pieces (with block pins) and short M6 bars: V5 on the core
M5 strap, V6 on an M7 strap of the same net.  Metal only.  Then it judges every core strap and STOPS (exit 21) when one
still goes more than LIMIT um without a via from above.  `--judge-only` judges the grid as built (the old grid fails).

Input (one record per line, DBU, tab separated):
  U <dbu per um>
  C <inst> <x0> <y0> <x1> <y1>                  hard macro box
  S <net> <inst> <x0> <y0> <x1> <y1>            core supply pin shape on M5 (block frame)
  V <net> <x> <y>                               parent via from M5 up
  P <net> <x0> <y0> <x1> <y1>                   parent M7 supply wire
  O <6|7> <net|-> <x0> <y0> <x1> <y1>           metal or obstruction on M6 / M7
Output (--out): K <net> <x0> <y0> <x1> <y1> (new M7 piece), L <net> <cx> <mx> <y> (bar from the core strap at cx to M7 at mx).
"""
import argparse
import collections
import sys

STOP_RC = 21
LIMIT_UM = 50.0     # longest stretch of a core strap without a via from above (same as the pg_macro_reach warning)
# um: bar half height, spacing to other M6, spacing to other M7, wanted via pitch, longest bar, shortest new M7 piece
H, SP6, SP7, PITCH, REACH, MINPIECE, M7HALF = 0.144, 0.072, 0.096, 4.32, 18.0, 3.0, 0.144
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
    d = dict(u=1000, cores=[], straps=[], vias=collections.defaultdict(list), m7=collections.defaultdict(list), obs={6: [], 7: []})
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
        elif f[0] == "O":
            d["obs"][int(f[1])].append(tuple(map(int, f[3:7])) + (f[2],))
    return d


def upright(box, u):
    return box[3] - box[1] >= 20 * u and box[3] - box[1] > box[2] - box[0]


def coverage(d, links=()):
    """[(net, inst, strap box, via count, longest stretch without a via in DBU)] of every core strap of 20 um or more"""
    u = d["u"]
    at = collections.defaultdict(lambda: Grid(5 * u))
    for net, pts in d["vias"].items():
        for x, y in pts:
            at[net].add((x, y, x + 1, y + 1))
    for net, cx, _mx, y in links:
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


def new_m7(d):
    """missing M7 pieces over the cores, at the x positions of the parent's own M7 straps of the net, in the free intervals"""
    u = d["u"]
    sp, half, pitch = int(SP7 * u), int(M7HALF * u), int(M7PITCH * u)
    g = Grid(int(BUCKET * u))
    for q in d["obs"][7]:
        g.add(q)
    out = collections.defaultdict(list)
    for net in sorted({s[0] for s in d["straps"]}):
        phases = collections.Counter((b[0] + b[2]) // 2 % pitch for b in d["m7"].get(net, ()) if b[3] - b[1] > b[2] - b[0])
        if not phases:
            continue
        phase = phases.most_common(1)[0][0]
        done = set()
        for _inst, B in d["cores"]:
            first = phase + pitch * ((B[0] - half - phase) // pitch)
            for x in range(first, B[2] + half + pitch, pitch):
                if not B[0] - half < x < B[2] + half:
                    continue
                if (x, B[1], B[3]) in done:
                    continue
                done.add((x, B[1], B[3]))
                blocked = []
                for q in set(g.touching(x - half - sp, B[1] - sp, x + half + sp, B[3] + sp)):
                    m = 0 if q[4] == net else sp
                    blocked.append((q[1] - m, q[3] + m))
                y = B[1]
                for lo, hi in sorted(blocked) + [(B[3], B[3])]:
                    if min(lo, B[3]) - y >= MINPIECE * u:
                        out[net].append((x - half, y, x + half, min(lo, B[3])))
                    y = max(y, hi)
    return out


def solve(d):
    """(new M7 pieces {net: [box]}, links [(net, cx, mx, y)])"""
    u = d["u"]
    h, sp, pitch, reach, step = int(H * u), int(SP6 * u), int(PITCH * u), int(REACH * u), max(int(0.048 * u), 1)
    via_end = int(0.060 * u)
    pieces = new_m7(d)
    m7 = Grid(int(BUCKET * u))
    for net in set(d["m7"]) | set(pieces):
        for b in d["m7"].get(net, []) + pieces.get(net, []):
            if b[3] - b[1] > b[2] - b[0]:
                m7.add(b + (net,))
    o6 = Grid(int(BUCKET * u))
    for q in d["obs"][6]:
        o6.add(q)
    have = collections.defaultdict(lambda: Grid(5 * u))
    for net, pts in d["vias"].items():
        for x, y in pts:
            have[net].add((x, y, x + 1, y + 1))
    links = []
    for net, _inst, s in sorted(d["straps"]):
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
                hit = max((q[3] for q in o6.touching(bar[0] - sp, bar[1] - sp, bar[2] + sp, bar[3] + sp)), default=None)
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
                nxt = y + step if jump is None else (jump + sp + h + step - 1) // step * step
                y = max(y + step, min(nxt, y + pitch // 2))
    return pieces, links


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
    if not a.judge_only:
        pieces, links = solve(d)
        if a.out:
            with open(a.out, "w") as f:
                f.writelines(f"K\t{net}\t" + "\t".join(map(str, b)) + "\n" for net, bs in sorted(pieces.items()) for b in bs)
                f.writelines(f"L\t{net}\t{cx}\t{mx}\t{y}\n" for net, cx, mx, y in links)
        print(f"PG_CORE_LINKS added: {sum(map(len, pieces.values()))} M7 piece(s), {len(links)} M6 link(s)")
        bad = report(coverage(d, links), u, "after")
    for net, inst, b, vias, gap in sorted(bad, key=lambda c: -c[4])[:20]:
        print(f"PG_CORE_LINKS   STOP {inst} {net} strap x {b[0] / u:g} um y {b[1] / u:g}..{b[3] / u:g}: {vias} via(s), {gap / u:.1f} um without")
    print(f"PG_CORE_LINKS {'STOP' if bad else 'PASS'}")
    return STOP_RC if bad else 0


if __name__ == "__main__":
    sys.exit(main())
