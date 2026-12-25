#!/usr/bin/env python3
"""Channel-capacity estimator for macro corridors (CAP-MODEL).

Question answered: for each channel between two macros (or a macro and the die edge), how many wires
must run through it (demand) versus how many tracks it offers (capacity), and so what gap does it need.

Model (everything is a parameter; nothing here is a fitted constant except the defaults named in DEFAULTS):
  * supply: per direction, tracks per um = sum over routing layers of usable_L / pitch_L (pitch from the
    tech LEF / ODB, usable_L = 1 - layer adjustment, then x route_eff for PG / pin-access loss).
    Over a macro only the layers above its obstruction contribute: macro_frac_h / macro_frac_v (fraction of
    the open supply that survives over a macro).
  * demand: every net is split into a minimum spanning tree over its terminals; each edge is routed as the
    two L shapes with weight 1/2 each, so a wire is placed at the x (vertical run) or y (horizontal run) of a
    terminal.  Demand accumulates on a g-um grid (wires per cell per direction).  Edges can also be given
    directly (plan level: feed-through station chains, bus bits between two macros).
  * channel: two macros facing each other (gap < gmax, projection overlap >= min_overlap, nothing between),
    or a macro and the die edge.  Along-channel demand = wires of the long direction that lie inside the gap
    strip, windowed over win um along the channel; capacity = gap x open supply of that direction.
    Crossing demand = wires crossing the strip transversally (independent of gap width; reported for
    completeness).
  * required gap = halo*2 + along_demand / (supply_per_um x target_util)   (target_util < 1 is the margin).
Validation lives in chan_validate.py: it parses GRT congestion.rpt and compares predicted against measured.
"""
import json
import os
import re
import sys

import numpy as np

DEFAULTS = {
    "grid_um": 1.0,
    "layers": ["M2", "M3", "M4", "M5", "M6", "M7", "M8"],
    # kit default OT_GRT_LAYER_ADJ: M2/M3 0.40, M4-M8 0.25 (grt_layers.tcl)
    "layer_adj": {"M2": 0.40, "M3": 0.40, "M4": 0.25, "M5": 0.25, "M6": 0.25, "M7": 0.25, "M8": 0.25},
    # eff_h / eff_v / macro_frac_*: calibrated from the tile capacities printed in the GRT congestion.rpt
    # (max open-tile capacity / raw tile tracks; max over-macro tile capacity / max open); see chan_validate
    "eff_h": 0.85,
    "eff_v": 0.96,
    "macro_frac_h": 0.54,
    "macro_frac_v": 0.42,
    "smooth_um": 10.0,
    "gmax_um": 150.0,
    "min_overlap_um": 8.0,
    "halo_um": 1.0,
    "win_um": 50.0,
    "target_util": 0.7,
}


# ------------------------------------------------------------------ supply
def tracks_per_um(layers, cfg):
    """(H, V) tracks per um of open area from the tech layers (list of dicts with name/dir/pitch)."""
    h = v = 0.0
    for lay in layers:
        if lay["name"] not in cfg["layers"]:
            continue
        t = (1.0 - cfg["layer_adj"].get(lay["name"], 0.25)) / lay["pitch"]
        if str(lay["dir"]).upper().startswith("H"):
            h += t
        else:
            v += t
    return h * cfg["eff_h"], v * cfg["eff_v"]


# ------------------------------------------------------------------ nets -> edges
def read_nets(path, maxn=64):
    """Yield (name, [(x, y, kind)]) from chan_dump TSV; skipped big nets yield (name, None)."""
    with open(path) as f:
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) < 3:
                yield p[0], None
                continue
            pts = [(float(p[i]), float(p[i + 1]), p[i + 2]) for i in range(2, len(p) - 2, 3)]
            yield p[0], pts


def mst_edges(pts):
    """Prim MST on Manhattan distance; returns list of index pairs."""
    n = len(pts)
    if n < 2:
        return []
    if n == 2:
        return [(0, 1)]
    xy = np.array([(p[0], p[1]) for p in pts])
    inT = np.zeros(n, bool)
    inT[0] = True
    d = np.abs(xy[:, 0] - xy[0, 0]) + np.abs(xy[:, 1] - xy[0, 1])
    par = np.zeros(n, int)
    out = []
    for _ in range(n - 1):
        dd = np.where(inT, np.inf, d)
        j = int(np.argmin(dd))
        out.append((int(par[j]), j))
        inT[j] = True
        nd = np.abs(xy[:, 0] - xy[j, 0]) + np.abs(xy[:, 1] - xy[j, 1])
        upd = nd < d
        d = np.where(upd, nd, d)
        par = np.where(upd, j, par)
    return out


def nets_to_edges(path, maxn=64, min_len=0.0):
    """Edge array (N,5): x1,y1,x2,y2,weight  + count of nets skipped as too big."""
    E = []
    big = 0
    for _, pts in read_nets(path, maxn):
        if pts is None:
            big += 1
            continue
        for a, b in mst_edges(pts):
            if abs(pts[a][0] - pts[b][0]) + abs(pts[a][1] - pts[b][1]) >= min_len:
                E.append((pts[a][0], pts[a][1], pts[b][0], pts[b][1], 1.0))
    return np.array(E, dtype=np.float64).reshape(-1, 5), big


def ft_edges_from_kit(kit_dir):
    """Plan-level feed-through demand: one edge per station hop, weight = slot width in bits.
    Reads ft_stations.txt (stations, type frame um) and ft_track_use.json (slot widths) of a kit."""
    width = {}
    p = os.path.join(kit_dir, "ft_track_use.json")
    if os.path.exists(p):
        for sl in json.load(open(p)).get("slots", []):
            width[sl["slot"]] = float(sl["width"])
    for sl in (json.load(open(p)).get("spread", []) if os.path.exists(p) else []):
        width.setdefault(sl["slot"], float(sl["width"]))
    E = []
    for line in open(os.path.join(kit_dir, "ft_stations.txt")):
        if line.startswith("#") or not line.strip():
            continue
        t = line.split()
        n = int(t[1])
        xy = [float(v) for v in t[4:4 + 2 * n]]
        w = width.get(t[0], 0.0)
        for i in range(n - 1):
            E.append((xy[2 * i], xy[2 * i + 1], xy[2 * i + 2], xy[2 * i + 3], w))
    return np.array(E, dtype=np.float64).reshape(-1, 5)


# ------------------------------------------------------------------ grid
class Grid:
    def __init__(self, die, g):
        self.x0, self.y0 = die[0], die[1]
        self.g = g
        self.nx = int(np.ceil((die[2] - die[0]) / g))
        self.ny = int(np.ceil((die[3] - die[1]) / g))
        self.dem_h = np.zeros((self.ny, self.nx), np.float32)   # wires of horizontal runs per cell
        self.dem_v = np.zeros((self.ny, self.nx), np.float32)
        self.macro = np.zeros((self.ny, self.nx), bool)

    def ix(self, x):
        return np.clip(((np.asarray(x) - self.x0) / self.g).astype(np.int64), 0, self.nx - 1)

    def iy(self, y):
        return np.clip(((np.asarray(y) - self.y0) / self.g).astype(np.int64), 0, self.ny - 1)

    def add_edges(self, E):
        """Two L routes per edge, weight/2 each."""
        if len(E) == 0:
            return
        x1, y1, x2, y2, w = (E[:, i] for i in range(5))
        cx1, cx2, cy1, cy2 = self.ix(x1), self.ix(x2), self.iy(y1), self.iy(y2)
        ww = (w * 0.5).astype(np.float32)
        xa, xb = np.minimum(cx1, cx2), np.maximum(cx1, cx2)
        ya, yb = np.minimum(cy1, cy2), np.maximum(cy1, cy2)
        # route A: H at y1 over [x1,x2], V at x2 over [y1,y2]; route B: V at x1, H at y2
        self._h(cy1, xa, xb, ww)
        self._h(cy2, xa, xb, ww)
        self._v(cx2, ya, yb, ww)
        self._v(cx1, ya, yb, ww)

    def _h(self, rows, xa, xb, w):
        d = np.zeros((self.ny, self.nx + 1), np.float32)
        np.add.at(d, (rows, xa), w)
        np.add.at(d, (rows, xb + 1), -w)
        self.dem_h += np.cumsum(d, axis=1)[:, :-1]

    def _v(self, cols, ya, yb, w):
        d = np.zeros((self.ny + 1, self.nx), np.float32)
        np.add.at(d, (ya, cols), w)
        np.add.at(d, (yb + 1, cols), -w)
        self.dem_v += np.cumsum(d, axis=0)[:-1, :]

    def mark_macros(self, macros):
        for m in macros:
            self.macro[self.iy(m["y0"]):self.iy(m["y1"] - 1e-6) + 1, self.ix(m["x0"]):self.ix(m["x1"] - 1e-6) + 1] = True

    def capacity(self, th, tv, cfg):
        """Per-cell capacity (wires per cell) for H and V runs."""
        ch = np.where(self.macro, th * cfg["macro_frac_h"], th) * self.g
        cv = np.where(self.macro, tv * cfg["macro_frac_v"], tv) * self.g
        return ch.astype(np.float32), cv.astype(np.float32)


# ------------------------------------------------------------------ channels
def find_channels(macros, die, cfg):
    """Facing macro pairs (and macro-to-die-edge) as strips.  Each: dict(a,b,axis,x0,y0,x1,y1,gap,overlap).
    axis 'V' = strip is a vertical corridor (gap measured in x, long direction y); 'H' the reverse."""
    gmax, mo = cfg["gmax_um"], cfg["min_overlap_um"]
    out = []
    n = len(macros)
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            A, B = macros[i], macros[j]
            # A left of B -> vertical corridor
            gap = B["x0"] - A["x1"]
            ov0, ov1 = max(A["y0"], B["y0"]), min(A["y1"], B["y1"])
            if 0 <= gap < gmax and ov1 - ov0 >= mo:
                out.append(dict(a=A["name"], b=B["name"], axis="V", x0=A["x1"], x1=B["x0"], y0=ov0, y1=ov1, gap=gap,
                                overlap=ov1 - ov0))
            gap = B["y0"] - A["y1"]
            ov0, ov1 = max(A["x0"], B["x0"]), min(A["x1"], B["x1"])
            if 0 <= gap < gmax and ov1 - ov0 >= mo:
                out.append(dict(a=A["name"], b=B["name"], axis="H", x0=ov0, x1=ov1, y0=A["y1"], y1=B["y0"], gap=gap,
                                overlap=ov1 - ov0))
    keep = []
    for c in out:
        blocked = False
        for m in macros:
            if m["name"] in (c["a"], c["b"]):
                continue
            if m["x0"] < c["x1"] and m["x1"] > c["x0"] and m["y0"] < c["y1"] and m["y1"] > c["y0"]:
                blocked = True
                break
        if not blocked:
            keep.append(c)
    # macro to die edge
    for m in macros:
        for side, gap, rect, axis in (
            ("W", m["x0"] - die[0], (die[0], m["y0"], m["x0"], m["y1"]), "V"),
            ("E", die[2] - m["x1"], (m["x1"], m["y0"], die[2], m["y1"]), "V"),
            ("S", m["y0"] - die[1], (m["x0"], die[1], m["x1"], m["y0"]), "H"),
            ("N", die[3] - m["y1"], (m["x0"], m["y1"], m["x1"], die[3]), "H"),
        ):
            if 0 < gap < gmax:
                x0, y0, x1, y1 = rect
                if any(o["name"] != m["name"] and o["x0"] < x1 and o["x1"] > x0 and o["y0"] < y1 and o["y1"] > y0
                       for o in macros):
                    continue
                keep.append(dict(a=m["name"], b="DIE_" + side, axis=axis, x0=x0, y0=y0, x1=x1, y1=y1, gap=gap,
                                 overlap=(y1 - y0) if axis == "V" else (x1 - x0)))
    return keep


def channel_metrics(ch, grid, th, tv, cfg):
    """Along / crossing demand and capacity of one channel strip from the demand grid."""
    g = grid.g
    ix0, ix1 = grid.ix(ch["x0"]), grid.ix(ch["x1"] - 1e-6)
    iy0, iy1 = grid.iy(ch["y0"]), grid.iy(ch["y1"] - 1e-6)
    if ch["axis"] == "V":
        along = grid.dem_v[iy0:iy1 + 1, ix0:ix1 + 1].sum(axis=1)       # wires in strip per row
        cross = grid.dem_h[iy0:iy1 + 1, (ix0 + ix1) // 2]               # wires crossing the strip per row
        t_along, t_cross = tv, th
    else:
        along = grid.dem_h[iy0:iy1 + 1, ix0:ix1 + 1].sum(axis=0)
        cross = grid.dem_v[(iy0 + iy1) // 2, ix0:ix1 + 1]
        t_along, t_cross = th, tv
    w = max(ch["gap"], g)
    cap_along = w * t_along                                              # wires across the strip width
    cap_cross = t_cross * g                                              # wires per cell row
    n = len(along)
    win = max(1, int(round(cfg["win_um"] / g)))
    if n > win:
        k = np.ones(win) / win
        a_w = np.convolve(along, k, mode="valid")
        c_w = np.convolve(cross, k, mode="valid")
    else:
        a_w, c_w = np.array([along.mean()]), np.array([cross.mean()])
    pk = int(np.argmax(a_w))
    d_along = float(a_w[pk])
    d_cross = float(c_w.max())
    req = 2 * cfg["halo_um"] + d_along / (t_along * cfg["target_util"])
    return dict(demand_along=d_along, cap_along=cap_along, util_along=d_along / cap_along if cap_along else 0.0,
                demand_cross=d_cross, cap_cross=cap_cross, util_cross=d_cross / cap_cross if cap_cross else 0.0,
                peak_pos=float(ch["y0"] + pk * g) if ch["axis"] == "V" else float(ch["x0"] + pk * g),
                required_gap=req, violates=bool(ch["gap"] < req))


def analyse(dump_dir, cfg=None, edges_extra=None, nets=True):
    cfg = dict(DEFAULTS, **(cfg or {}))
    d = json.load(open(os.path.join(dump_dir, "chan_dump.json")))
    th, tv = tracks_per_um(d["layers"], cfg)
    grid = Grid(d["die"], cfg["grid_um"])
    grid.mark_macros(d["macros"])
    if nets:
        E, big = nets_to_edges(os.path.join(dump_dir, "chan_nets.tsv"))
        grid.add_edges(E)
    else:
        E, big = np.zeros((0, 5)), 0
    if edges_extra is not None:
        grid.add_edges(edges_extra)
    chans = find_channels(d["macros"], d["die"], cfg)
    for c in chans:
        c.update(channel_metrics(c, grid, th, tv, cfg))
    return dict(cfg=cfg, dump=d, grid=grid, th=th, tv=tv, channels=chans, edges=len(E), big_nets=big)


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("dump_dir")
    ap.add_argument("--out", help="write channel table JSON")
    ap.add_argument("--cfg", help="JSON overrides for DEFAULTS")
    ap.add_argument("--kit", help="kit dir: add (or with --ft-only use alone) the plan feed-through edges")
    ap.add_argument("--ft-only", action="store_true")
    a = ap.parse_args(argv)
    cfg = json.loads(a.cfg) if a.cfg else {}
    extra = ft_edges_from_kit(a.kit) if a.kit else None
    r = analyse(a.dump_dir, cfg, extra, nets=not a.ft_only)
    ch = sorted(r["channels"], key=lambda c: -c["util_along"])
    print("supply tracks/um H %.2f V %.2f; edges %d; excluded big nets %d; channels %d" %
          (r["th"], r["tv"], r["edges"], r["big_nets"], len(ch)))
    print("%-34s %-34s ax %6s %6s %8s %8s %6s %6s %s" % ("A", "B", "gap", "ovl", "dem_al", "cap_al", "util", "req", "viol"))
    for c in ch[:25]:
        print("%-34s %-34s %s %6.1f %6.1f %8.1f %8.1f %6.2f %6.1f %s" % (
            c["a"][-34:], c["b"][-34:], c["axis"], c["gap"], c["overlap"], c["demand_along"], c["cap_along"],
            c["util_along"], c["required_gap"], c["violates"]))
    if a.out:
        json.dump([{k: v for k, v in c.items()} for c in ch], open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1:])
