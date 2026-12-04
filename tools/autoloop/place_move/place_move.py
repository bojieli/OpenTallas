#!/usr/bin/env python3
"""place_move.py -- AUTOLOOP RESEAT for non-pad register pairs and unseated cones: netlist-preserving, slack-aware
re-placement of the cells on failing paths (positions only, 0 cycles).  Driven by place_move.tcl inside OpenROAD.

    place_move.py DUMP MOVES [--margin PS] [--max-move UM] [--k PS_PER_UM] [--lq UM] [--sweeps N]

DUMP (tab separated):  O w h                         outline (um)
                       I name x y kind movable       kind comb|seq|fixed (macro, port, FIRM = fixed, movable 0)
                       M x0 y0 x1 y1                 macro rectangle (no cell is moved into one)
                       E driver load slack_ps        one driver -> one load pin; slack = worst setup slack at that load pin
MOVES: name x y (um), only the moved cells.

Model (first order, deltas only; the caller re-times with real STA and keeps a move set only on measured gain):
  edge delay d(L) = k L (1 + L/lq), L = Manhattan distance of the two cell centres.
  A moved cell changes the delay of its edges; through combinational cells the change travels forward (arrival) and
  backward (required), reduced by how far each pin is from critical.  Flop / fixed ends absorb it.  So every moved cell
  is judged by the slack of its incoming AND its outgoing connections, never pulled to one side.
Objective: sum over edges of max(0, margin - slack)^2, plus a small movement cost.  Coordinate descent; a sweep that does
not lower the objective is undone and the step halved.
"""
import argparse
import re
import math
import sys

INF = 1e29
# cells the flow placed for a purpose: hold delay cells and timing repeaters keep their seats (measured t12 CTS: moving 53 hold
# buffers alone took TNS -2870 -> -14583; repeaters -> -5879; logic cells alone -> -2581)
PURPOSE = re.compile(r'^(hold|place|wire|fanout|load_slew|rebuffer|split|max_)')


class Graph:
    def __init__(self, k=0.4, lq=100.0, margin=0.0, max_move=400.0, move_cost=0.05):
        self.k, self.lq, self.margin, self.max_move, self.move_cost = k, lq, margin, max_move, move_cost
        self.outline = (1e9, 1e9)
        self.macros = []
        self.pos, self.kind, self.mov = {}, {}, {}
        self.edges = []                     # [driver, load, slack]

    def read(self, lines):
        for line in lines:
            f = line.rstrip('\n').split('\t')
            if f[0] == 'O':
                self.outline = (float(f[1]), float(f[2]))
            elif f[0] == 'M':
                self.macros.append(tuple(float(v) for v in f[1:5]))
            elif f[0] == 'I':
                self.pos[f[1]] = (float(f[2]), float(f[3]))
                self.kind[f[1]] = f[4]
                self.mov[f[1]] = f[5] == '1' and f[4] != 'fixed'
            elif f[0] == 'E':
                s = float(f[3])
                self.edges.append([f[1], f[2], s if s < INF else INF])
        return self

    def prepare(self):
        self.edges = [e for e in self.edges if e[0] in self.pos and e[1] in self.pos]
        self.inn = {n: [] for n in self.pos}
        self.out = {n: [] for n in self.pos}
        for i, (u, v, _) in enumerate(self.edges):
            self.out[u].append(i)
            self.inn[v].append(i)
        self.start = dict(self.pos)
        self.l0 = [self.length(i) for i in range(len(self.edges))]
        # criticality gap of each edge among the inputs of its load / the loads of its driver
        self.gin, self.gout = [0.0] * len(self.edges), [0.0] * len(self.edges)
        for n in self.pos:
            for lst, gap in ((self.inn[n], self.gin), (self.out[n], self.gout)):
                fin = [self.edges[i][2] for i in lst if self.edges[i][2] < INF]
                lo = min(fin) if fin else INF
                for i in lst:
                    s = self.edges[i][2]
                    gap[i] = s - lo if s < INF else INF
        self.order = self.topo()
        return self

    def topo(self):
        """combinational order (flops and fixed cells cut the graph); cells in a loop keep their input order"""
        deg = {n: sum(1 for i in self.inn[n] if self.kind[self.edges[i][0]] == 'comb') if self.kind[n] == 'comb' else 0
               for n in self.pos}
        q = [n for n in self.pos if not deg[n]]
        done = set(q)
        for n in q:
            if self.kind[n] != 'comb':
                continue
            for i in self.out[n]:
                v = self.edges[i][1]
                if self.kind[v] == 'comb' and v not in done:
                    deg[v] -= 1
                    if not deg[v]:
                        done.add(v)
                        q.append(v)
        # sources that are not comb feed comb loads without counting; append what is left
        return q + [n for n in self.pos if n not in done]

    # ------------------------------------------------------------------ delays
    def d(self, length):
        return self.k * length * (1.0 + length / self.lq)

    def length(self, i, at=None, p=None):
        u, v, _ = self.edges[i]
        a = p if at == u else self.pos[u]
        b = p if at == v else self.pos[v]
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    def delta(self, i, at=None, p=None):
        return self.d(self.length(i, at, p)) - self.d(self.l0[i])

    def sta(self):
        """-> (dA of every cell output, dR (tightening) of every cell's inputs)"""
        da = {n: 0.0 for n in self.pos}
        dr = {n: 0.0 for n in self.pos}
        for n in self.order:
            if self.kind[n] == 'comb':
                v = [da[self.edges[i][0]] + self.delta(i) - self.gin[i] for i in self.inn[n] if self.gin[i] < INF]
                da[n] = max(v) if v else 0.0
        for n in reversed(self.order):
            if self.kind[n] == 'comb':
                v = [self.delta(i) + dr[self.edges[i][1]] - self.gout[i] for i in self.out[n] if self.gout[i] < INF]
                dr[n] = max(v) if v else 0.0
        return da, dr

    def slacks(self, da=None, dr=None):
        if da is None:
            da, dr = self.sta()
        return [s - da[u] - self.delta(i) - dr[v] if s < INF else INF for i, (u, v, s) in enumerate(self.edges)]

    def objective(self, sl=None):
        sl = self.slacks() if sl is None else sl
        o = sum((self.margin - s) ** 2 for s in sl if s < self.margin)
        return o + self.move_cost * sum(abs(p[0] - self.start[n][0]) + abs(p[1] - self.start[n][1]) for n, p in self.pos.items())

    # ------------------------------------------------------------------ one cell
    def local(self, n, p, da, dr):
        """penalty of cell n's own connections with n at p: both sides"""
        comb = self.kind[n] == 'comb'
        a_out = q_in = 0.0
        if comb:
            v = [da[self.edges[i][0]] + self.delta(i, n, p) - self.gin[i] for i in self.inn[n] if self.gin[i] < INF]
            a_out = max(v) if v else 0.0
            v = [self.delta(i, n, p) + dr[self.edges[i][1]] - self.gout[i] for i in self.out[n] if self.gout[i] < INF]
            q_in = max(v) if v else 0.0
        cost = 0.0
        for i in self.inn[n]:
            u, _, s = self.edges[i]
            if s < INF:
                new = s - da[u] - self.delta(i, n, p) - q_in
                if new < self.margin:
                    cost += (self.margin - new) ** 2
        for i in self.out[n]:
            _, v, s = self.edges[i]
            if s < INF:
                new = s - a_out - self.delta(i, n, p) - dr[v]
                if new < self.margin:
                    cost += (self.margin - new) ** 2
        s0 = self.start[n]
        return cost + self.move_cost * (abs(p[0] - s0[0]) + abs(p[1] - s0[1])), a_out, q_in

    def legal(self, n, p):
        x, y = p
        s0 = self.start[n]
        if not (0.0 <= x <= self.outline[0] and 0.0 <= y <= self.outline[1]):
            return False
        if abs(x - s0[0]) + abs(y - s0[1]) > self.max_move:
            return False
        return not any(m[0] < x < m[2] and m[1] < y < m[3] for m in self.macros)

    def candidates(self, n, step):
        x, y = self.pos[n]
        nb = [self.pos[self.edges[i][0]] for i in self.inn[n]] + [self.pos[self.edges[i][1]] for i in self.out[n]]
        c = [(x + step, y), (x - step, y), (x, y + step), (x, y - step)]
        if nb:
            xs, ys = sorted(q[0] for q in nb), sorted(q[1] for q in nb)
            mx, my = xs[len(xs) // 2], ys[len(ys) // 2]
            c.append((mx, my))
            c.append((sum(xs) / len(xs), sum(ys) / len(ys)))
            c.append(((xs[0] + xs[-1]) / 2.0, (ys[0] + ys[-1]) / 2.0))
            for qx, qy in [(mx, my)] + nb[:8]:
                dist = abs(qx - x) + abs(qy - y)
                if dist > 0:
                    f = min(1.0, step / dist)
                    c.append((x + (qx - x) * f, y + (qy - y) * f))
        return [p for p in c if self.legal(n, p)]

    def solve(self, sweeps=60, step=80.0, min_step=2.0):
        movable = [n for n in self.order if self.mov[n]]
        best = self.objective()
        for k in range(sweeps):
            if step < min_step:
                break
            da, dr = self.sta()
            saved = dict(self.pos)
            changed = 0
            seq = movable if k % 2 == 0 else movable[::-1]
            for n in seq:
                here = self.local(n, self.pos[n], da, dr)
                if here[0] <= self.move_cost * (abs(self.pos[n][0] - self.start[n][0]) + abs(self.pos[n][1] - self.start[n][1])) + 1e-9:
                    continue                                  # nothing of this cell is below the margin
                pick, val = None, here
                for p in self.candidates(n, step):
                    v = self.local(n, p, da, dr)
                    if v[0] < val[0] - 1e-6:
                        pick, val = p, v
                if pick:
                    self.pos[n] = pick
                    changed += 1
                    if self.kind[n] == 'comb':
                        da[n], dr[n] = val[1], val[2]
            now = self.objective()
            if not changed or now >= best - 1e-6:
                self.pos = saved
                step /= 2.0
            else:
                best = now
        return self

    def moves(self, tol=0.5):
        return {n: p for n, p in self.pos.items()
                if self.mov.get(n) and abs(p[0] - self.start[n][0]) + abs(p[1] - self.start[n][1]) > tol}

    def summary(self):
        sl = [s for s in self.slacks() if s < INF]
        return {'wns': round(min(sl), 1) if sl else None, 'tns_edges': round(sum(min(0.0, s) for s in sl), 1),
                'edges_below_margin': sum(s < self.margin for s in sl)}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('dump'); ap.add_argument('moves')
    ap.add_argument('--margin', type=float, default=0.0)
    ap.add_argument('--max-move', type=float, default=400.0)
    ap.add_argument('--k', type=float, default=0.4)
    ap.add_argument('--lq', type=float, default=100.0)
    ap.add_argument('--sweeps', type=int, default=60)
    ap.add_argument('--move-purpose', action='store_true', help='also move hold / repeater cells (default: keep them fixed)')
    ap.add_argument('--no-seq', action='store_true', help='comb cells only (flops stay: clock skew untouched)')
    a = ap.parse_args(argv)
    with open(a.dump) as f:
        g = Graph(a.k, a.lq, a.margin, a.max_move).read(f).prepare()
    if a.no_seq:
        g.mov = {n: m and g.kind[n] == 'comb' for n, m in g.mov.items()}
    if not a.move_purpose:
        g.mov = {n: m and not PURPOSE.match(n) for n, m in g.mov.items()}
    before = g.summary()
    g.solve(a.sweeps)
    mv = g.moves()
    with open(a.moves, 'w') as f:
        for n, p in sorted(mv.items()):
            f.write('%s\t%.3f\t%.3f\n' % (n, p[0], p[1]))
    dist = [abs(p[0] - g.start[n][0]) + abs(p[1] - g.start[n][1]) for n, p in mv.items()]
    print('PLACE_MOVE cells %d movable %d edges %d moved %d mean_um %.1f max_um %.1f' % (
        len(g.pos), sum(g.mov.values()), len(g.edges), len(mv), sum(dist) / len(dist) if dist else 0.0, max(dist) if dist else 0.0))
    print('PLACE_MOVE model before %s after %s' % (before, g.summary()))
    return 0


if __name__ == '__main__':
    sys.exit(main())
