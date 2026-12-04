"""die_input.json (+ optional, non-authoritative seed) -> die_plan.json + diecomp/lag.json + compile report.

    python3 tools/diecomp/compile.py physical/die_plan/<die>/die_input.json [--seed die_seed.json | --no-seed]
        --out DIR [--root .]

Passes: ingest (input.py) -> floorplan (slicing tree) -> orientation (face / wirelength) -> routes (adjacent instances
with declared ft capacity) -> pin windows (anchors, then partner propagation, then auto allocation) -> ft slot types
(grouped modulo mirrors) -> stations by distance (ft_reach.resize) -> plan (schema.py pins) -> lag.json
(Plan.lane_latency).  Nothing is copied from an earlier die_plan.json."""
import argparse
import copy
import gzip
import heapq
import json
import os
import math
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
TOOLS = Path(os.environ.get("DIECOMP_DIE_PLAN_TOOLS") or HERE.parent / "die_plan")
sys.path.insert(0, str(TOOLS))
sys.path.append(str(TOOLS.parent))
import floorplan as FPL  # noqa: E402
import input as I  # noqa: E402
import schema as S  # noqa: E402

HL, VL = ["M4", "M6"], ["M5", "M7"]
OPP = S.OPP
ORIENT_PREF = ("R0", "MY", "MX", "R180")
LAYERS = {L["name"]: L for L in S.ASAP7_LAYERS}
# compiler constants (die-independent); every one of them is listed in the compile report
DEFAULTS = dict(seal_um=8.64, rep_um=450.0, reach_margin=0.9, tap_layer="M9", auto_pins_per_um=4.0, auto_gap_um=8.0,
                pg_grid=[dict(layer=ly, width_um=0.48, pitch_um=8.64, offset_um=4.32, nets=["VDD", "VSS"])
                         for ly in ("M8", "M9")],
                die_layers=["M8", "M9"], die_use=["clock_spine", "pg"], phy_zone_guard_um=63.64)


class CompileError(ValueError):
    pass


def r6(x):
    return round(x, 6)


# ------------------------------------------------------------------------------------------------ geometry frames
def flip_axis(orient, face):
    """is the coordinate ALONG `face` mirrored by orient"""
    return orient in (("MX", "R180") if face in "EW" else ("MY", "R180"))


def tface(orient, face):
    if orient in ("MX", "R180") and face in "NS":
        return OPP[face]
    if orient in ("MY", "R180") and face in "EW":
        return OPP[face]
    return face


def xform(orient, origin, outline, g, to_die):
    """(face, [lo, hi], layers, order) between a type frame and the die frame (the mirrors are involutions)."""
    face, (a, b), lays, order = g
    other = tface(orient, face)
    typ = face if to_die else other
    ext = outline[1] if typ in "EW" else outline[0]
    base = origin[1] if typ in "EW" else origin[0]
    if not to_die:
        a, b = a - base, b - base
    if flip_axis(orient, typ):
        a, b = ext - b, ext - a
        order = "lsb_high" if order == "lsb_low" else "lsb_low"
    if to_die:
        a, b = a + base, b + base
    return other, [r6(a), r6(b)], list(lays), order


def same_geo(a, b):
    return (a[0] == b[0] and abs(a[1][0] - b[1][0]) < 2e-3 and abs(a[1][1] - b[1][1]) < 2e-3
            and list(a[2]) == list(b[2]) and a[3] == b[3])


def odd_tracks(lo, hi, pins, lays):
    """grow hi until every layer with an odd pin count has an odd usable-track count (mirror-symmetric pin pick)"""
    for _ in range(2000):
        if not any(len(range(i, pins, len(lays))) % 2 and S.usable_tracks(LAYERS[ln], ln, lo, hi) % 2 == 0
                   for i, ln in enumerate(lays)):
            return round(hi, 4)
        hi += 0.016
    raise CompileError(f"no odd-track window from {lo}")


def face_point(rect, face, win=None):
    x0, y0, x1, y1 = rect
    if face in "EW":
        c = (win[0] + win[1]) / 2 if win else (y0 + y1) / 2
        return (x1 if face == "E" else x0), c
    c = (win[0] + win[1]) / 2 if win else (x0 + x1) / 2
    return c, (y1 if face == "N" else y0)


# ------------------------------------------------------------------------------------------------ the compiler state
class Die:
    def __init__(self, inp, seed):
        self.inp = inp
        self.seed = seed or {}
        self.cores = I.cores(inp)
        self.inst = I.instances(inp)
        self.pol = inp["policy"]
        self.k = dict(DEFAULTS)
        if "seal_um" in self.pol:
            self.k["seal_um"] = self.pol["seal_um"]
        self.reach = float(self.pol["reach_um"])
        self.notes = []
        self.size = {n: tuple(self.cores[i["core"]]["outline_um"]) for n, i in self.inst.items()}
        self.flows = []
        for r in inp["dataflow"]:
            s, d = I.endpoint(r["from"]), I.endpoint(r["to"])
            self.flows.append((r, s, d))

    def port(self, inst, name):
        return next(p for p in self.cores[self.inst[inst]["core"]]["ports"] if p["name"] == name)

    def rect(self, n):
        x, y = self.origin[n]
        w, h = self.size[n]
        return (x, y, r6(x + w), r6(y + h))

    def centre(self, n):
        x0, y0, x1, y1 = self.rect(n)
        return (x0 + x1) / 2, (y0 + y1) / 2

    # -- pass: floorplan
    def floorplan(self):
        tree = self.seed.get("floorplan")
        self.bus_width = {}
        for row, s, d in self.flows:
            for n, p in (s, d):
                if n != "@die":
                    self.bus_width[(self.inst[n]["core"], p)] = row["width"]
        if tree is None:
            tree = FPL.row_fallback(self.inst, [(s[0], d[0]) for _, s, d in self.flows], self.size)
            self.notes.append("floorplan: no seed, dataflow-ordered single row")
        self.origin, self.gaps, self.outline = FPL.place(tree, self.size, self.k["seal_um"])
        self.neigh = {n: {f: [] for f in "NSEW"} for n in self.inst}
        lines = {}
        for n in self.inst:
            x0, y0, x1, y1 = self.rect(n)
            for f, line, lo, hi in (("E", x1, y0, y1), ("W", x0, y0, y1), ("N", y1, x0, x1), ("S", y0, x0, x1)):
                lines.setdefault((f, round(line, 2)), []).append((lo, hi, n))
        for (f, line), segs in lines.items():
            for lo, hi, n in segs:
                for lo2, hi2, m in lines.get((OPP[f], line), []):
                    a, b = max(lo, lo2), min(hi, hi2)
                    if b - a > 1.0:
                        self.neigh[n][f].append((m, a, b))

    # -- pass: orientation of instances that have functional ports
    def anchor_core(self):
        return {(a["core"], a["port"]): (a["face"], a["window_um"], a["layers"], a["order"])
                for a in self.seed.get("pin_anchors", []) if "core" in a}

    def port_die(self, n, port, orient, anchors):
        """(die face, die window or None) of a functional port"""
        core = self.inst[n]["core"]
        g = anchors.get((core, port))
        if g:
            d = xform(orient, self.origin[n], self.size[n], g, True)
            return d[0], d[1]
        f = self.port(n, port).get("face")
        return (tface(orient, f) if f else None), None

    def orientations(self):
        anchors = self.anchor_core()
        forced = self.seed.get("orient", {})
        self.orient = {n: forced.get(n, "R0") for n in self.inst}
        of = {}
        for _, s, d in self.flows:
            if s[0] != "@die" and d[0] != "@die":
                of.setdefault(s[0], []).append((s[1], d[0], d[1]))
                of.setdefault(d[0], []).append((d[1], s[0], s[1]))
        for it in range(4):
            changed = False
            for n, conns in of.items():
                if n in forced:
                    continue
                best = None
                for rank, o in enumerate(ORIENT_PREF):
                    away, dist = 0, 0.0
                    for port, m, mport in conns:
                        f, win = self.port_die(n, port, o, anchors)
                        if f is None:
                            continue
                        px, py = face_point(self.rect(n), f, win)
                        mf, mwin = self.port_die(m, mport, self.orient[m], anchors)
                        if it and mwin:
                            qx, qy = face_point(self.rect(m), mf, mwin)
                        else:
                            qx, qy = self.centre(m)
                        x0, y0, x1, y1 = self.rect(n)
                        mx0, my0, mx1, my1 = self.rect(m)
                        away += {"E": mx1 <= x1 + 1, "W": mx0 >= x0 - 1, "N": my1 <= y1 + 1, "S": my0 >= y0 - 1}[f]
                        dist += abs(px - qx) + abs(py - qy)
                    key = (away, round(dist, 1), rank)
                    if best is None or key < best[0]:
                        best = (key, o)
                if best and best[1] != self.orient[n]:
                    self.orient[n] = best[1]
                    changed = True
            if it and not changed:
                break

    # -- pass: routes through adjacent instances with ft capacity
    def route(self, row, s, d, anchors):
        sf, swin = self.port_die(s[0], s[1], self.orient[s[0]], anchors)
        df, dwin = self.port_die(d[0], d[1], self.orient[d[0]], anchors)

        def steps(n, face, win):
            for m, a, b in self.neigh[n][face]:
                if win is None or a - 1e-3 <= (win[0] + win[1]) / 2 <= b + 1e-3:
                    yield m

        def ft_ok(n, fin, fout):
            c = self.cores[self.inst[n]["core"]]
            ft = c.get("ft")
            if not ft:
                return False
            if not c.get("ports") or n not in self.orient:
                return True
            return tface(self.orient[n], fin) in ft["faces"] and tface(self.orient[n], fout) in ft["faces"]

        goal_c = self.centre(d[0])
        heap, seen, tick = [], set(), 0
        for face in ([sf] if sf else "NSEW"):
            for m in steps(s[0], face, swin):
                tick += 1
                heapq.heappush(heap, (1, 0, math.dist(self.centre(s[0]), self.centre(m)), tick, m, OPP[face],
                                      [(s[0], face)]))
        while heap:
            hops, turns, length, _, n, fin, path = heapq.heappop(heap)
            if n == d[0] and (df is None or fin == df):
                if dwin is None or any(m == path[-1][0] for m in steps(n, fin, dwin)):
                    return path + [(n, fin)]
            if (n, fin) in seen:
                continue
            seen.add((n, fin))
            for face in "NSEW":
                if face == fin or not ft_ok(n, fin, face):
                    continue
                for m, a, b in self.neigh[n][face]:
                    if any(p[0] == m for p in path):
                        continue
                    tick += 1
                    heapq.heappush(heap, (hops + 1, turns + (face != OPP[fin]),
                                          length + abs(self.centre(n)[0] - self.centre(m)[0])
                                          + abs(self.centre(n)[1] - self.centre(m)[1])
                                          + 1e-3 * abs(self.centre(m)[0] - goal_c[0]), tick, m, OPP[face],
                                          path + [(n, fin, face)]))
        raise CompileError(f"dataflow {row['id']}: no route {s} -> {d} through adjacent ft-capable instances")

    def routes(self):
        anchors = self.anchor_core()
        self.path = {}
        seeded = self.seed.get("routes", {})
        for row, s, d in self.flows:
            if row["id"] in seeded:
                self.path[row["id"]] = [tuple(x) for x in seeded[row["id"]]]
                continue
            if s[0] == "@die" or d[0] == "@die":
                if not row.get("io"):
                    raise CompileError(f"dataflow {row['id']}: die IO row without an io {{face}} entry")
                self.path[row["id"]] = None
                continue
            p = self.route(row, s, d, anchors)
            # [(src, out face)], [(ft inst, in face, out face)]..., [(dst, in face)]
            self.path[row["id"]] = p

    # -- pass: pin windows
    def lane_ends(self):
        """per lane the hops [(end a, end b)] and straight/turn pairs; an end = ('F', inst, port) | ('S', inst, lane, io)"""
        hops, ft = [], []
        for row, s, d in self.flows:
            p = self.path[row["id"]]
            if p is None:
                continue
            ends = [("F", s[0], s[1], p[0][1])]
            for n, fin, fout in p[1:-1]:
                i, o = ("S", n, row["id"], "i", fin), ("S", n, row["id"], "o", fout)
                ends += [i, o]
                ft.append((row, i, o))
            ends.append(("F", d[0], d[1], p[-1][1]))
            for k in range(0, len(ends), 2):
                hops.append((row, ends[k], ends[k + 1]))
        return hops, ft

    def key(self, end):
        if end[0] == "F":
            return ("F", self.inst[end[1]]["core"], end[2])
        return ("S", end[1], end[2], end[3])

    def get(self, end):
        """die-frame geometry of an end, or None"""
        g = self.geo.get(self.key(end))
        if g is None:
            return None
        n = end[1]
        orient = self.orient[n] if end[0] == "F" else "R0"
        return xform(orient, self.origin[n], self.size[n], g, True)

    def put(self, end, die_geo):
        n = end[1]
        orient = self.orient[n] if end[0] == "F" else "R0"
        self.geo[self.key(end)] = xform(orient, self.origin[n], self.size[n], die_geo, False)

    def windows(self, oracle=None):
        """oracle(end) -> die geometry: extraction mode, records the minimal anchor set instead of allocating."""
        hops, ft = self.lane_ends()
        self.geo, self.conflicts, self.allocated, self.picked = {}, [], [], []
        anchors = self.anchor_core()
        for (core, port), g in anchors.items():
            self.geo[("F", core, port)] = (g[0], list(g[1]), list(g[2]), g[3])
        for a in self.seed.get("pin_anchors", []):
            if "inst" in a:
                self.geo[("S", a["inst"], a["lane"], a["end"])] = (a["face"], a["window_um"], a["layers"], a["order"])
        cons = []      # (row, a, b, kind)
        for row, a, b in hops:
            cons.append((row, a, b, "abut"))
        for row, i, o in ft:
            if o[4] == OPP[i[4]]:
                cons.append((row, i, o, "straight"))
        at = {}
        for c in cons:
            at.setdefault(self.key(c[1]), []).append(c)
            at.setdefault(self.key(c[2]), []).append(c)

        def spread(queue):
            while queue:
                k = queue.pop()
                for row, a, b, _ in at.get(k, []):
                    for x, y in ((a, b), (b, a)):
                        g = self.get(x)
                        if g is None:
                            continue
                        want = (y[3] if y[0] == "F" else y[4], g[1], g[2], g[3])
                        have = self.get(y)
                        if have is None:
                            self.put(y, want)
                            queue.append(self.key(y))
                        elif not same_geo(have, want):
                            self.conflicts.append((row["id"], self.key(x), self.key(y)))

        spread(list(self.geo))
        order = []
        for row, a, b in hops:
            order += [(row, a), (row, b)]
        order.sort(key=lambda e: e[1][0] != "F")       # functional ports first: they are shared by every instance
        used = {}
        for row, end in order:
            if self.get(end) is not None:
                continue
            if oracle:
                g = oracle(end)
                if g is None:
                    continue
                self.picked.append(end)
            else:
                g = self.allocate(row, end, used)
                self.allocated.append(end)
            self.put(end, g)
            spread([self.key(end)])
        for o in self.seed.get("pin_overrides", []):
            self.geo[tuple(o["key"])] = (o["face"], o["window_um"], o["layers"], o["order"])
        self.conflicts = sorted(set(self.conflicts), key=str)

    def allocate(self, row, end, used):
        face = end[3] if end[0] == "F" else end[4]
        n = end[1]
        lays = HL if face in "EW" else VL
        pins = row["width"] + 1
        rect = self.rect(n)
        base, top = (rect[1], rect[3]) if face in "EW" else (rect[0], rect[2])
        other = [m for m in self.neigh[n][face]]
        if end[0] == "S" and other:
            base, top = max(base, other[0][1]), min(top, other[0][2])
        taken = used.setdefault((n if end[0] == "S" else self.inst[n]["core"], face), [])
        lo = base + 10.0
        while True:
            hi = odd_tracks(lo, S.window_for(lo, pins, lays, per_um=self.k["auto_pins_per_um"]), pins, lays)
            clash = [t for t in taken if lo < t[1] + 1e-3 and t[0] < hi + 1e-3]
            if not clash:
                break
            lo = max(t[1] for t in clash) + self.k["auto_gap_um"]
        if hi > top:
            raise CompileError(f"{row['id']}: no free {pins}-pin window on {n} face {face}")
        taken.append((lo, hi))
        return face, [r6(lo), r6(hi)], lays, "lsb_low"

    # -- pass: ft slots (types are given by the die file; the die decides what crosses them)
    def ft_slots(self):
        _, ft = self.lane_ends()
        per = {}
        for row, i, o in ft:
            gi, go = self.get(i), self.get(o)
            if gi is None or go is None:
                raise CompileError(f"{row['id']}: ft slot in {i[1]} has no pin window")
            per.setdefault(i[1], []).append((row, gi, go))
        names = self.seed.get("slot_names", {})
        self.slot_name, self.type_slots, self.slot_conflicts = {}, {}, []
        forced = self.seed.get("orient", {})
        by_type = {}
        for n, i in self.inst.items():
            by_type.setdefault(i["core"], []).append(n)
        for tn, members in by_type.items():
            ref = {}
            has_ports = bool(self.cores[tn].get("ports"))
            members = sorted(members, key=lambda n: -len(per.get(n, [])))
            for n in members:
                orients = [self.orient[n]] if has_ports or n in forced else list(ORIENT_PREF)
                best = None
                for o in orients:
                    geo = []
                    for row, gi, go in per.get(n, []):
                        a = xform(o, self.origin[n], self.size[n], gi, False)
                        b = xform(o, self.origin[n], self.size[n], go, False)
                        sig = (a[0], b[0], row["width"], tuple(a[1]), tuple(b[1]), tuple(a[2]), tuple(b[2]), a[3], b[3])
                        geo.append((row["id"], sig))
                    hit = sum(1 for _, sig in geo if sig in ref.values())
                    if best is None or hit > best[0]:
                        best = (hit, o, geo)
                _, o, geo = best
                self.orient[n] = o
                for lid, sig in sorted(geo, key=lambda g: str(g[1])):
                    name = names.get(f"{n}|{lid}")
                    if name is None:
                        name = next((k for k, v in ref.items() if v == sig
                                     and k not in [self.slot_name.get((n, x)) for x, _ in geo]), f"f{len(ref)}")
                    if name in ref and ref[name] != sig:
                        self.slot_conflicts.append((tn, n, lid, name))
                    ref.setdefault(name, sig)
                    self.slot_name[(n, lid)] = name
            self.type_slots[tn] = ref

    # -- emit
    def stations(self, outline, gi, go):
        def pt(face, win):
            return face_point((0, 0, outline[0], outline[1]), face, list(win))
        (x0, y0), (x1, y1) = pt(*gi), pt(*go)
        d = abs(x1 - x0) + abs(y1 - y0)
        return max(1, math.ceil(d / (self.reach * self.k["reach_margin"] - 20)) - 1)

    def internal(self, core, buses):
        out = []
        step = self.reach * self.k["reach_margin"] - 20
        leaf = self.seed.get("core_place", {}).get(core["id"], {}).get("leaf_um", {})
        by = {b["name"]: b for b in buses}
        for a, b in core.get("internal_paths", []):
            if a not in by or b not in by or "window_um" not in by[a] or "window_um" not in by[b]:
                continue
            o = core["outline_um"]
            p0 = face_point((0, 0, o[0], o[1]), by[a]["face"], by[a]["window_um"])
            p1 = face_point((0, 0, o[0], o[1]), by[b]["face"], by[b]["window_um"])
            ln = abs(p1[0] - p0[0]) + abs(p1[1] - p0[1])
            cnt = max(0, math.ceil(ln / step) - 1)
            regs = []
            for k in range(1, cnt + 1):
                d = ln * k / (cnt + 1)
                dx = abs(p1[0] - p0[0])
                if d <= dx:
                    regs.append([round(p0[0] + math.copysign(d, p1[0] - p0[0]), 3), round(p0[1], 3)])
                else:
                    regs.append([round(p1[0], 3), round(p0[1] + math.copysign(d - dx, p1[1] - p0[1]), 3)])
            e = dict(conn=f"{a}->{b}", from_um=list(p0), to_um=list(p1), regs_um=regs,
                     bits=by[a]["width"] + 1)
            if a in leaf or b in leaf:
                e["leaf_um"] = leaf.get(a) or leaf.get(b)
            out.append(e)
        return out

    def hard_cores(self, core):
        place = self.seed.get("core_place", {}).get(core["id"], {}).get("insts", {})
        out = []
        for h in core.get("cores", []):
            e = {k: v for k, v in h.items() if k != "views"}
            e.update({k: v["locator"] for k, v in (h.get("views") or {}).items() if k in ("lef", "lib")})
            e.update(place.get(h["inst"], {}))
            out.append(e)
        return out

    def emit(self):
        inp = self.inp
        types, ports, lanes = {}, [], []
        grid = self.pol["grid_um"]
        turning = set()
        formula = {}
        for t, c in self.cores.items():
            w, h = c["outline_um"]
            snap = lambda v: round(round(v / grid) * grid, 4)  # noqa: E731
            ty = dict(module=c["module"], outline_um=[w, h], hard=False,
                      clock=dict(tap_um=[snap(w / 2), snap(h / 2)], layer=self.k["tap_layer"],
                                 insertion_ps=inp["clock"].get("insertion_ps", 250)),
                      reset=dict(sync_stages=inp["reset"]["sync_stages"]))
            glue = c.get("glue", {})
            for k in ("sources", "nets"):
                if k in glue:
                    ty[k] = glue[k]
            place = self.seed.get("core_place", {}).get(t, {}).get("insts", {})
            seats = self.seed.get("content_place", {}).get(t, {})
            ty["contents"] = [dict(x, **seats.get(x["inst"], {})) for x in glue.get("contents", [])]
            if c.get("cores"):
                ty["hard_cores"] = self.hard_cores(c)
            buses = []
            for p in c.get("ports", []):
                e = {k: p[k] for k in ("name", "dir", "kind", "leaf") if k in p}
                e["width"] = p.get("width", self.bus_width.get((t, p["name"])))
                g = self.geo.get(("F", t, p["name"]))
                if g:
                    e.update(face=g[0], window_um=list(g[1]), layers=list(g[2]), order=g[3])
                buses.append(e)
            ty["buses"] = buses
            slots = []
            for name, (fi, fo, width, wi, wo, li, lo_, oi, oo) in self.type_slots.get(t, {}).items():
                formula[(t, name)] = self.stations(c["outline_um"], (fi, wi), (fo, wo))
                e = dict(name=name, in_face=fi, out_face=fo, width=width,
                         stations=self.seed.get("stations", {}).get(t, {}).get(name, formula[(t, name)]),
                         in_window_um=list(wi), out_window_um=list(wo))
                if li == lo_ and oi == oo:
                    e.update(layers=list(li), order=oi)
                else:
                    turning.add((t, f"{name}_i"))
                    turning.add((t, f"{name}_o"))
                slots.append(e)
            if slots:
                ty["ft_slots"] = slots
            ist = self.internal(c, buses)
            if ist:
                ty["internal_stations"] = ist
            types[t] = ty
        self.formula_stations = formula
        parts = []
        for n in self.inst:
            e = dict(name=n, type=self.inst[n]["core"], origin_um=list(self.origin[n]), orient=self.orient[n])
            if n in self.straps:
                e["id_straps"] = self.straps[n]
            parts.append(e)
        for row, s, d in self.flows:
            lid = row["id"]
            p = self.path[lid]
            kind = row.get("kind", "data")
            ids = []
            if p is None:                                   # die IO: geometry follows the partition port
                q = dict(id=f"{lid}__0", src=dict(part=s[0], bus=s[1]), dst=dict(part=d[0], bus=d[1]),
                         width=row["width"], kind=kind)
                n, port = s if s[0] != "@die" else d
                core = self.inst[n]["core"]
                seeded_io = self.seed.get("io_geom", {}).get(lid)
                g = self.anchor_core().get((core, port))
                if g is None:
                    face = tface(self.orient[n], row["io"]["face"])
                    g = self.allocate(row, ("F", n, port, face), {})
                    g = xform(self.orient[n], self.origin[n], self.size[n], g, False)
                dg = xform(self.orient[n], self.origin[n], self.size[n], g, True)
                q.update(face=dg[0], window_um=dg[1], layers=dg[2], order=dg[3])
                if seeded_io:
                    q.update(seeded_io)
                    if "order" not in seeded_io:
                        q.pop("order", None)
                ports.append(q)
                ids.append(q["id"])
            else:
                chain = [(s[0], s[1], None)]
                for node in p[1:-1]:
                    chain.append((node[0], None, self.slot_name[(node[0], lid)]))
                chain.append((d[0], d[1], None))
                for k in range(len(chain) - 1):
                    a, b = chain[k], chain[k + 1]
                    sb = a[1] if a[2] is None else a[2] + "_o"
                    db = b[1] if b[2] is None else b[2] + "_i"
                    q = dict(id=f"{lid}__{k}", src=dict(part=a[0], bus=sb), dst=dict(part=b[0], bus=db),
                             width=row["width"], kind=kind)
                    if (self.inst[a[0]]["core"], sb) in turning or (self.inst[b[0]]["core"], db) in turning:
                        end = ("F", a[0], a[1], p[0][1]) if a[2] is None else \
                              ("S", a[0], lid, "o", p[k][2])
                        g = self.get(end)
                        q.update(face=g[0], window_um=g[1], layers=g[2], order=g[3])
                        for part, bus, slot in ((a[0], sb, a[2]), (b[0], db, b[2])):
                            if slot is None:
                                turning.add((self.inst[part]["core"], bus))
                    ports.append(q)
                    ids.append(q["id"])
            seeded = self.seed.get("port_ids", {}).get(lid)
            if seeded and len(seeded) == len(ids):
                for q, new_id in zip(ports[-len(ids):], seeded):
                    q["id"] = new_id
                ids = list(seeded)
            ln = dict(id=lid, ports=ids)
            if row.get("consumer") in self.params:
                ln["param"] = row["consumer"]
            for k in ("fixed_cycles", "beats"):
                if row.get(k):
                    ln[k] = row[k]
            lanes.append(ln)
        for (t, bus) in turning:                            # a turned bus keeps no type geometry (ports carry it)
            for b in types[t].get("buses", []):
                if b["name"] == bus:
                    for k in ("face", "window_um", "layers", "order"):
                        b.pop(k, None)
        W, H = self.outline
        seal = self.k["seal_um"]
        channels = [dict(rect_um=[0, 0, W, seal], reason="seal ring"),
                    dict(rect_um=[0, r6(H - seal), W, H], reason="seal ring"),
                    dict(rect_um=[0, seal, seal, r6(H - seal)], reason="seal ring"),
                    dict(rect_um=[r6(W - seal), seal, W, r6(H - seal)], reason="seal ring")]
        channels += [dict(rect_um=g, reason="reserve (floorplan gap)") for g in self.gaps]
        die = dict(inp["die"], outline_um=[W, H], period_ps=self.pol["period_ps"], reach_um=float(self.pol["reach_um"]),
                   rep_um=self.k["rep_um"], grid_um=grid,
                   layer_budget=dict(partition_signal_max=self.pol["signal_max"], die_layers=self.k["die_layers"],
                                     die_use=self.k["die_use"]),
                   pg=dict(partition_pg_max=self.pol["signal_max"], grid=self.k["pg_grid"]), channels=channels)
        if inp.get("io"):
            die["io"] = inp["io"]
        ck = inp["clock"]
        clock = dict(source=dict(part="@die", bus=ck["root"].split(".", 1)[1]), insertion_ps=ck.get("insertion_ps", 250),
                     common_latency_ps=ck.get("insertion_ps", 250), insertion_tol_ps=S.DEFAULT_CLOCK["insertion_tol_ps"],
                     neighbour_skew_ps=ck["skew_ps"], face_xing=S.DEFAULT_CLOCK["face_xing"],
                     spine=dict(layers=self.k["die_layers"], root_um=[round(round(W / 2 / grid) * grid, 4),
                                                                      round(round(H / 2 / grid) * grid, 4)],
                                topology="htree"))
        rs = inp["reset"]
        reset = dict(source=dict(part="@die", bus=rs["root"].split(".", 1)[1]),
                     **{k: v for k, v in rs.items() if k != "root"})
        self.plan = dict(schema=S.SCHEMA_ID, note=f"compiled by tools/diecomp from die_input {I.content_hash(inp)}",
                         die=die, partition_types=types, partitions=parts, ports=ports, lanes=lanes, clock=clock,
                         reset=reset, census={"none": "compiled plan: census follows the first bind"},
                         budgets=dict(S.DEFAULT_BUDGETS), latency=dict(lanes={}))

    # -- consumers that are pure functions of the dataflow
    def consumers(self, root):
        self.params = {c["id"] for c in self.inp["consumers"] if c["kind"] == "param"}
        root = Path(root)
        self.straps = {}
        for c in self.inp["consumers"]:
            st = c.get("straps")
            if not st:
                continue
            nxt = {(s[0], s[1]): d for _, s, d in self.flows}
            order = []
            for head in st["heads"]:
                node = nxt.get(I.endpoint(head))
                seen = set()
                while node and self.inst.get(node[0], {}).get("core") == st["core"] and node[0] not in seen:
                    seen.add(node[0])
                    order.append((node[0], head, len(seen) - 1))
                    node = nxt.get((node[0], st["out"]))
            sys.path.insert(0, str(Path(root) / "tools" / st["module_dir"]))
            mod = __import__(st["module"])
            mod.chain_order = lambda plan, _o=order: _o
            with tempfile.NamedTemporaryFile("w", suffix=".json") as f:
                f.write("{}")
                f.flush()
                result = mod.build(Path(f.name))
            for slot in result["ranks"][st["rank"]]["slots"]:
                self.straps[slot["part"]] = {k: slot["mask_params"][v] for k, v in st["values"].items()}

    def latency(self, path=None):
        model = S.Plan(copy.deepcopy(self.plan), path)
        import gen
        table = gen.latency_table(model)                    # the one latency authority: Plan.lane_latency
        self.plan["latency"] = dict(lanes=table)
        return dict(schema="diecomp.lag.v0", input_sha=I.content_hash(self.inp),
                    lanes={r["id"]: dict(table[r["id"]], consumer=r.get("consumer"), timing=r.get("timing", "unknown"))
                           for r, _, _ in self.flows})


# ------------------------------------------------------------------------------------------------ carried state
def keyed(lst):
    """list of dicts -> the key field that identifies its entries, or None"""
    if not lst or not all(isinstance(x, dict) for x in lst):
        return None
    for k in ("id", "name", "inst", "conn", "port"):
        v = [x.get(k) for x in lst]
        if all(isinstance(x, str) for x in v) and len(set(v)) == len(v):
            return k
    return None


def apply_carry(plan, ops):
    """ops: ["set", path, value] | ["del", path]; a path step is a dict key or {"k": field, "v": value} (list entry)"""
    for op in ops:
        cur, path = plan, op[1]
        for step in path[:-1]:
            if isinstance(step, dict):
                cur = next(x for x in cur if x.get(step["k"]) == step["v"])
            else:
                cur = cur.setdefault(step, {})
        last = path[-1]
        if isinstance(last, dict):
            idx = next((j for j, x in enumerate(cur) if x.get(last["k"]) == last["v"]), None)
            if op[0] == "del":
                cur.pop(idx)
            elif idx is None:
                cur.append(copy.deepcopy(op[2]))
            else:
                cur[idx] = copy.deepcopy(op[2])
        elif op[0] == "del":
            cur.pop(last, None)
        else:
            cur[last] = copy.deepcopy(op[2])
    return plan


def compile_die(inp, seed=None, root=None, carry=True, plan_path=None, lock=None, clock_lock=None):
    """-> (plan, lag, report, Die).  Raises CompileError / FloorplanError.  plan_path: where the plan's relative view
    / pin-table files resolve (schema.Plan)."""
    root = Path(root or HERE.parents[1])
    seed = flat_seed(seed)
    errs = I.check(inp)
    if errs:
        raise CompileError("; ".join(errs[:10]))
    D = Die(inp, seed)
    D.consumers(root)
    D.floorplan()
    D.orientations()
    D.routes()
    D.windows()
    D.ft_slots()
    D.emit()
    resized = []
    if D.seed.get("stations") is None:
        from ft_reach import resize as ft_resize
        resized = ft_resize(D.plan, reach_um=D.reach, margin=D.k["reach_margin"])
    ops = D.seed.get("carry", []) if carry else []
    land = inp["clock"].get("landing") if lock else None
    late = [op for op in ops if land and op[1][:2] == ["clock", "landing_network"]]
    apply_carry(D.plan, [op for op in ops if op not in late])
    landing_report = None
    if land:                                            # owned pass: needs the rest of the plan in place
        import landing as L
        net, landing_report = L.network(D.plan, land, lock, plan_path)
        D.plan["clock"].setdefault("landing_network", {}).update(net)
        apply_carry(D.plan, late)
    sites = inp["clock"].get("reserved_sites") if clock_lock else None
    sites_report = None
    if sites:                                           # after the clock: reserve the die clock cells' sites
        import reserved as R
        derived = R.derive(D.plan, sites, clock_lock, plan_path)
        R.apply(D.plan, derived, sites, D.seed.get("reserved_keep"), D.seed.get("reserved_drop"))
        sites_report = dict(types=len(sites["types"]), derived=sum(map(len, derived.values())),
                            seed_keep=sum(map(len, (D.seed.get("reserved_keep") or {}).values())),
                            seed_drop=sum(map(len, (D.seed.get("reserved_drop") or {}).values())))
    carried_latency = any(op[1][0] == "latency" for op in ops)
    if carried_latency:                                 # latency is never carried: recomputed on the final plan
        raise CompileError("seed carries latency fields: latency is compiler output only")
    lag = D.latency(plan_path)
    report = dict(schema="diecomp.report.v0", input_sha=I.content_hash(inp), seeded=bool(seed), notes=D.notes,
                  compiler_constants=D.k, partitions=len(D.plan["partitions"]), types=len(D.plan["partition_types"]),
                  ports=len(D.plan["ports"]), lanes=len(D.plan["lanes"]), seed_counts=seed_counts(D.seed),
                  pin_windows_auto=len(D.allocated), pin_conflicts=[list(map(str, x)) for x in D.conflicts],
                  slot_conflicts=[list(x) for x in D.slot_conflicts], stations_resized=resized, landing=landing_report, reserved_sites=sites_report)
    return D.plan, lag, report, D


def leaves(v):
    if isinstance(v, dict) and v:
        return sum(leaves(x) for x in v.values())
    if isinstance(v, list) and v and all(isinstance(x, dict) for x in v):
        return sum(leaves(x) for x in v)
    return 1


def flat_seed(seed):
    """seed.json groups its content by cause (a pass that lands deletes its group); the compiler sees the union"""
    if not seed or "groups" not in seed:
        return seed
    out = {}
    for gid in sorted(seed["groups"]):
        for k, v in seed["groups"][gid].items():
            if k in ("cause", "leaf_fields", "action"):
                continue
            if k == "floorplan":
                out[k] = v
            elif k == "stations":
                dst = out.setdefault(k, {})
                for kk, vv in v.items():
                    dst.setdefault(kk, {}).update(vv)
            elif isinstance(v, list):
                out.setdefault(k, []).extend(v)
            elif isinstance(v, dict):
                dst = out.setdefault(k, {})
                for kk, vv in v.items():
                    if isinstance(vv, dict):
                        dst.setdefault(kk, {}).update(vv)
                    else:
                        dst[kk] = vv
    return out


def seed_counts(seed):
    """the number to drive down, by seed kind"""
    c = {}
    if seed.get("floorplan") is not None:
        t = FPL.size_of_tree(seed["floorplan"])
        c["floorplan_instance_tokens"], c["floorplan_gaps"], c["floorplan_free_offsets"] = t
    for k in ("pin_anchors", "pin_overrides", "orient", "routes", "port_ids", "slot_names"):
        c[k] = len(seed.get(k, []))
    c["stations"] = sum(len(v) for v in (seed.get("stations") or {}).values())
    c["core_place_insts"] = sum(len(v.get("insts", {})) for v in seed.get("core_place", {}).values())
    for k in ("reserved_keep", "reserved_drop"):
        c[k] = sum(len(v) for v in (seed.get(k) or {}).values())
    c["carry_ops"] = len(seed.get("carry", []))
    c["carry_leaf_fields"] = sum(leaves(op[2]) if op[0] == "set" else 1 for op in seed.get("carry", []))
    return c


def side_dir(input_path):
    """where seed locks and outputs of a die file live: its own directory when that is already diecomp/"""
    d = Path(input_path).parent
    return d if d.name == "diecomp" else d / "diecomp"


def read_json(path):
    p = Path(path)
    if p.suffix == ".gz":
        return json.loads(gzip.decompress(p.read_bytes()))
    return json.loads(p.read_text())


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input")
    ap.add_argument("--seed")
    ap.add_argument("--no-seed", action="store_true")
    ap.add_argument("--no-carry", action="store_true", help="compile without the carried state (measurement)")
    ap.add_argument("--lock", help="measured count-align solve (default: <input dir>/diecomp/count_align.lock.json)")
    ap.add_argument("--clock-lock", help="die clock tree lock (default: <input dir>/diecomp/die_clock.lock.json)")
    ap.add_argument("--views", action="append", default=[])
    ap.add_argument("--tools", help="tools/die_plan that matches the die's plan schema")
    ap.add_argument("--plan-root", help="plan path whose directory resolves relative pin tables")
    ap.add_argument("--out", help="output directory (default: <input dir>/diecomp, never the live die_plan.json)")
    ap.add_argument("--root", default=str(HERE.parents[1]))
    ap.add_argument("--die-lock", help="die_lock.json: apply its ft-station entries (station_pass.py); default none")
    a = ap.parse_args(argv)
    if a.tools and Path(a.tools).resolve() != TOOLS.resolve():
        os.environ["DIECOMP_DIE_PLAN_TOOLS"] = a.tools
        os.execv(sys.executable, [sys.executable, "-B", __file__] + sys.argv[1:])
    out = Path(a.out) if a.out else side_dir(a.input)
    live = side_dir(a.input).parent / "die_plan.json"
    if (out / "die_plan.json").resolve() == live.resolve():
        print("diecomp FAIL: refusing to write the live die_plan.json")
        return 1
    try:
        inp, _ = I.load(a.input, a.views)
        seed = None
        if not a.no_seed:
            path = a.seed or (inp.get("hints") or {}).get("seed")
            if path:
                p = Path(path)
                seed = read_json(p if p.is_file() else Path(a.input).parent / path)
        lp = Path(a.lock) if a.lock else side_dir(a.input) / "count_align.lock.json"
        lock = read_json(lp) if lp.is_file() else None
        if inp["clock"].get("landing") and lock is None:
            raise CompileError(f"die declares clock.landing but there is no count-align lock at {lp}")
        cp = Path(a.clock_lock) if a.clock_lock else side_dir(a.input) / "die_clock.lock.json"
        clock_lock = read_json(cp) if cp.is_file() else None
        if inp["clock"].get("reserved_sites") and clock_lock is None:
            raise CompileError(f"die declares clock.reserved_sites but there is no die clock lock at {cp}")
        plan, lag, report, _ = compile_die(inp, seed, a.root, carry=not a.no_carry, plan_path=a.plan_root, lock=lock,
                                           clock_lock=clock_lock if not a.no_carry else None)
    except (CompileError, FPL.FloorplanError, I.InputError) as exc:
        print(f"diecomp FAIL: {exc}")
        return 1
    pending = None
    if a.die_lock:                                      # opt-in post-compile pass; no ft entry = nothing changes
        import station_pass as SP
        reqs = SP.requests(read_json(a.die_lock))
        if reqs:
            new, station = SP.apply(plan, reqs, a.plan_root or out / "die_plan.json", a.tools)
            out.mkdir(parents=True, exist_ok=True)
            (out / "station_report.json").write_text(json.dumps(station, indent=1) + "\n")
            if new is None:
                for r in station["refused"]:
                    print(f"diecomp FAIL: station pass {r['code']} {r['slot']}: {r['why']}")
                return 1
            plan = new
            for lid, row in lag["lanes"].items():
                row.update(new["latency"]["lanes"].get(lid, {}))
            pending = (SP, station)
    out.mkdir(parents=True, exist_ok=True)
    (out / "die_plan.json").write_text(json.dumps(plan, indent=1) + "\n")
    (out / "lag.json").write_text(json.dumps(lag, indent=1, sort_keys=True) + "\n")
    (out / "report.json").write_text(json.dumps(report, indent=1) + "\n")
    if pending:
        SP, station = pending
        mark = SP.pending(station, SP.sha(out / "die_plan.json"), "diecomp/compile --die-lock")
        (out / "EQUIVALENCE_PENDING.json").write_text(json.dumps(mark, indent=1) + "\n")
    print(f"diecomp: {report['types']} types, {report['partitions']} partitions, {report['ports']} ports, "
          f"{report['lanes']} lanes; seeds {report['seed_counts']} -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
