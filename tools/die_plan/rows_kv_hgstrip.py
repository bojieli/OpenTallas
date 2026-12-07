#!/usr/bin/env python3
"""rows_kv_hgstrip.py PLAN_IN PLAN_OUT REPORT   (KV-DIEPLAN 12-04; script row for row_gate, run from the launch tree root)

KV die re-plan that makes room for the two landing strips of every hgi column (KV-FLOORPLAN-REVIEW R1, KV-GRID pilot kv3_hgland_e):
every partition type that stands in an hgi column grows by 2 x STRIP um (a clear strip of STRIP um at each of the W and E ends, the
core columns, stations, taps and sites keep their relative place and move STRIP east in the type frame), every partition east of
a grown column moves east by the growth, the die outline grows by the sum, and every die-frame record follows the same piecewise
map  g(x) = x + STRIP * (#columns whose west edge <= x) + 2 * STRIP * (#columns whose east edge <= x):
partition origins, N/S port windows (E/W windows are y ranges and do not change), die.io rects (HBM PHY), die.pg rects, the clock
root.  Orientation does not matter: for a point of a grown partition the die-frame shift is (origin shift + STRIP) for R0 and MY alike.

PARAMETERS (env):  KV_HGSTRIP_W  strip width per end, um, multiple of the 8.64 lattice (default 129.6 = KV-GRID pilot; 95.04 for the
                                 50 um fan-out variant)
                   KV_HGSTRIP_TYPES  regex of the column types that carry strips (default ^kv3_hgi); types of other partitions that
                                 stand in the same x range (hub / io columns above and below) grow by the same amount so no hole opens
                   KV_HGSTRIP_FIT  0 = skip the ft station re-fit (report hops only)
SELF-GATES (exit non-zero, no READY): lattice; every partition lies inside one column or outside all; no type is shared between a
grown and an ungrown partition; die outline = old + 4 x STRIP exactly; no overlap, nothing outside the die; every grown type has all
hard cores / taps / sites inside its outline; E/W windows byte-identical, N/S windows keep their width and shift by the map; the
core-column spacing of every grown type is unchanged; hgi partitions count and types unchanged; other types byte-identical.
"""
import copy, json, math, os, re, sys
from pathlib import Path


G = 8.64
EPS = 1e-6
def r6(v):
    return round(v, 6)


def column_of(plan, regex):
    """x ranges (x0, x1) of the partitions whose type matches regex; one range must cover every such partition"""
    pt = plan["partition_types"]
    cols = {}
    for p in plan["partitions"]:
        if re.search(regex, p["type"]):
            x0 = p["origin_um"][0]
            cols[(r6(x0), r6(x0 + pt[p["type"]]["outline_um"][0]))] = 1
    return sorted(cols)


class Map:
    def __init__(self, cols, sw, se=None):
        self.cols, self.s, self.se = cols, sw, sw if se is None else se

    def d_origin(self, x):          # origin shift of a partition whose west edge is x
        return (self.s + self.se) * sum(1 for a, b in self.cols if b <= x + EPS)

    def inside(self, x):            # inside a grown column (west edge inclusive): +s on top
        return any(a - EPS <= x < b - EPS for a, b in self.cols)

    def g(self, x, east_edge=False):
        xx = x - 2 * EPS if east_edge else x
        return r6(x + self.d_origin(xx) + (self.s if self.inside(xx) else 0.0))


def map_sidecar_regions(M, side, plan, base):
    """Clock landing table regions (die-frame box_um, mode native_partition_origins: one box = the bounding box of the region's partitions)
    follow the die re-plan.  The as-built sidecar predates the base refloor (its boxes lie up to 2 x 112.32 um west of the base plan
    partitions), so a pure edge map would carry that stale offset (and puts edges strictly inside a grown column).  Each region box is
    therefore rebuilt as the bounding box of its partitions in the NEW plan (origin + type outline: a column partition grows with the
    column); the plain edge map x + d_origin(x) (column edge grows with the column) is computed alongside as a cross-check and counted.
    A region with a partition that is not in the plan keeps the edge map.  Returns (report, violations)."""
    rep, viol = dict(regions=0, boxes_changed=0, rebuilt_from_plan=0, edge_map_fallback=0, rebuilt_differs_from_edge_map=0,
                     stale_vs_base_plan=0, dx_max=0.0), []
    pt = plan["partition_types"]
    newp = {p["name"]: p for p in plan["partitions"]}
    bpt = base["partition_types"]
    oldp = {p["name"]: p for p in base["partitions"]}

    def bbox(parts, P, T):
        rs = [(P[n]["origin_um"][0], P[n]["origin_um"][1], P[n]["origin_um"][0] + T[P[n]["type"]]["outline_um"][0],
               P[n]["origin_um"][1] + T[P[n]["type"]]["outline_um"][1]) for n in parts]
        return [r6(min(r[0] for r in rs)), r6(min(r[1] for r in rs)), r6(max(r[2] for r in rs)), r6(max(r[3] for r in rs))]
    for r in side.get("regions") or []:
        bx = r.get("box_um")
        if not bx:
            continue
        rep["regions"] += 1
        a_, y0, b_, y1 = bx
        edge = [r6(a_ + M.d_origin(a_)), y0, r6(b_ + M.d_origin(b_)), y1]
        ps = r.get("parts") or []
        if ps and all(n in newp for n in ps):
            nb = bbox(ps, newp, pt)
            rep["rebuilt_from_plan"] += 1
            if nb != edge:
                rep["rebuilt_differs_from_edge_map"] += 1
            if all(n in oldp for n in ps) and max(abs(x - y) for x, y in zip(bx, bbox(ps, oldp, bpt))) > 1e-3:
                rep["stale_vs_base_plan"] += 1
        else:
            nb = edge
            rep["edge_map_fallback"] += 1
        if nb != list(bx):
            rep["boxes_changed"] += 1
            rep["dx_max"] = max(rep["dx_max"], abs(nb[0] - a_), abs(nb[2] - b_))
            r["box_um"] = nb
    # every partition centre falls in exactly one region box (the clock_landings rule when the table has no part_region)
    if side.get("regions") and "part_region" not in side:
        bad = []
        for p in plan["partitions"]:
            w, h = pt[p["type"]]["outline_um"]
            x, y = p["origin_um"][0] + w / 2, p["origin_um"][1] + h / 2
            n = sum(1 for r in side["regions"] if r["box_um"][0] <= x < r["box_um"][2] and r["box_um"][1] <= y < r["box_um"][3])
            if n != 1:
                bad.append([p["name"], n])
        rep["partitions_not_in_one_region"] = bad[:20]
        rep["partitions_checked"] = len(plan["partitions"])
        if bad:
            viol.append(f"{len(bad)} partition centres not in exactly one sidecar region: {bad[:5]}")
    return rep, viol


def shift_collector_geometry(side, gtypes, sw, base):
    """Type-local x coordinates of collector.types.<grown type> follow the plan: the re-plan moves every landing_contract point of a
    grown type by the west strip (east-face points included), so the sidecar copy does the same:
    bands[].rect_um, bus_geometry[].window_um of N/S faces (E/W windows are y ranges; the face x comes from the outline),
    local_sources[].xy_um / pin_xy_um / status_pins_xy_um / band.rect_um, children[] and mask.children[] points, mask.up_xy,
    collector_root_xy, reset_entry_um.  NOT moved: tree (the soft plan landing_contract.collector_tree wins,
    landing_collector.effective_tree) and edges[].hop_um (stale after the re-plan; the planner reads plan nodes).
    Self-check: a local source / child / root that equalled the base plan before must equal the shifted frame after."""
    n = dict(types=0, bands=0, ns_windows=0, local_sources=0, children=0, mask_points=0, roots=0, checked=0)
    bad = []

    def pt(v):
        if v:
            v[0] = r6(v[0] + sw)

    def rect(v):
        if v:
            v[0], v[2] = r6(v[0] + sw), r6(v[2] + sw)

    def points(d):
        pt(d.get("xy_um"))
        pt(d.get("pin_xy_um"))
        for q in d.get("status_pins_xy_um") or []:
            pt(q)
    for tn, t in ((side.get("collector") or {}).get("types") or {}).items():
        if tn not in gtypes:
            continue
        n["types"] += 1
        lc = (((base["partition_types"].get(tn) or {}).get("clock") or {}).get("landing_contract") or {})
        want = []
        bsrc = {q.get("name"): q for q in lc.get("collector_local_sources") or []}
        for q in t.get("local_sources") or []:
            o = bsrc.get(q.get("name"))
            for f in ("xy_um", "pin_xy_um"):
                if o and q.get(f) and o.get(f) and abs(q[f][0] - o[f][0]) < 0.05:
                    want.append((q, f, o[f][0] + sw))
        broot = lc.get("collector_root_xy")
        for f in ("collector_root_xy", "reset_entry_um"):
            if broot and t.get(f) and abs(t[f][0] - broot[0]) < 0.05:
                want.append((t, f, broot[0] + sw))
        for v in (t.get("bands") or {}).values():
            if v.get("rect_um"):
                rect(v["rect_um"])
                n["bands"] += 1
        for g in (t.get("bus_geometry") or {}).values():
            if g.get("face") in ("N", "S") and g.get("window_um"):
                g["window_um"] = [r6(x + sw) for x in g["window_um"]]
                n["ns_windows"] += 1
        for q in t.get("local_sources") or []:
            points(q)
            rect((q.get("band") or {}).get("rect_um"))
            n["local_sources"] += 1
        for q in t.get("children") or []:
            points(q)
            n["children"] += 1
        mk = t.get("mask") or {}
        mch = mk.get("children")          # an int count (no coordinates) for the 30 kv3_pv* types: nothing to shift
        for q in (mch if isinstance(mch, list) else []):
            points(q)
            n["mask_points"] += 1
        if mk.get("up_xy"):
            pt(mk["up_xy"])
            n["mask_points"] += 1
        for f in ("collector_root_xy", "reset_entry_um"):
            if t.get(f):
                pt(t[f])
                n["roots"] += 1
        for d, f, x in want:
            n["checked"] += 1
            if abs(d[f][0] - x) > 0.05:
                bad.append([tn, d.get("name"), f, d[f][0], r6(x)])
    n.update(shift_um=sw, not_moved="tree (plan collector_tree wins), edges[].hop_um (stale)", mismatches=bad[:10])
    viol = [f"{len(bad)} sidecar collector points not in the shifted frame: {bad[:3]}"] if bad else []
    return n, viol


def widen_die_ft_bands(plan, base, gtypes):
    """die_ft_bands[].span_um of an NS band is a type-frame x span (die_trial.ft_band_rects).  A band that covered the full
    old type width is a column road: it covers the full new width.  Left at the old width, its east edge falls inside the
    grown type and the die ownership map differs between instances (m4 GENDRY kv3_hgi_v7).  EW bands are y spans: kept.
    A partial NS span in a grown type has no rule here: named violation."""
    rep, viol = {}, []
    for tn in sorted(gtypes):
        t = plan["partition_types"][tn]
        old_w, new_w = base["partition_types"][tn]["outline_um"][0], t["outline_um"][0]
        for b in t.get("die_ft_bands") or []:
            if b.get("dir") != "NS":
                continue
            lo, hi = b["span_um"]
            if abs(lo) < EPS and abs(hi - old_w) < 1e-3:
                b["span_um"] = [lo, r6(new_w)]
                rep.setdefault(tn, []).append([[lo, hi], b["span_um"]])
            elif abs(hi - new_w) > 1e-3 or abs(lo) > EPS:
                viol.append(f"{tn}: partial NS die_ft_band {b['span_um']} in a grown type: no mapping rule")
    return rep, viol


def relay_sites_in_cores(plan, base, gtypes):
    """grown types: relay_sites move with the contents; -> ({type: [n sites, n inside a hard core]}, violations)"""
    def inside(t, x, y):
        return any(c["origin_um"][0] < x < c["origin_um"][0] + c["outline_um"][0] and c["origin_um"][1] < y < c["origin_um"][1] + c["outline_um"][1]
                   for c in t.get("hard_cores") or [])
    rep, viol = {}, []
    for tn in sorted(gtypes):
        t, b = plan["partition_types"][tn], base["partition_types"][tn]
        rs, rb = t.get("relay_sites") or {}, b.get("relay_sites") or {}
        if not rs:
            continue
        new = sum(inside(t, *v) for v in rs.values())
        old = sum(inside(b, *v) for v in rb.values())
        still = sum(1 for k, v in rs.items() if rb.get(k) == v)
        rep[tn] = [len(rs), new]
        if new > old or still:
            viol.append(f"{tn}: relay_sites not in the shifted frame ({new} inside a hard core, base {old}; {still} unmoved)")
    return rep, viol


def boxes_of(t):
    bx = [(c["origin_um"][0], c["origin_um"][1], c["origin_um"][0] + c["outline_um"][0], c["origin_um"][1] + c["outline_um"][1]) for c in t.get("hard_cores") or []]
    for c in t.get("contents") or []:
        for p in c.get("physical_parts") or []:
            if p.get("origin_um") and p.get("outline_um"):
                bx.append((p["origin_um"][0], p["origin_um"][1], p["origin_um"][0] + p["outline_um"][0], p["origin_um"][1] + p["outline_um"][1]))
    return bx


def dodge_all(t, q, margin=1.08):
    """station point q moved to the nearest point outside every hard core and every physical macro of the type (8.64 steps)"""
    w, h = t["outline_um"]
    bx = boxes_of(t)
    free = lambda x, y: 0.05 <= x <= w - 0.05 and 0.05 <= y <= h - 0.05 and not any(a - margin < x < c + margin and b - margin < y < d + margin for a, b, c, d in bx)  # noqa: E731
    x0, y0 = q
    if free(x0, y0):
        return [round(x0, 3), round(y0, 3)]
    for k in range(1, 120):
        for dx, dy in ((0, k), (0, -k), (k, 0), (-k, 0), (k, k), (-k, k), (k, -k), (-k, -k)):
            x, y = x0 + dx * G, y0 + dy * G
            if free(x, y):
                return [round(x, 3), round(y, 3)]
    return [round(x0, 3), round(y0, 3)]


def seam_paths(crossings, regs, port_point, slot_count):
    """The wire of every hop as lane_pin_hops measures it, through the mandatory slot pins.  -> per hop k (regs[k] -> regs[k+1]):
    list of (p0, p1, crossing index owning that piece or None)"""
    hops, cur, previous, index = [], [], regs[0], 1
    for i, (part, slot, a, b) in enumerate(crossings):
        pa, pb = port_point(a), port_point(b)
        cur.append((previous, pa, None))
        previous = pa
        count = slot_count(part, slot)
        for point in regs[index:index + count]:
            cur.append((previous, point, i))
            hops.append(cur)
            cur, previous = [], point
        index += count
        cur.append((previous, pb, i))
        previous = pb
    cur.append((previous, regs[-1], None))
    hops.append(cur)
    return hops


def seam_stations(path, starts, k, usable, limit=405.0, margin=10.0):
    """Stations for one over-long hop, ON its real wire, as many as the length needs.  usable: crossing indices whose slot may
    take a station.  -> [(crossing, insert index in the slot's reg list, die point)] in wire order; [] if no piece is usable"""
    length = lambda p, q: abs(p[0] - q[0]) + abs(p[1] - q[1])
    total = sum(length(p, q) for p, q, _ in path)
    n = max(1, int(-(-total // (limit - margin))) - 1)
    spans, run = [], 0.0
    for p, q, o in path:
        d = length(p, q)
        if o in usable and d > 0:
            spans.append((run, run + d, p, q, o))
        run += d
    out = []
    for j in range(1, n + 1):
        t = total * j / (n + 1)
        if not spans:
            break
        a, b, p, q, o = min(spans, key=lambda v: max(v[0] - t, 0.0, t - v[1]))
        u = min(max(t, a), b) - a
        dx = q[0] - p[0]
        if u <= abs(dx):                                   # Manhattan: x first, then y
            pt = [p[0] + (u if dx >= 0 else -u), p[1]]
        else:
            pt = [q[0], p[1] + ((u - abs(dx)) if q[1] >= p[1] else -(u - abs(dx)))]
        out.append((o, max(0, k - starts[o] + 1), pt))
    return out


def refit_insert(plan, base, grown, rep, R, S, limit=405.0, rounds=8):
    """ft stations are kept where they stand (they sit in streets); every hop over the limit gets one station at the midpoint of
    the hop (moved off hard cores) inserted into the slot of the type that owns both ends; boundary legs whose far end belongs to
    another type are reported, not moved.  Shared types change for every use, so the loop re-measures the whole die each round."""
    import check as C
    P0 = S.Plan(copy.deepcopy(plan))
    rep["refit_rounds"] = []
    gset = set(grown)
    for rnd in range(rounds):
        over = R.new_hop_overs(base, plan, limit)
        rep["refit_rounds"].append(dict(round=rnd, lanes_over=len(over)))
        if not over:
            break
        Pn = S.Plan(copy.deepcopy(plan))
        want = {}                     # (type, slot) -> {reg index: (die midpoint, part)}
        seam = {}                     # (type, slot) -> {insert index: (die points in wire order, part)}
        stuck = {}
        for lid in over:
            try:
                xs = Pn.lane_crossings(lid)
                _pts, regs, info = C.lane_geometry(Pn, lid)
                hops = C.lane_pin_hops(Pn, lid, regs)
            except Exception:
                continue
            starts, idx = [], 1
            for x in info:
                starts.append(idx)
                idx += int(x["stations"])
            for k, h in enumerate(hops):
                if h <= limit + 1e-6:
                    continue
                done = False
                for i, x in enumerate(info):
                    a0, a1 = starts[i], starts[i] + int(x["stations"])
                    if x["part"] in gset and a0 <= k and k + 1 < a1 and x.get("slot"):
                        tn = Pn.parts[x["part"]]["type"]
                        j = k - a0                         # slot reg index of the earlier end
                        mid = [(regs[k][0] + regs[k + 1][0]) / 2, (regs[k][1] + regs[k + 1][1]) / 2]
                        want.setdefault((tn, x["slot"]), {}).setdefault(j, (mid, x["part"]))
                        done = True
                        break
                if not done:
                    # seam hop (an end in another slot / endpoint): the detour through the mandatory pins is the length, so the
                    # stations go on that wire (HG-WIDEN-PLAN 12-06: a station put on the type's declared face left 37 KV hops
                    # unchanged and added one per round)
                    paths = seam_paths(xs, regs, Pn.port_point, lambda p_, s_: int((Pn.slot(p_, s_) or {}).get("stations", 1)))
                    usable = {i for i, x in enumerate(info) if x["part"] in gset and x.get("slot")}
                    if k < len(paths):
                        got = {}
                        for i, at, pt_die in seam_stations(paths[k], starts, k, usable, limit):
                            got.setdefault((i, at), []).append(pt_die)
                        for (i, at), pts in got.items():
                            key = (Pn.parts[info[i]["part"]]["type"], info[i]["slot"])
                            seam.setdefault(key, {}).setdefault(at, (pts, info[i]["part"]))
                            done = True
                if not done:
                    stuck[f"{lid}:{k}"] = round(h, 1)
        if not want and not seam:
            rep["refit_rounds"][-1]["stuck"] = stuck
            break
        ins = 0
        for key, rows in want.items():           # ONE apply per slot: two passes would shift the indices of the second
            for j, (mid, part) in rows.items():
                seam.setdefault(key, {}).setdefault(j + 1, ([mid], part))
        for (tn, sl), rows in seam.items():
            t = plan["partition_types"][tn]
            sd = next(x for x in t["ft_slots"] if x["name"] == sl)
            regs = sd["regs_um"]
            for at in sorted(rows, reverse=True):
                pts, part = rows[at]
                regs[at:at] = [dodge_all(t, Pn.to_type(part, q)) for q in pts]
                ins += len(pts)
            sd["stations"] = len(regs)
            sd.pop("bit_sites_um", None)
            sd.pop("bit_site_cell_um", None)
        rep["refit_rounds"][-1]["stations_inserted"] = ins
        rep["refit_rounds"][-1]["stuck"] = stuck
    rep["lane_cycles_changed"] = R.relatency(plan, P0)
    rep["ft_slots_stations_changed"] = {}
    for tn in sorted({q["type"] for q in plan["partitions"] if q["name"] in gset}):
        for x in plan["partition_types"][tn].get("ft_slots") or []:
            y = next((z for z in base["partition_types"][tn]["ft_slots"] if z["name"] == x["name"]), None)
            if y and len(y.get("regs_um", [])) != len(x.get("regs_um", [])):
                rep["ft_slots_stations_changed"][f"{tn}.{x['name']}"] = [len(y["regs_um"]), len(x["regs_um"])]
    rep["lanes_cycles_added_total"] = sum(v[1] - v[0] for v in rep["lane_cycles_changed"].values() if isinstance(v[0], int))


def main(argv):
    pin, pout, report = argv[:3]
    asbuilt = None
    if "--asbuilt" in argv[3:]:
        asbuilt = argv[argv.index("--asbuilt") + 1]      # as-built json whose clock_landing_table sidecar carries die-frame region boxes
    tools = Path(os.environ.get("OT_KVS_TOOLS") or os.environ.get("OT_DIE_PLAN_TOOLS") or Path.cwd() / "tools" / "die_plan")
    sys.path.insert(0, str(tools))
    import rigid_refloor as R
    import schema as S
    import frame_shift as FS
    s = float(os.environ.get("KV_HGSTRIP_WW") or os.environ.get("KV_HGSTRIP_W", "129.6"))       # west strip
    se = float(os.environ.get("KV_HGSTRIP_WE") or os.environ.get("KV_HGSTRIP_W", "129.6"))      # east strip
    tot = s + se
    rx = os.environ.get("KV_HGSTRIP_TYPES", r"^kv3_hgi")
    viol, rep = [], {}
    for nm, v in (("west", s), ("east", se)):
        if abs(v / G - round(v / G)) > 1e-6:
            viol.append(f"{nm} strip {v} not on the {G} lattice")
    base = json.loads(Path(pin).read_text())
    plan = copy.deepcopy(base)
    pt, parts = plan["partition_types"], {p["name"]: p for p in plan["partitions"]}
    cols = column_of(plan, rx)
    rep["columns"] = cols
    M = Map(cols, s, se)
    # which partitions stand in a column: x range equals a column
    grown = {}
    for n, p in parts.items():
        x0 = p["origin_um"][0]
        w = pt[p["type"]]["outline_um"][0]
        hit = [c for c in cols if abs(c[0] - x0) < EPS and abs(c[1] - (x0 + w)) < EPS]
        straddle = [c for c in cols if (x0 < c[1] - EPS and x0 + w > c[0] + EPS) and not hit]
        if hit:
            grown[n] = p["type"]
        elif straddle:
            viol.append(f"{n} [{x0},{x0 + w}] straddles column {straddle[0]}")
    gtypes = sorted(set(grown.values()))
    for n, p in parts.items():
        if p["type"] in gtypes and n not in grown:
            viol.append(f"{n} of grown type {p['type']} stands outside the columns")
    rep["grown_partitions"] = len(grown)
    rep["grown_types"] = gtypes
    rep["grown_by_kind"] = {k: sum(1 for n in grown if n.startswith(k)) for k in ("hgi_", "hub_", "io_")}
    W0, H0 = plan["die"]["outline_um"]
    newW = r6(W0 + tot * len(cols))
    # ---- types: widen once each
    old_types = {tn: copy.deepcopy(pt[tn]) for tn in gtypes}
    tstat = {}
    for tn in gtypes:
        t = pt[tn]
        w, h = t["outline_um"]
        st = FS.shift_type(t, s, tot)
        st['density_added_moved'] = len(FS.relegalize_density_added(plan, tn, pin))
        old_fs = (plan.get(FS.KEY) or {}).get(tn) or [0.0, 0.0]
        _dc = getattr(FS, "decl_cuts", None)  # cuts form needs frame_shift cuts support (KV-DIEPLAN-N); absent on older tools
        _cuts = _dc(old_fs) if _dc else []
        plan.setdefault(FS.KEY, {})[tn] = [r6(old_fs[0] + s), r6(old_fs[1] + tot)] + (
            [[[r6(c + s), g] for c, g in _cuts]] if _cuts else [])  # CUTS form (KV-DIEPLAN-N): cuts follow the west strip
        # edge registers of the ft slots stay at the faces
        for sl in t.get("ft_slots") or []:
            for j, rg in enumerate(sl.get("regs_um") or []):
                ox = r6(rg[0] - s)
                if abs(ox) < 0.5:
                    rg[0] = r6(ox)
                    st["edge_reg_w"] = st.get("edge_reg_w", 0) + 1
                elif abs(ox - w) < 0.5:
                    rg[0] = r6(ox + tot)
                    st["edge_reg_e"] = st.get("edge_reg_e", 0) + 1
        ins = (plan.get("reset", {}).get("in_sites") or {}).get(tn)
        if isinstance(ins, list) and len(ins) == 2:
            # the reset port sits on a face: west face stays west, east face rides the east face, interior sites move with the contents
            ix = ins[0]
            nx_ = ix if ix <= 12.0 else ix + tot if ix >= w - 12.0 else ix + s
            plan["reset"]["in_sites"][tn] = [r6(min(max(nx_, 0.0), w + tot)), ins[1]]
        ren = {}
        if (t.get("clock") or {}).get("tap_mode", "grid") in ("grid", "grid+sinks", "grid+explicit"):
            ren = R.tap_renames({**pt, tn: old_types[tn]}, pt, plan, tn, (s, 0.0))
            if ren:
                fn = lambda x, ren=ren: R.TAP_REF_RE.sub(lambda mm: ren.get(mm.group(0), mm.group(0)), x)  # noqa: E731
                pt[tn] = t = R._rename(t, fn)
        st["tap_renames"] = len(ren)
        st["taps_legalized"] = len(R.legalize_taps(t, G))
        if (t.get("clock") or {}).get("added_taps"):
            try:
                import s81_hi_corridor as HC
                st["added_taps_cleared"] = len(HC.clear_added_taps(t, budgets=plan.get("budgets")))
            except ImportError:
                st["added_taps_cleared"] = "no s81_hi_corridor"
        tstat[tn] = st
    rep["type_shift_counts"] = tstat
    rep["intended_drops"] = [f"DROP partition_types.{tn}.*  # x-shifted coordinate records of a grown type (identity keys carry coordinates)" for tn in gtypes]
    rep["normalize_drops"] = [f"partition_types.{tn}.clock.added_taps*  # density/grid added taps renumber with the tap base (NORMALIZE TAPNAME)" for tn in gtypes]
    rep["tap_types"] = list(gtypes)
    # ---- partitions
    for n, p in parts.items():
        p["origin_um"] = [r6(p["origin_um"][0] + M.d_origin(p["origin_um"][0])), p["origin_um"][1]]
    plan["die"]["outline_um"] = [newW, H0]
    rep["die_ft_bands_widened"], fv = widen_die_ft_bands(plan, base, set(gtypes))
    viol += fv
    rep["relay_sites"], rv = relay_sites_in_cores(plan, base, set(gtypes))
    viol += rv
    # ---- ports: N/S windows through g; E/W unchanged
    nmap, ewn = 0, 0
    for pr in plan["ports"]:
        if "window_um" not in pr:
            continue
        if pr["face"] in ("N", "S"):
            a, b = pr["window_um"]
            na, nb = M.g(a), M.g(b, True)
            if abs((nb - na) - (b - a)) > 1e-4:
                viol.append(f"port {pr['id']} window width changes {b - a}->{nb - na} (spans a column edge)")
            pr["window_um"] = [na, r6(na + (b - a))]
            for sg in pr.get("segments") or []:
                sa, sb = sg["window_um"]
                nsa = M.g(sa)
                sg["window_um"] = [nsa, r6(nsa + (sb - sa))]
            nmap += 1
        else:
            ewn += 1
    rep["ports_ns_mapped"], rep["ports_ew_kept"] = nmap, ewn
    # ---- die records
    io_moved = 0
    for io in plan["die"].get("io", []):
        if "rect_um" in io:
            a, y0, b, y1 = io["rect_um"]
            na, nb = M.g(a), M.g(b, True)
            if abs((nb - na) - (b - a)) > 1e-4:
                viol.append(f"io {io.get('name')} rect spans a column edge")
            io["rect_um"] = [na, y0, r6(na + b - a), y1]
            io_moved += 1
    pg_moved = 0
    for d in plan["die"].get("pg", {}).get("domains", []):
        for holder in (d, d.get("bumps") or {}):
            if FS.numlist(holder.get("rect_um"), (4,)):
                a, y0, b, y1 = holder["rect_um"]
                na, nb = M.g(a), M.g(b, True)
                if abs((nb - na) - (b - a)) > 1e-4:
                    viol.append(f"pg {d.get('name')} rect spans a column edge")
                holder["rect_um"] = [na, y0, r6(na + b - a), y1]
                pg_moved += 1
    rep["die_io_moved"], rep["pg_rects_moved"] = io_moved, pg_moved
    sp = plan["clock"]["spine"]
    old_root = list(sp["root_um"])
    sp["root_um"] = [M.g(old_root[0]), old_root[1]]
    rep["clock_root"] = [old_root, sp["root_um"], "die centre x %.2f -> %.2f" % (W0 / 2, newW / 2)]
    # ---- self gates (geometry)
    names = sorted(parts)
    rects = {n: (parts[n]["origin_um"][0], parts[n]["origin_um"][1], parts[n]["origin_um"][0] + pt[parts[n]["type"]]["outline_um"][0],
                 parts[n]["origin_um"][1] + pt[parts[n]["type"]]["outline_um"][1]) for n in names}
    for n, r in rects.items():
        if r[0] < -EPS or r[2] > newW + EPS or r[3] > H0 + EPS:
            viol.append(f"{n} outside die {r}")
    xs = sorted(rects.items(), key=lambda kv: kv[1][0])
    for i, (a, ra) in enumerate(xs):
        for b, rb in xs[i + 1:]:
            if rb[0] >= ra[2] - EPS:
                break
            if ra[1] < rb[3] - EPS and rb[1] < ra[3] - EPS:
                viol.append(f"overlap {a} {b}")
    # abutment: every pair that abutted in the base still abuts (gap 0) after
    def abut(P_, T_):
        out = set()
        rr = {n: (q["origin_um"][0], q["origin_um"][1], q["origin_um"][0] + T_[q["type"]]["outline_um"][0], q["origin_um"][1] + T_[q["type"]]["outline_um"][1]) for n, q in P_.items()}
        for a in rr:
            for b in rr:
                if a < b and ((abs(rr[a][2] - rr[b][0]) < 1e-3 and rr[a][1] < rr[b][3] - 1e-3 and rr[b][1] < rr[a][3] - 1e-3) or
                              (abs(rr[a][3] - rr[b][1]) < 1e-3 and rr[a][0] < rr[b][2] - 1e-3 and rr[b][0] < rr[a][2] - 1e-3)):
                    out.add((a, b))
                if a < b and ((abs(rr[b][2] - rr[a][0]) < 1e-3 and rr[a][1] < rr[b][3] - 1e-3 and rr[b][1] < rr[a][3] - 1e-3) or
                              (abs(rr[b][3] - rr[a][1]) < 1e-3 and rr[a][0] < rr[b][2] - 1e-3 and rr[b][0] < rr[a][2] - 1e-3)):
                    out.add((a, b))
        return out
    b0 = abut({p["name"]: p for p in base["partitions"]}, base["partition_types"])
    b1 = abut(parts, pt)
    rep["abutting_pairs"] = [len(b0), len(b1)]
    if b0 - b1:
        viol.append(f"{len(b0 - b1)} abutting pairs lost their abutment: {sorted(b0 - b1)[:4]}")
    # hard cores inside the outline, spacing kept
    out = R.content_outside(plan, base, gtypes)
    if out:
        viol.append(f"content outside outline: {json.dumps(out)[:300]}")
    for tn in gtypes:
        a, b = base["partition_types"][tn].get("hard_cores") or [], pt[tn].get("hard_cores") or []
        if [round(c["origin_um"][0] - d["origin_um"][0], 4) for c, d in zip(a, b)] != [round(-s, 4)] * len(a) and len(a):
            viol.append(f"{tn}: core shift is not uniform {s}")
    # other types untouched
    others = [k for k in base["partition_types"] if k not in gtypes and base["partition_types"][k] != pt[k]]
    if others:
        viol.append(f"other types changed: {others[:5]}")
    # E/W windows identical
    bp = {q["id"]: q for q in base["ports"]}
    ew = [q["id"] for q in plan["ports"] if q["face"] in ("E", "W") and q.get("window_um") != bp[q["id"]].get("window_um")]
    if ew:
        viol.append(f"{len(ew)} E/W windows changed")
    # ---- station re-fit.  rigid_refloor.fit_free_slots refits only types used once; a shared type is fitted here per use on a
    # split copy (every use its own type), the use that needs the most stations wins, the result is written back to the shared
    # type and re-measured on the real plan; a slot whose lane still has a hop over the limit gets one more station per round.
    hops_before = R.new_hop_overs(base, plan, 405.0)
    rep["hops_over_after_shift"] = len(hops_before)
    if os.environ.get("KV_HGSTRIP_FIT", "1") != "0" and hops_before:
        refit_insert(plan, base, grown, rep, R, S)
    rep["hops_over_final"] = R.new_hop_overs(base, plan, 405.0)
    rep["stations_over_new"] = R.new_station_overs(base, plan, 405.0)
    rep["station_in_core_new"] = R.stations_in_core(plan, base)
    rep["die_relays_stale"] = R.drop_stale_die_relays(plan)
    if rep["hops_over_final"]:
        viol.append(f"{len(rep['hops_over_final'])} lanes over 405 um after the re-fit")
    # ---- die landing monitor edges: the widened columns push hg / hgi / hub endpoints past the 405 um reach of cland_mon_* bundles; the
    # same die-level step reach_relay_plan runs after a refloor (existing-clock form: relays off hard boxes) adds the relay sites.  A bundle
    # takes k relays = +k cycles of STATUS latency, no data cycle (the sidecar boot budget is re-priced by the stock reach_relay_plan tail).
    try:
        import reach_relay_plan as RRP
        import reset_tree as RT
        Pm = S.Plan(plan)
        ln = plan["clock"]["landing_network"]
        if (ln.get("start_tree") or {}).get("provider") is None:
            unpl = []
            mrows = RRP.mon_relays(Pm, ln, None, RRP.Blocked(RT._die_hard_boxes(Pm)), unpl)
            rep["monitor_relays"] = dict(bundles=len(mrows), relays=sum(r["relays"] for r in mrows),
                                         status_cycles_added_max=max([r["relays"] for r in mrows] or [0]), unplaced=unpl[:10])
            if unpl:
                viol.append(f"{len(unpl)} monitor relay sites not placed")
        else:
            rep["monitor_relays"] = "skipped: provider form, run reach_relay_plan"
    except Exception as e:  # noqa: BLE001
        viol.append(f"monitor relays: {type(e).__name__}: {str(e)[:200]}")
    if asbuilt:
        sc = Path(json.loads(Path(asbuilt).read_text())["clock_landing_table"])
        if not sc.is_absolute():
            sc = Path.cwd() / sc                     # the row runs in the launch tree
        side = json.loads(sc.read_text())
        rep["sidecar_regions"], sv = map_sidecar_regions(M, side, plan, base)
        rep["sidecar_regions"]["sidecar"] = str(sc)
        viol += sv
        rep["sidecar_collector_geometry"], gv = shift_collector_geometry(side, set(gtypes), s, base)
        viol += gv
        if not viol:
            real = sc.resolve()                      # write the fork own file; tmp + rename never touches a shared (hard-linked / overlay lower) inode
            if not real.is_relative_to(Path.cwd().resolve().parent):     # launch tree links into the fork next to it (OUT/tree)
                raise SystemExit(f"{real} lies outside the gate out dir {Path.cwd().resolve().parent}; the gate must run on a private fork")
            tmp = real.with_name(real.name + f".{os.getpid()}.tmp")
            tmp.write_text(json.dumps(side, separators=(",", ":")) + "\n")
            os.replace(tmp, real)
    Path(pout).write_text(json.dumps(plan, indent=1))
    rep.update(strip_um=s, strip_east_um=se, die_old=[W0, H0], die_new=[newW, H0], grown_x_um=tot * len(cols), violations=viol)
    Path(report).write_text(json.dumps(rep, indent=1, default=str))
    print("KV_HGSTRIP", json.dumps({k: v for k, v in rep.items() if k not in ("type_shift_counts", "ft_slots_refit", "hops_over_final")}, default=str)[:3000])
    if viol:
        raise SystemExit("KV_HGSTRIP SELF-GATE FAIL: " + "; ".join(viol[:12]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
