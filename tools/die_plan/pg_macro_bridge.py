"""Thin M6 supply bridges for hard macros whose M6 is a dense signal field (S81-GUNIT 12-26; dsdv_gunit_l1f_bf).

pg_macro_jog.tcl puts one 0.288 um high jog on a pin; between dense M6 wires it finds no place.  Here every M5 supply pin gets up to
WANT 32 nm bridges, spread evenly along the pin: V5 on the pin, M6 on a free track of the macro, V6 on the nearest M7 strap of the same net.
WANT 48 is a drop choice: one bridge is about 46 ohm (V5 12, V6 8, 2.2 um of 32 nm M6), so 9 a pin lose about 30 mV (VDD + VSS) at 1 W/mm2
over a 216 um pin and 48 lose about 9 mV; an ordinary core pin crosses a 0.288 um strap every 4.32 um.
Input (stdin) from pg_macro_bridge.tcl, nm, die frame:
  B inst x y X Y         macro box          O inst x y X Y     macro obstruction on M6        C inst x y X Y  macro cut blockage on V5
  P inst net x y X Y     M5 supply pin      S net layer x y X Y  parent supply metal on M6 / M7, parent vias as V5 / M6 / V6 / M7 boxes
Rules (asap7, M6 width 32): ends 72 to metal on the own track (EOL needs 40), 72 to wide or tall metal, 32 to wires on the two
neighbour tracks, whose ends stay 48 away from the ends of the bridge (EOLKEEPOUT / CORNERSPACING); cuts 34.
plan: one line `net xcut ytrack xstrap x1 x2` a bridge and `END n`.  check: every rule again, box against box, on a dump that holds the
bridges; exit 1 at any violation or at a pin with fewer than MIN bridges."""
import sys
from collections import Counter, defaultdict

HALF, PITCH, END, WIDE, TIP, CUT = 16, 64, 72, 72, 48, 34
WANT, MIN = 48, 4


def read(lines):
    box, obs, cut, pin, sup, done = {}, defaultdict(list), defaultdict(list), [], [], False
    for l in lines:
        t, *v = l.split()
        if t == 'END':
            done = True
        elif t == 'B':
            box[v[0]] = tuple(map(int, v[1:]))
        elif t in 'OC':
            (obs if t == 'O' else cut)[v[0]].append(tuple(map(int, v[1:])))
        elif t == 'P':
            pin.append((v[0], v[1], *map(int, v[2:])))
        elif t == 'S':
            sup.append((v[0], v[1], *map(int, v[2:])))
        else:
            raise ValueError('unexpected ' + t)
    if not done or not box:
        raise ValueError('incomplete dump')
    for i, (x, y, X, Y) in box.items():
        for a, b, A, B in obs[i] + cut[i]:
            if not (x <= a < A <= X and y <= b < B <= Y):
                raise ValueError(i + ': blockage outside the macro')
    return box, obs, cut, pin, sup


def near(r, x, y, X, Y, s):
    return r[0] < X + s and r[2] > x - s and r[1] < Y + s and r[3] > y - s


class Field:
    """rectangles in bins of 512 nm height"""
    def __init__(self, rects=()):
        self.b = defaultdict(list)
        for r in rects:
            self.add(r)

    def add(self, r):
        for k in range(r[1] // 512, r[3] // 512 + 1):
            self.b[k].append(r)

    def get(self, y, Y):
        return {r for k in range(y // 512, Y // 512 + 1) for r in self.b.get(k, ())}


def bad(r, x, y, X, Y):
    """does foreign M6 metal r stand too close to the bridge (x, y, X, Y)?  None = fine"""
    dy = max(r[1] - Y, y - r[3])
    if dy >= WIDE or r[0] >= X + END or r[2] <= x - END:
        return None
    if r[3] - r[1] != 2 * HALF:
        return 'wide'
    if dy < 0:
        return 'track'
    if dy < 2 * HALF:
        return 'side'
    if dy < TIP and any(abs(e - f) < TIP for e in (r[0], r[2]) for f in (x, X)):
        return 'tip'
    return None


def cutbad(c, x, y, X, Y):
    dx, dy = max(c[0] - X, x - c[2], 0), max(c[1] - Y, y - c[3], 0)
    return dx * dx + dy * dy < CUT * CUT


def plan(data):
    box, obs, cut, pin, sup = data
    out, few = [], []
    m7 = defaultdict(list)
    for n, L, x, y, X, Y in sup:
        if L == 'M7' and X - x >= 288 and Y - y >= 20000:
            m7[n].append(((x + X) // 2, y, Y))
    for i in sorted(box):
        bx, by, BX, BY = box[i]
        ph = Counter(((r[1] + r[3]) // 2) % PITCH for r in obs[i] if r[3] - r[1] == 2 * HALF).most_common(1)
        if not ph:
            raise ValueError(i + ': no M6 wires in the view')
        ph = ph[0][0]
        F = Field(obs[i])
        for n, L, *r in sup:
            if L == 'M6' and near(r, bx, by, BX, BY, 200):
                F.add((*r[:3], r[3] + (r[3] - r[1] == 2 * HALF)))          # parent metal counts as wide: 72 all around
        C = Field(cut[i] + [tuple(r) for n, L, *r in sup if L == 'V5' and near(r, bx, by, BX, BY, 200)])
        C6 = Field([tuple(r) for n, L, *r in sup if L == 'V6' and near(r, bx, by, BX, BY, 200)])
        for p in sorted(q for q in pin if q[0] == i):
            _, n, x, y, X, Y = p
            cx, got = (x + X) // 2, []
            straps = sorted(m7[n], key=lambda s: (abs(s[0] - cx), s))[:3]
            lo, hi = y + 200, Y - 200
            ks = list(range((lo - ph) // PITCH + 1, (hi - ph) // PITCH))
            step = (hi - lo) / WANT

            def test(yc, sx, s0, s1):
                a, b = min(cx - 23, sx - 27), max(cx + 23, sx + 27)
                if a < bx + 120 or b > BX - 120 or yc - 27 < s0 or yc + 27 > s1 or abs(sx - cx) < 100:
                    return None
                y0, y1 = yc - HALF, yc + HALF
                if any(bad(r, a, y0, b, y1) for r in F.get(y0 - WIDE, y1 + WIDE)):
                    return None
                if any(cutbad(c, cx - 12, y0, cx + 12, y1) for c in C.get(y0 - CUT, y1 + CUT)):
                    return None
                if any(cutbad(c, sx - 16, y0, sx + 16, y1) for c in C6.get(y0 - CUT, y1 + CUT)):
                    return None
                return sx, a, b
            for w in range(WANT):                       # one bridge per equal part of the pin, the nearest strap first, then the nearest free track to its middle
                mid = lo + step * (w + .5)
                near_k = sorted((k for k in ks if abs(ph + k * PITCH - mid) <= step / 2), key=lambda k: (abs(ph + k * PITCH - mid), k))
                t = None
                for strap in straps:
                    for k in near_k:
                        yc = ph + k * PITCH
                        if any(abs(yc - g) < 3 * PITCH for g in got):
                            continue
                        t = test(yc, *strap)
                        if t:
                            break
                    if t:
                        break
                if t:
                    sx, a, b = t
                    got.append(yc)
                    out.append((n, cx, yc, sx, a, b))
                    F.add((a, yc - HALF, b, yc + HALF + 1))         # own bridges: 72 all around for the next ones
                    C.add((cx - 12, yc - HALF, cx + 12, yc + HALF))
                    C6.add((sx - 16, yc - HALF, sx + 16, yc + HALF))
            if len(got) < MIN:
                few.append((i, n, cx, len(got)))
    return out, few


def check(data, jobs):
    """independent of plan(): the bridges as the database holds them against everything else"""
    box, obs, cut, pin, sup = data
    err, per = Counter(), Counter()
    have = {(n, L, *r) for n, L, *r in sup}
    for n, cx, yc, sx, a, b in jobs:
        y0, y1 = yc - HALF, yc + HALF
        for L, r in (('M6', (a, y0, b, y1)), ('V5', (cx - 12, y0, cx + 12, y1)), ('V6', (sx - 16, y0, sx + 16, y1))):
            if (n, L, *r) not in have:
                err['not in the database ' + L] += 1
        if not any(m == n and L == 'M7' and X - x >= 288 and x <= sx - 16 and X >= sx + 16 and y <= yc - 27 and Y >= yc + 27
                   for m, L, x, y, X, Y in sup_m7(sup, sx)):
            err['no strap of the net under V6'] += 1
        hit = [p for p in pin if p[1] == n and p[2] <= cx - 12 and p[4] >= cx + 12 and p[3] <= yc - 27 and p[5] >= yc + 27]
        if len(hit) != 1:
            err['V5 not on one pin of the net'] += 1
        else:
            per[hit[0]] += 1
    M = {(x, y, X, Y): n for n, L, x, y, X, Y in sup if L == 'M6'}
    V5 = [(x, y, X, Y) for n, L, x, y, X, Y in sup if L == 'V5'] + [c for v in cut.values() for c in v]
    V6 = [(x, y, X, Y) for n, L, x, y, X, Y in sup if L == 'V6']
    F, F5, F6 = Field([r for v in obs.values() for r in v]), Field(V5), Field(V6)
    G = Field(M)
    for n, cx, yc, sx, a, b in jobs:
        me = (a, yc - HALF, b, yc + HALF)
        pads = {(cx - 23, yc - HALF, cx + 23, yc + HALF), (sx - 27, yc - HALF, sx + 27, yc + HALF), me}
        for r in F.get(me[1] - WIDE, me[3] + WIDE):
            w = bad(r, *me)
            if w:
                err['core M6 ' + w] += 1
        for r in G.get(me[1] - WIDE, me[3] + WIDE):
            if r not in pads and near(r, *me, 40 if r[3] - r[1] == 2 * HALF else WIDE):
                err['parent M6'] += 1
        for f, c in ((F5, (cx - 12, me[1], cx + 12, me[3])), (F6, (sx - 16, me[1], sx + 16, me[3]))):
            err['cut space'] += sum(q != c and cutbad(q, *c) for q in f.get(c[1] - CUT, c[3] + CUT))
    few = [p for p in pin if per[p] < MIN]
    err['pins with fewer than %d bridges' % MIN] = len(few)
    return +err, per


_m7 = {}


def sup_m7(sup, sx):
    if id(sup) not in _m7:
        d = defaultdict(list)
        for s in sup:
            if s[1] == 'M7' and s[4] - s[2] >= 288:
                d[(s[2] + s[4]) // 2].append(s)
        _m7[id(sup)] = d
    return _m7[id(sup)].get(sx, ())


def main(mode, jobfile=None):
    data = read(sys.stdin)
    if mode == 'plan':
        out, few = plan(data)
        for r in out:
            print(*r)
        for r in few:
            print('few', *r, file=sys.stderr)
        print('END', len(out))
        return 0
    jobs = [(a[0], *map(int, a[1:])) for a in (l.split() for l in open(jobfile)) if a and a[0] != 'END']
    err, per = check(data, jobs)
    n = sorted(per[p] for p in data[3])
    print('OT_PG_BRIDGE check pins %d bridges %d per pin min %d median %d max %d: %s' % (
        len(n), len(jobs), n[0], n[len(n) // 2], n[-1], 'FAIL ' + str(dict(err)) if err else 'PASS'))
    return 1 if err else 0


if __name__ == '__main__':
    if sys.argv[1:2] not in (['plan'], ['check']):
        raise SystemExit('plan | check JOBFILE')
    sys.exit(main(*sys.argv[1:3]))
