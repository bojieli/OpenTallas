#!/usr/bin/env python3
"""explicit_tap_append.py BASE_PLAN GROWN_PLAN TYPE OUT_PLAN [--report R.json] [--anchor-pitch-frac F]

A tap_mode "explicit" type keeps its clk / clk_t<k> table (names, order, positions) through growth: grow.py --mode=extend moves every tap with
the anchor and renumbering would break taps.py explicit_tap_sites. The NEW area of the grown outline then has no tap. This tool appends
taps clk_t<N>, clk_t<N+1>, ... at the END of the table until every point of the placeable part of the new area lies within the type's
tap_radius_um (Manhattan, the metric taps.assign uses) of a tap. Old entries are never changed, moved or renamed.
  * candidate sites: a diamond lattice (basis (p,p),(p,-p), p = F*radius, default F=0.9; covers every point within Manhattan p) over the new area, snapped to the 0.054 x 0.27 site grid
    (residue 0 always passes grid_residue); the existing explicit tables are irregular, so the old pattern cannot be repeated literally;
  * a site is dropped when it breaks the validator's rule (outline clear, tap-to-tap clear, inside a placement box + halo / keepout);
  * leftover uncovered points get a tap at the nearest legal snapped site; a point with no legal site within the radius is reported and the
    tool exits 3 without writing the plan;
  * no growth (outline unchanged) -> nothing appended, plan written unchanged.
Reset taps: the explicit table has one entry per clock tap and rst_n_t<k> follows the same index, so no separate reset table is appended.
Not handled: pins (the explicit-tap validator does not check them; this tool does not either)."""
import json, math, sys

SITE_X, ROW_Y = 0.054, 0.27
STEP = 1.08                    # = 20 sites = 4 rows: search grid for repair sites
EPS = 1e-8


def snap(v, pitch):
    return round(round(v / pitch) * pitch, 4)


def region_rects(W0, H0, W1, H1, sx, sy):
    """New area of the grown outline: the old rect sits at (sx, sy) (0 on a low anchor, the growth on a high one)."""
    r = []
    if sy > EPS: r.append((0.0, 0.0, W1, sy))
    if sy + H0 < H1 - EPS: r.append((0.0, sy + H0, W1, H1))
    if sx > EPS: r.append((0.0, sy, sx, sy + H0))
    if sx + W0 < W1 - EPS: r.append((sx + W0, sy, W1, sy + H0))
    return r


class Geo:
    def __init__(self, W, H, clear, boxes, keepouts, taken):
        self.W, self.H, self.clear = W, H, clear
        self.boxes = list(boxes) + [(a - clear, b - clear, c + clear, d + clear) for a, b, c, d in keepouts]
        self.taken = list(taken)

    def legal(self, x, y):
        c, W, H = self.clear, self.W, self.H
        return (c - EPS <= x <= W - c + EPS and c - EPS <= y <= H - c + EPS
                and not any(abs(x - a) < c - EPS and abs(y - b) < c - EPS for a, b in self.taken)
                and not any(a + EPS < x < cc - EPS and b + EPS < y < d - EPS for a, b, cc, d in self.boxes))


def _legal_np(geo, X, Y):
    import numpy as np
    c = geo.clear
    ok = (X >= c - EPS) & (X <= geo.W - c + EPS) & (Y >= c - EPS) & (Y <= geo.H - c + EPS)
    if geo.taken:
        T = np.array(geo.taken, float)
        for i in range(0, len(T), 256):
            t = T[i:i + 256]
            ok &= ~((np.abs(X[..., None] - t[:, 0]) < c - EPS) & (np.abs(Y[..., None] - t[:, 1]) < c - EPS)).any(-1)
    for a, b, cc, d in geo.boxes:
        ok &= ~((X > a + EPS) & (X < cc - EPS) & (Y > b + EPS) & (Y < d - EPS))
    return ok


def samples(rects, boxes, step):
    import numpy as np
    pts = []
    for x0, y0, x1, y1 in rects:
        xs = np.arange(x0 + step / 2, x1, step); ys = np.arange(y0 + step / 2, y1, step)
        if len(xs) == 0: xs = np.array([(x0 + x1) / 2])
        if len(ys) == 0: ys = np.array([(y0 + y1) / 2])
        X, Y = np.meshgrid(xs, ys); pts.append(np.stack([X.ravel(), Y.ravel()], 1))
    P = np.concatenate(pts) if pts else np.zeros((0, 2))
    for a, b, c, d in boxes:                      # placeable area: not inside a core / blockage
        P = P[~((P[:, 0] > a) & (P[:, 0] < c) & (P[:, 1] > b) & (P[:, 1] < d))]
    return P


def uncovered(P, taps, radius):
    import numpy as np
    if len(P) == 0: return P
    T = np.array(taps, float).reshape(-1, 2)
    if len(T) == 0: return P
    keep = np.ones(len(P), bool)
    for i in range(0, len(T), 64):
        t = T[i:i + 64]
        d = np.abs(P[:, None, 0] - t[None, :, 0]) + np.abs(P[:, None, 1] - t[None, :, 1])
        keep &= ~(d.min(1) <= radius + 1e-9)
    return P[keep]


def append_taps(W0, H0, W1, H1, sx, sy, old_xy, boxes, halo_boxes, clear, radius, keepouts=(), frac=0.9, sample_step=None, extra=()):
    """-> (new [(x, y)], uncoverable [(x, y)]); old_xy = every existing tap (core taps included) in the grown frame;
    boxes = placed cores / blockages (placeable area excludes them), halo_boxes = the same grown by the tap clear (site legality)."""
    rects = region_rects(W0, H0, W1, H1, sx, sy)
    geo = Geo(W1, H1, clear, halo_boxes, keepouts, old_xy)
    new = []
    p = frac * radius
    for x0, y0, x1, y1 in rects:       # diamond lattice: basis (p, p), (p, -p) covers every point within Manhattan p, 2 p^2 area per tap
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        m = int(math.ceil(((x1 - x0) + (y1 - y0)) / (2 * p))) + 2
        seen = set()
        for i in range(-m, m + 1):
            for j in range(-m, m + 1):
                x, y = cx + (i + j) * p, cy + (i - j) * p
                if not (x0 - p < x < x1 + p and y0 - p < y < y1 + p): continue
                x = snap(min(max(x, clear), W1 - clear), SITE_X); y = snap(min(max(y, clear), H1 - clear), ROW_Y)
                if (x, y) in seen or not geo.legal(x, y): continue
                seen.add((x, y)); new.append((x, y)); geo.taken.append((x, y))
    S = samples(rects, boxes, sample_step or max(2.0, radius / 20.0))
    import numpy as np
    if len(extra): S = np.vstack([np.asarray(S, float).reshape(-1, 2), np.asarray(extra, float).reshape(-1, 2)])   # sinks the far list names must reach a tap too
    S0 = uncovered(S, list(old_xy), radius)                 # placeable points the old taps do not reach
    import numpy as np
    new = [t for t in new if len(S0) and (np.abs(S0[:, 0] - t[0]) + np.abs(S0[:, 1] - t[1]) <= radius).any()]   # drop sites that help nobody
    geo.taken = list(old_xy) + new
    bad = []
    left = uncovered(S, [t for t in old_xy] + new, radius)
    while len(left):
        sx0, sy0 = float(left[0][0]), float(left[0][1])
        import numpy as np
        n = int(radius / STEP)
        offs = np.arange(-n, n + 1) * STEP
        A, B = np.meshgrid(offs, offs)
        X = np.round((sx0 + A) / SITE_X) * SITE_X; Y = np.round((sy0 + B) / ROW_Y) * ROW_Y
        D = np.abs(X - sx0) + np.abs(Y - sy0)
        ok = (D <= radius - 1e-6) & _legal_np(geo, X, Y)
        best = None
        if ok.any():
            k = np.where(ok, D, np.inf).argmin(); i, j = divmod(int(k), X.shape[1])
            best = (float(D[i, j]), snap(float(X[i, j]), SITE_X), snap(float(Y[i, j]), ROW_Y))
        if best is None:
            bad.append((sx0, sy0)); left = left[1:]; continue
        new.append((best[1], best[2])); geo.taken.append((best[1], best[2]))
        left = uncovered(left, [(best[1], best[2])], radius)
    return new, bad


def base_table(base_raw, tn, sites_fn=None):
    """the base type's non-core tap table [{name, xy}]: clock.taps for an explicit type; for a grid+explicit one (tap_materialize.py) its
    grid + added sites, which are what the materialized table was made from"""
    b = base_raw["partition_types"][tn]
    if b["clock"].get("tap_mode") == "grid+explicit":
        if sites_fn is None:
            import tap_materialize
            sites_fn = tap_materialize.sites_of
        return [dict(name=n, xy=[x, y]) for n, x, y in sites_fn(base_raw, tn)]
    return [p for p in b["clock"]["taps"] if p.get("kind") != "core"]


def main(argv):
    sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
    args = [a for a in argv if not a.startswith("--")]
    opts = dict(a[2:].split("=", 1) for a in argv if a.startswith("--") and "=" in a)
    base, grown, tn, out = args[:4]
    b = json.load(open(base))["partition_types"][tn]; graw = json.load(open(grown)); g = graw["partition_types"][tn]
    ck = g["clock"]
    if ck.get("tap_mode") != "explicit" or ck.get("child_root_taps") is not None:
        sys.exit(f"explicit_tap_append: {tn} is not a plain tap_mode explicit type (tap_mode={ck.get('tap_mode')!r}). Nothing written.")
    tb = base_table(json.load(open(base)), tn)
    tg = [p for p in ck["taps"] if p.get("kind") != "core"]
    assert [p["name"] for p in tb] == [p["name"] for p in tg][:len(tb)], "grown table names differ from the base table"
    (W0, H0), (W1, H1) = b["outline_um"], g["outline_um"]
    sx, sy = round(tg[0]["xy"][0] - tb[0]["xy"][0], 6), round(tg[0]["xy"][1] - tb[0]["xy"][1], 6)
    for p, q in zip(tb, tg):                       # every old tap is the base tap translated by (sx, sy)
        assert abs(q["xy"][0] - p["xy"][0] - sx) < 1e-6 and abs(q["xy"][1] - p["xy"][1] - sy) < 1e-6, f"tap {p['name']} not a pure translation"
    import schema
    from placement_obstacles import placement_boxes
    clear = schema.type_tap_clear(g)
    boxes_halo = list(placement_boxes(g, halo=clear).values()); boxes = list(placement_boxes(g, halo=0.0).values())
    radius = float(ck.get("tap_radius_um", 200.0))
    keepouts = ck.get("keepouts_um", [])
    old_xy = [tuple(map(float, p["xy"])) for p in ck["taps"] if "xy" in p]
    extra = []
    if opts.get("far-list"):
        extra = [(r["x"], r["y"]) for r in json.load(open(opts["far-list"]))["sinks"]]
    new, bad = append_taps(W0, H0, W1, H1, sx, sy, old_xy, boxes, boxes_halo, clear, radius, keepouts, float(opts.get("anchor-pitch-frac", 0.9)), extra=extra)
    if bad:
        print(f"explicit_tap_append: {tn}: {len(bad)} placeable points have no legal tap site within radius {radius}: {bad[:5]}", file=sys.stderr)
        sys.exit(3)
    n0 = len(tg)
    rows = [dict(name=f"clk_t{n0 + i}", xy=[x, y]) for i, (x, y) in enumerate(new)]
    ck["taps"] = list(ck["taps"]) + rows
    json.dump(graw, open(out, "w"), sort_keys=True, indent=1)
    rep = dict(type=tn, outline_old=[W0, H0], outline_new=[W1, H1], old_rect_origin=[sx, sy], radius_um=radius, clear_um=clear,
               old_tap_count=n0, appended=rows)
    if opts.get("report"): json.dump(rep, open(opts["report"], "w"), indent=1)
    try:
        import growth_tap_check as GTC          # PR growth_tap_check: sinks beyond radius / over cap / empty taps, base vs result
    except ImportError:
        print("explicit_tap_append: growth_tap_check not available, final sink/tap check skipped", file=sys.stderr)
    else:
        if GTC.cmd_check([base, out, tn]):
            sys.exit(f"explicit_tap_append: {tn}: final growth_tap_check FAILED on {out}")
    print(tn, "taps", n0, "->", n0 + len(rows), f"(appended clk_t{n0}..clk_t{n0 + len(rows) - 1})" if rows else "(none)")


if __name__ == "__main__":
    main(sys.argv[1:])
