#!/usr/bin/env python3
"""cut_seam_reorder.py (KV-LANDREACH 11-29, class C-PVCUT-SEAM-ORDER): post-split seam reorder of cut-route windows.

type_split's spec knob cut_window_pref centres a cut route's window on the cut face, but only AT split time; a plan that is
already split (core8n: no unsplit parent, no recorded spec) cannot be re-split.  This tool applies the same preference to a
split plan.  A cut route "<frm>><to>:<stem>" of split type S is the plan port pair of lane note "cut route ... piece f -> t":
one port per partition, src o_<stem>_p on piece f, dst i_<stem>_p on piece t, window_um in die coordinates along the shared
E/W edge.  Both pieces read the SAME port, so moving it moves the o_ and i_ windows as a pair by construction.

  for each (S, route, along_um) of PREF.cut_window_pref, for every partition of the piece-f type (S for f=0, else S+'e'):
    centre = along_um in the piece-f type frame -> die y (partition origin / orient MX MY R180 R0);
    length = the current window length (pin density stays what the split validated; never resized);
    placed inside the shared span of the two partitions minus --margin (default 8.64) and off every other port window
    on that die edge (moved first by width, widest first; slides to the nearest free gap, refuses when none fits);
  cores  a stretch of the edge that a hard core of EITHER piece touches (within --core-reach, default halo 4.32 + one 8.64 grid
         cell) is blocked: a window there has no route inward (cutroute_stage would refuse "no route");
  probe  ROUTE-PROBE (rev 3): a moved window must reach, on both pieces, the grid component (cores + 4.32 um halo blocked,
         8.64 um grid = cutroute_stage) its old window reached; an unroutable candidate is marked busy and placement retries;
  rows   internal_stations rows of a moved bus written by KV-LANDREACH (note prefix) are dropped and their stations taken
         off the lane fixed_cycles (they priced the OLD window); re-price with cutroute_stage (fwd, --cell-launch,
         --rcv-legs) + wire_pipe solve/check on the output;
  latency.lanes of the touched lanes recomputed (schema lane_latency); every other lane must be unchanged.
Outputs OUT.json (+ OUT.json.drop_list copied from PLAN.drop_list when present) and OUT.rep.json; nothing else is written.
  pairs  SVC-SEAM 12-19 (CLOSURE-SVC-HI): a split whose pieces are not named S | S+'e' (S81 svc J8 private pieces:
         ..._rs__t4 | ..._rs__t4_att) names them: PREF "pairs": {S: [piece-0 type, piece-1 type]} or --pair S=T0,T1 (the option
         wins).  Without an entry the S | S+'e' rule stands.
         A stem ending _p_<n> (second cut route of a leaf: o_u_rsv_13_Q_p_2) names the buses o_<stem> / i_<stem> as is.
usage: cut_seam_reorder.py PLAN PREF.json OUT.json --rt RT [--margin 8.64] [--only REGEX_ON_S] [--min-move 4.32] [--pair S=T0,T1 ...]"""
import argparse
import copy
import json
import math
import re
import shutil
import sys
from pathlib import Path

FLIP = {"R0": (0, 0), "MX": (0, 1), "MY": (1, 0), "R180": (1, 1)}
NOTE = "KV-LANDREACH"
# SEAM-TRACK 11-29 (ACE5B G0 abutment "ports L2483_0 and L2649_0 share track"): port windows are CLOSED pin-track spans, so a moved
# window keeps one layer pitch of clearance from every neighbour, and the shift is a common multiple of its layers' pitches (every
# pin stays on its track).  ASAP7 pitches (tools/die_plan/schema.py ASAP7_LAYERS); a plan "layers" table overrides.
PITCH_UM = {"M2": 0.036, "M3": 0.036, "M4": 0.048, "M5": 0.048, "M6": 0.064, "M7": 0.064, "M8": 0.08, "M9": 0.08}


def track_rule(layers, table=None):
    """(clearance, shift grid) of a port on `layers`: max pitch, lcm of the pitches (um, on a 1 nm grid)"""
    pt = dict(PITCH_UM, **{L["name"]: L["pitch_um"] for L in (table or []) if "pitch_um" in L})
    nm = [int(round(pt[l] * 1000)) for l in (layers or ["M4", "M6"]) if l in pt] or [64]
    g = 1
    for n in nm:
        g = g * n // math.gcd(g, n)
    return max(nm) / 1000.0, g / 1000.0


class Refuse(ValueError):
    pass


def to_die_y(part, H, y):
    fy = FLIP[part.get("orient", "R0")][1]
    return part["origin_um"][1] + (H - y if fy else y)


def edge_of(part, W, face):
    """die x of a partition's E/W face (face given in die terms)"""
    x0 = part["origin_um"][0]
    return x0 + W if face == "E" else x0


def core_blocks(part, T, die_face, reach):
    """die-y intervals of the partition's die face that a hard core (+reach) touches: a seam pin there has no route inward"""
    W, H = T["outline_um"]
    fx, fy = FLIP[part.get("orient", "R0")]
    ox, oy = part["origin_um"]
    out = []
    for h in T.get("hard_cores") or []:
        x0, y0 = h["origin_um"]
        x1, y1 = x0 + h["outline_um"][0], y0 + h["outline_um"][1]
        dx0, dx1 = sorted((ox + (W - x0 if fx else x0), ox + (W - x1 if fx else x1)))
        dy0, dy1 = sorted((oy + (H - y0 if fy else y0), oy + (H - y1 if fy else y1)))
        edge = ox + W if die_face == "E" else ox
        if (die_face == "E" and edge - dx1 <= reach) or (die_face == "W" and dx0 - edge <= reach):
            out.append((dy0 - reach, dy1 + reach))
    return out


class Reach:
    """ROUTE-PROBE (rev 3): free-cell components of a piece type on the cutroute_stage grid (blocked = inside a hard core grown
    by halo, the rule cutroute_stage.route uses).  A seam window is routable inward iff its face cells reach the component the
    old (routed) window reached: a window that only touches a pocket closed by cores and the outline has no route."""

    def __init__(self, grid=8.64, halo=4.32):
        self.grid, self.halo, self.cache = grid, halo, {}

    def labels(self, tn, T):
        if tn in self.cache:
            return self.cache[tn]
        W, H = T["outline_um"]
        g, h = self.grid, self.halo
        nx, ny = int(W // g) + 1, int(H // g) + 1
        boxes = [(c["origin_um"][0], c["origin_um"][1], c["origin_um"][0] + c["outline_um"][0], c["origin_um"][1] + c["outline_um"][1])
                 for c in T.get("hard_cores") or []]
        free = [[not any(r[0] - h < i * g < r[2] + h and r[1] - h < j * g < r[3] + h for r in boxes) for j in range(ny)] for i in range(nx)]
        lab = [[-1] * ny for _ in range(nx)]
        k = 0
        for i0 in range(nx):
            for j0 in range(ny):
                if not free[i0][j0] or lab[i0][j0] >= 0:
                    continue
                st = [(i0, j0)]
                lab[i0][j0] = k
                while st:
                    i, j = st.pop()
                    for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                        if 0 <= a < nx and 0 <= b < ny and free[a][b] and lab[a][b] < 0:
                            lab[a][b] = k
                            st.append((a, b))
                k += 1
        self.cache[tn] = (lab, nx, ny)
        return self.cache[tn]

    def comps(self, tn, T, part, die_face, die_ivals):
        """components the face cells of the die-y intervals reach (the face cell itself may be blocked: the route's end cell
        is always free, so its free neighbours count)"""
        lab, nx, ny = self.labels(tn, T)
        W, H = T["outline_um"]
        fx, fy = FLIP[part.get("orient", "R0")]
        oy = part["origin_um"][1]
        local_e = (die_face == "E") != bool(fx)
        i = nx - 1 if local_e else 0
        out = set()
        for a, b in die_ivals:
            ya, yb = sorted(((H - (y - oy)) if fy else (y - oy)) for y in (a, b))
            for j in range(max(0, int(ya // self.grid)), min(ny - 1, int(yb // self.grid) + 1) + 1):
                for ii, jj in ((i, j), (i + (-1 if local_e else 1), j), (i, j - 1), (i, j + 1)):
                    if 0 <= ii < nx and 0 <= jj < ny and lab[ii][jj] >= 0:
                        out.add(lab[ii][jj])
        return out


def ivals(p):
    """occupied intervals of a port on its edge: its segments when it has them, else its window"""
    segs = p.get("segments") or []
    return [tuple(g["window_um"]) for g in segs] if segs else [tuple(p["window_um"])]


def clash(shapes, busy, d=0.0, clear=0.0):
    """closed spans `shapes` shifted by d come closer than `clear` to a busy span (touching ends share a track)"""
    return any(sa + d < b + clear - 1e-6 and a - clear + 1e-6 < sb + d for sa, sb in shapes for a, b in busy)


def place(want, shapes, lo, hi, busy, clear=0.0, snap=0.0):
    """shift d (span centre -> want + residual) for a rigid set of closed intervals `shapes` inside [lo, hi], at least `clear`
    from every busy interval, d a multiple of `snap` (when > 0); the d nearest to want - current centre wins (None when nothing fits)"""
    a0, b0 = min(a for a, _ in shapes), max(b for _, b in shapes)
    c0 = 0.5 * (a0 + b0)
    d_lo, d_hi = lo - a0, hi - b0
    if d_lo > d_hi + 1e-9:
        return None
    dw = want - c0
    raw = [(min(max(dw, d_lo), d_hi), 0)]
    for a, b in busy:
        for sa, sb in shapes:
            raw += [(a - clear - sb, -1), (b + clear - sa, 1)]
    cands = []
    for d, way in raw:
        if snap > 0:
            k = d / snap
            ks = {math.floor(k + 1e-9), math.ceil(k - 1e-9)} if way == 0 else {math.floor(k + 1e-9) if way < 0 else math.ceil(k - 1e-9)}
            cands += [round(k_ * snap, 6) for k_ in ks]
        else:
            cands.append(d)
    best = None
    for d in cands:
        if not (d_lo - 1e-9 <= d <= d_hi + 1e-9):
            continue
        if clash(shapes, busy, d, clear):
            continue
        if best is None or abs(d - dw) < abs(best - dw):
            best = d
    return best


def reorder(raw, pref, margin=8.64, only=None, min_move=4.32, core_reach=4.32 + 8.64, probe=True, tries=64):
    new = copy.deepcopy(raw)
    TT = new["partition_types"]
    parts = {r["name"]: r for r in new["partitions"]}
    ports = {p["id"]: p for p in new["ports"]}
    lanes = {l["id"]: l for l in new["lanes"]}
    by_port_lane = {pid: l["id"] for l in new["lanes"] for pid in l["ports"]}
    rx = re.compile(only) if only else None
    pairs = pref.get("pairs") or {}
    for S, tt in pairs.items():
        if not (isinstance(tt, (list, tuple)) and len(tt) == 2 and all(isinstance(v, str) and v for v in tt) and tt[0] != tt[1]):
            raise Refuse(f"{S}: pairs entry must be [piece-0 type, piece-1 type], two different names (got {tt!r})")
        # NO-SEAM (review of #387): a named pair that is not used, or that shares no port, is a refusal, not "0 moved"
        if not (pref.get("cut_window_pref") or {}).get(S):
            raise Refuse(f"{S}: pair {tt[0]} | {tt[1]} is named but has no cut_window_pref entry")
        if not any({parts.get(p["src"]["part"], {}).get("type"), parts.get(p["dst"]["part"], {}).get("type")} == set(tt) for p in new["ports"]):
            raise Refuse(f"{S}: no seam found: no port between partitions of {tt[0]} and {tt[1]}")
    jobs = []
    for S, ents in sorted((pref.get("cut_window_pref") or {}).items()):
        if rx and not rx.search(S):
            continue
        for key, along in ents:
            m = re.fullmatch(r"(\d+)>(\d+):(.+)", re.sub(r"\\(.)", r"\1", key))
            if not m:
                raise Refuse(f"{S}: route key {key!r} is not <frm>><to>:<stem>")
            f, t, stem = m.groups()
            if S in pairs and not {f, t} <= {"0", "1"}:
                raise Refuse(f"{S} {key}: a named pair has pieces 0 and 1 only")
            ta = pairs[S][int(f)] if S in pairs else (S if f == "0" else S + "e")
            tb = pairs[S][int(t)] if S in pairs else (S if t == "0" else S + "e")
            if ta not in TT or tb not in TT:
                raise Refuse(f"{S}: piece types {ta}/{tb} not in the plan")
            # SVC-SEAM 12-19: a second cut route of one leaf is named <stem>_p_<n> (o_u_rsv_13_Q_p_2); such a stem is the bus name itself
            ob, ib = (f"o_{stem}", f"i_{stem}") if re.search(r"_p_\d+$", stem) else (f"o_{stem}_p", f"i_{stem}_p")
            hits = [p for p in new["ports"] if p["src"]["bus"] == ob and p["dst"]["bus"] == ib
                    and parts.get(p["src"]["part"], {}).get("type") == ta and parts.get(p["dst"]["part"], {}).get("type") == tb
                    and f"piece {f} -> {t}" in str(lanes.get(by_port_lane.get(p["id"]), {}).get("note", "")) + str(p.get("note", ""))]
            if not hits:
                raise Refuse(f"{S} {key}: no cut-route port {ta}.{ob} -> {tb}.{ib}")
            for p in hits:
                if p.get("face") not in ("E", "W"):
                    raise Refuse(f"{S} {key} {p['id']}: only E/W seam ports are moved (face {p.get('face')})")
                jobs.append(dict(S=S, key=f"{f}>{t}:{stem}", along=float(along), port=p["id"], ta=ta, tb=tb,
                                 width=int(p["width"]), lane=by_port_lane.get(p["id"])))
    moved_ids = {j["port"] for j in jobs}
    # every E/W port window, keyed by die edge x
    edges = {}
    for p in new["ports"]:
        if p.get("face") not in ("E", "W") or "window_um" not in p or p["src"]["part"] not in parts:
            continue
        sp = parts[p["src"]["part"]]
        x = round(edge_of(sp, TT[sp["type"]]["outline_um"][0], p["face"]), 3)
        edges.setdefault(x, []).append(p["id"])
    rep, busy_moved = [], {}
    RP = Reach()
    for j in sorted(jobs, key=lambda j: (-j["width"], j["port"])):
        p = ports[j["port"]]
        pa, pb = parts[p["src"]["part"]], parts[p["dst"]["part"]]
        Wa, Ha = TT[pa["type"]]["outline_um"]
        Wb, Hb = TT[pb["type"]]["outline_um"]
        x = round(edge_of(pa, Wa, p["face"]), 3)
        xb = round(pb["origin_um"][0] + (0.0 if p["face"] == "E" else Wb), 3)
        if abs(x - xb) > 1e-3:
            raise Refuse(f"{j['port']}: {pa['name']} / {pb['name']} do not abut on the {p['face']} seam ({x} vs {xb})")
        lo = max(pa["origin_um"][1], pb["origin_um"][1]) + margin
        hi = min(pa["origin_um"][1] + Ha, pb["origin_um"][1] + Hb) - margin
        a0, b0 = p["window_um"]
        shapes = ivals(p)
        want = to_die_y(pa, Ha, j["along"])
        busy = [iv for q in edges.get(x, []) if q not in moved_ids for iv in ivals(ports[q])]
        busy += busy_moved.get(x, [])
        opp = {"E": "W", "W": "E"}[p["face"]]
        blocks = core_blocks(pa, TT[pa["type"]], p["face"], core_reach) + core_blocks(pb, TT[pb["type"]], opp, core_reach)
        busy += blocks
        span = b0 - a0
        clear, snap = track_rule(p.get("layers"), new.get("layers"))
        busy = [(a, b) for a, b in busy if b > lo - span - clear and a < hi + span + clear]
        need = None
        if probe:
            need = (RP.comps(pa["type"], TT[pa["type"]], pa, p["face"], shapes), RP.comps(pb["type"], TT[pb["type"]], pb, opp, shapes))
        unroutable = []
        for _ in range(tries):
            d = place(want, shapes, lo, hi, busy + unroutable, clear, snap)
            if d is None:
                raise Refuse(f"{j['port']} {j['S']} {j['key']}: no free place for {len(shapes)} segment(s) spanning {span:.2f} um on edge "
                             f"x={x} in [{lo:.2f}, {hi:.2f}] (want {want:.2f}; {len(busy)} windows there, {len(unroutable)} unroutable)")
            if abs(d) < min_move and not clash(shapes, [iv for iv in busy if iv not in blocks], 0.0, clear):
                d = 0.0                               # a sub-min_move shift is not worth a re-pin when the old place is free
            cand = [(sa + d, sb + d) for sa, sb in shapes]
            if d == 0.0 or not probe or all(
                    not n or (RP.comps(pt["type"], TT[pt["type"]], pt, fc, cand) & n)
                    for pt, fc, n in ((pa, p["face"], need[0]), (pb, opp, need[1]))):
                break
            unroutable.append((min(a for a, _ in cand) - 1e-3, max(b for _, b in cand) + 1e-3))
        else:
            raise Refuse(f"{j['port']} {j['S']} {j['key']}: no routable place after {tries} probes")
        p["window_um"] = [round(a0 + d, 3), round(b0 + d, 3)]
        for g in p.get("segments") or []:
            g["window_um"] = [round(g["window_um"][0] + d, 3), round(g["window_um"][1] + d, 3)]
        busy_moved.setdefault(x, []).extend(ivals(p))
        c = 0.5 * (a0 + b0) + d
        L = sum(b - a for a, b in shapes)
        rep.append(dict(j, old=[a0, b0], new=p["window_um"], segments=len(p.get("segments") or []), want_die=round(want, 3),
                        displaced_um=round(abs(c - want), 2), probes_refused=len(unroutable), density_pins_per_um=round(j["width"] / L, 2) if L > 0 else None))
    # drop LANDREACH station rows on moved buses (they priced the old windows)
    touched = {}
    dropped = []
    moved_buses = {}
    for j in jobs:
        p = ports[j["port"]]
        moved_buses.setdefault(j["ta"], set()).add(p["src"]["bus"])
        moved_buses.setdefault(j["tb"], set()).add(p["dst"]["bus"])
        if j["lane"]:
            touched.setdefault(j["lane"], 0)
    lane_of_bus = {}
    for j in jobs:
        p = ports[j["port"]]
        lane_of_bus.setdefault((j["ta"], p["src"]["bus"]), set()).add(j["lane"])
        lane_of_bus.setdefault((j["tb"], p["dst"]["bus"]), set()).add(j["lane"])
    for tn, buses in moved_buses.items():
        T = TT[tn]
        keep = []
        for e in T.get("internal_stations") or []:
            b = str(e.get("conn", ""))[4:]
            if b in buses and str(e.get("note", "")).startswith(NOTE):
                n = len(e.get("regs_um") or [])
                for lid in lane_of_bus.get((tn, b), ()):
                    touched[lid] = touched.get(lid, 0) + n
                dropped.append(dict(type=tn, conn=e["conn"], stations=n))
                continue
            keep.append(e)
        if "internal_stations" in T:
            T["internal_stations"] = keep
    for lid, n in touched.items():
        if n:
            l = lanes[lid]
            if int(l.get("fixed_cycles", 0)) < n:
                raise Refuse(f"{lid}: fixed_cycles {l.get('fixed_cycles', 0)} < dropped LANDREACH stations {n}")
            l["fixed_cycles"] = int(l["fixed_cycles"]) - n
    return new, dict(moves=rep, dropped_rows=dropped, lanes_repriced=sorted(touched),
                     moved=sum(1 for r in rep if r["new"] != r["old"]), routes=len(jobs))


def pair_args(specs):
    """--pair S=T0,T1 ... -> {S: [T0, T1]}"""
    out = {}
    for spec in specs or []:
        m = re.fullmatch(r"([^=,]+)=([^=,]+),([^=,]+)", spec)
        if not m:
            raise ValueError(f"--pair {spec!r}: want S=T0,T1")
        out[m.group(1)] = [m.group(2), m.group(3)]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan"); ap.add_argument("pref"); ap.add_argument("out")
    ap.add_argument("--rt", required=True)
    ap.add_argument("--margin", type=float, default=8.64)
    ap.add_argument("--min-move", type=float, default=4.32)
    ap.add_argument("--only")
    ap.add_argument("--core-reach", type=float, default=4.32 + 8.64)
    ap.add_argument("--no-probe", action="store_true", help="skip the ROUTE-PROBE component check (rev 2 behaviour)")
    ap.add_argument("--pair", action="append", default=[], metavar="S=T0,T1",
                    help="piece types of split S when they are not S | S+'e' (piece 0, piece 1); overrides PREF pairs")
    a = ap.parse_args(argv)
    try:
        pair_opt = pair_args(a.pair)
    except ValueError as e:
        ap.error(str(e))
    sys.path.insert(0, str(Path(a.rt) / "tools" / "die_plan"))
    import schema as S    # noqa: E402
    raw = json.loads(Path(a.plan).read_text())
    P0 = S.Plan(copy.deepcopy(raw))

    try:
        pref = json.loads(Path(a.pref).read_text())
        if pair_opt:
            pref = dict(pref, pairs=dict(pref.get("pairs") or {}, **pair_opt))
        new, rep = reorder(raw, pref, a.margin, a.only, a.min_move, a.core_reach, not a.no_probe)
    except Refuse as e:
        print("CUT_SEAM_REORDER REFUSE", e)
        return 2
    P1 = S.Plan(copy.deepcopy(new))
    lat = new.setdefault("latency", {}).setdefault("lanes", {})
    for lid in rep["lanes_repriced"]:          # same row form as cutroute_stage
        d1 = P1.lane_latency(lid)
        lat[lid] = dict(lat.get(lid) or {}, **{k: d1[k] for k in ("cycles", "natural", "fixed", "stations", "boundary", "faces", "pad") if k in d1})
    moved = [lid for lid in P0.lanes if lid not in rep["lanes_repriced"] and P0.lane_latency(lid) != P1.lane_latency(lid)]
    if moved:
        print("CUT_SEAM_REORDER REFUSE untouched lanes change latency:", moved[:8])
        return 2
    rep["lane_cycles"] = {lid: dict(before=P0.lane_latency(lid)["cycles"], after=P1.lane_latency(lid)["cycles"]) for lid in rep["lanes_repriced"]}
    out = Path(a.out)
    out.write_text(json.dumps(new, indent=1) + "\n")
    dl = Path(a.plan + ".drop_list")
    if dl.is_file():
        shutil.copyfile(dl, str(out) + ".drop_list")
    Path(str(out.with_suffix("")) + ".rep.json").write_text(json.dumps(rep, indent=1) + "\n")
    print(f"cut_seam_reorder: {rep['routes']} cut ports, {rep['moved']} moved, {len(rep['dropped_rows'])} LANDREACH rows dropped "
          f"(re-price with cutroute_stage), {len(rep['lanes_repriced'])} lanes repriced, worst displacement "
          f"{max([r['displaced_um'] for r in rep['moves']] or [0])} um -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
