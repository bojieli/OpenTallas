# offline drt Lef58EolKeepOut emulator on dumped shapes (geom_eol.py json). usage: rowcls.py eol.json LAYER  -> per window: EOL hits
import json, sys, numpy as np
from collections import defaultdict
RULE = {"M4": (25, 48, 24, 48), "M5": (25, 48, 24, 48), "M6": (50, 48, 32, 48), "M7": (50, 48, 32, 48)}  # eolW, back, side, fwd
def label(shapes, x0, y0, x1, y1):
    """raster 1nm cells; one polygon label per connected same-net component (4-connectivity incl. touch)"""
    W, H = x1 - x0, y1 - y0
    byn = defaultdict(list)
    for n, k, a, b, c, d in shapes:
        a = max(a, x0); b = max(b, y0); c = min(c, x1); d = min(d, y1)
        if c > a and d > b: byn[n].append((a - x0, b - y0, c - x0, d - y0))
    lab = np.zeros((H, W), dtype=np.int32); info = {}; nxt = 1
    for n, rs in byn.items():
        m = np.zeros((H, W), dtype=bool)
        for a, b, c, d in rs: m[b:d, a:c] = True
        # components (4-neigh) with flood fill
        seen = np.zeros_like(m)
        for yy, xx in zip(*np.nonzero(m)):
            if seen[yy, xx]: continue
            st = [(yy, xx)]; seen[yy, xx] = True
            while st:
                y, x = st.pop(); lab[y, x] = nxt
                for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
                    j, i = y + dy, x + dx
                    if 0 <= j < H and 0 <= i < W and m[j, i] and not seen[j, i]: seen[j, i] = True; st.append((j, i))
            info[nxt] = n; nxt += 1
    return lab, info
def edges(lab, x0, y0):
    """maximal boundary runs per polygon label: dict label -> list of (dir, x, ya, yb) vertical / (dir, y, xa, xb) horizontal with convexity flags (global nm)"""
    H, W = lab.shape; out = defaultdict(list)
    P = np.pad(lab, 1)
    def L(x, y): return P[y + 1, x + 1]  # cell (x,y)
    for l in np.unique(lab):
        if l == 0: continue
        ins = lambda x, y: (0 <= x < W and 0 <= y < H and lab[y, x] == l)
        # vertical edges at grid x between cells x-1 and x
        for x in range(0, W + 1):
            y = 0
            while y < H:
                a, b = ins(x - 1, y), ins(x, y)
                if a != b:
                    y2 = y
                    while y2 + 1 < H and ins(x - 1, y2 + 1) == a and ins(x, y2 + 1) == b: y2 += 1
                    d = "N" if a else "S"  # interior west => right side, dir N
                    # ends: bottom end at y, top end at y2+1
                    if d == "N":
                        cvx_lo = not ins(x - 1, y - 1); cvx_hi = not ins(x - 1, y2 + 1)
                    else:
                        cvx_lo = not ins(x, y - 1); cvx_hi = not ins(x, y2 + 1)
                    out[l].append((d, x + x0, y + y0, y2 + 1 + y0, cvx_lo and cvx_hi)); y = y2 + 1
                else: y += 1
        for y in range(0, H + 1):
            x = 0
            while x < W:
                a, b = ins(x, y - 1), ins(x, y)  # below, above
                if a != b:
                    x2 = x
                    while x2 + 1 < W and ins(x2 + 1, y - 1) == a and ins(x2 + 1, y) == b: x2 += 1
                    d = "W" if a else "E"  # interior south => top edge, dir W
                    if d == "W":
                        cvx_lo = not ins(x - 1, y - 1); cvx_hi = not ins(x2 + 1, y - 1)
                    else:
                        cvx_lo = not ins(x - 1, y); cvx_hi = not ins(x2 + 1, y)
                    out[l].append((d, y + y0, x + x0, x2 + 1 + x0, cvx_lo and cvx_hi)); x = x2 + 1
                else: x += 1
    return out
def hits(layer, shapes, win, margin=150):
    eolw, back, side, fwd = RULE[layer]
    x0, y0, x1, y1 = win[0] - margin, win[1] - margin, win[2] + margin, win[3] + margin
    lab, info = label(shapes, x0, y0, x1, y1); E = edges(lab, x0, y0)
    res = []
    for l, es in E.items():
        for (d, c, a, b, cvx) in es:
            if b - a >= eolw or not cvx: continue
            if d == "N": q = (c - back, a - side, c + fwd, b + side)
            elif d == "S": q = (c - fwd, a - side, c + back, b + side)
            elif d == "E": q = (a - side, c - fwd, b + side, c + back)
            else: q = (a - side, c - back, b + side, c + fwd)
            for l2, es2 in E.items():
                if l2 == l: continue
                for (d2, c2, a2, b2, cvx2) in es2:
                    if d2 in "NS": s = (c2, a2, c2, b2)
                    else: s = (a2, c2, b2, c2)
                    if not (q[0] < s[2] and q[2] > s[0] and q[1] < s[3] and q[3] > s[1]): continue
                    ins_ = lambda px, py: q[0] < px < q[2] and q[1] < py < q[3]
                    if ins_(s[0], s[1]) or ins_(s[2], s[3]):
                        res.append({"edge": [d, c, a, b], "net": info[l], "foreign_net": info[l2], "fedge": [d2, c2, a2, b2], "fconvex": bool(cvx2), "q": q})
    return res
if __name__ == "__main__":
    d = json.load(open(sys.argv[1])); L = sys.argv[2]
    for w, sh in d["shapes"].items():
        print("== window", w, "shapes", len(sh))
        # window center from shapes bounds: caller passes WIN via argv[3] x0,y0,x1,y1 per window? use all shapes bbox
        xs = [s[2] for s in sh] + [s[4] for s in sh]; ys = [s[3] for s in sh] + [s[5] for s in sh]
        win = json.loads(sys.argv[3])[w] if len(sys.argv) > 3 else (min(xs), min(ys), max(xs), max(ys))
        for h in hits(L, sh, win, 0): print(h)
