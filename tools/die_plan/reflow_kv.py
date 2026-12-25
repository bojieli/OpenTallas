#!/usr/bin/env python3
"""reflow_kv.py -- KV-REFLOW: post-stretch re-flow of a grown KV plan (die_frame_stretch output).

die_frame_stretch puts a growth step AT a partition face (arms G / G2a / G2b: the step sits on the N / E edge of the
grown row / column).  The die map shifts every point at or beyond the step, so the type outline grows but everything
that sits just inside the face (landing pins, collector children / relays, clock taps, reset stages, the first / last
ft station of a slot) stays behind: every cland_clk__L* / cland_start__L* hop across the grown face then measures the
growth (1,007.6 um = 1,002.24 + 5.4), ft slot stations miss their window pin, ft0_i_hold islands sit 1,002 um off.

Steps (each opt-out with --skip):
  face      points within TOL_PT of an old N/E face that moved by less than the type's growth ride the face;
            ft slot first / last stations (regs_um[0] at the in face, regs_um[-1] at the out face) within TOL_ST of their face likewise;
            landing_islands[].rect_um within TOL_PT of the face ride the face.
  hops      ft_hop_fix.py on the result (stations inserted into the longest hop of each slot, latency priced, advisory).
Usage: reflow_kv.py BASE_PLAN GROWN_PLAN OUT_PLAN REPORT [--report-stretch REP] [--skip hops] [--limit 400]
"""
import json, sys, re, copy, math, subprocess, os, collections, hashlib
DIE_PLAN = os.environ.get("KVR_DIE_PLAN") or os.path.dirname(os.path.abspath(__file__))     # schema / ft_hop_fix / ft_seam_fix live next to this file (tools/die_plan); OT_REPO_ROOT comes from the caller
TOL_PT = 6.0
TOL_ST = 450.0
BAND_MAX = 450.0          # only used by the edge step (edge_pins); the generic face ride keeps TOL_PT
POINT = {"xy", "xy_um", "pin_xy_um", "tap_um", "sites_um", "from_um", "to_um", "src_um", "pin_um", "root_um",
         "relay_sites", "centre_um", "line_um", "polyline_um", "local_taps_um", "collector_egress_um", "sink_sites_um",
         "export_relay_xy_um", "status_pins_xy_um", "reset_sites_um", "start_sites_um", "leaf_um", "collector_root_xy", "root", "start_in", "outs"}
RECT_RIDE = {"landing_islands": "rect_um"}


def isnum(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def ispt(v):
    return isinstance(v, list) and len(v) in (2, 3) and all(isnum(a) for a in v)


def r6(v):
    return round(v, 6)


class Ride:
    """one grown type.  The growth strip sits at the DIE N / E edge of the partition (die_frame_stretch cuts at the edge): in the
    type frame that is the N / E face for an unflipped axis and the S / W face for a flipped one (orient MY,R180 flip x; MX,R180 flip y).
    'strip face' items ride the face: high face -> new = old + growth, low face -> new = old (they stay where the face is)."""

    def __init__(self, W, H, W2, H2, flip, stats, bt=None):
        self.W, self.H, self.G = W, H, (W2 - W, H2 - H)
        # strip band per axis: from the last hard core (on the strip side) to the face: everything in it rides the face
        cs = [c for c in (bt or {}).get("hard_cores", []) if isinstance(c.get("origin_um"), list) and isinstance(c.get("outline_um"), list)]
        self.band = [TOL_PT, TOL_PT]
        for ax in (0, 1):
            if cs:
                if flip[ax]:
                    b = min(c["origin_um"][ax] for c in cs)
                else:
                    b = (W, H)[ax] - max(c["origin_um"][ax] + c["outline_um"][ax] for c in cs)
                self.band[ax] = min(BAND_MAX, max(TOL_PT, b + 1.0))
        self.old = (W, H)
        self.flip = flip
        self.stats = stats

    def want(self, ax, b):
        """(applies, target) for an old coordinate b on axis ax: target new coordinate when b is at the strip face."""
        gr = self.G[ax]
        if gr < 1e-6:
            return False, 0.0
        tol = self.tol
        if self.flip[ax]:
            return (-0.5 <= b <= tol), b
        return (-0.5 <= self.old[ax] - b <= tol), b + gr

    tol = 6.0

    def point(self, b, g, tol, tag):
        n = 0
        self.tol = tol
        for ax in (0, 1):
            ok, tgt = self.want(ax, b[ax])
            if ok and abs(g[ax] - tgt) > 1e-4:
                g[ax] = r6(tgt)
                n += 1
        if n:
            self.stats[tag] += 1
        return n


def group_ride(bv, gv, ride, tag):
    """bit_sites_um: a group of per-bit points is rigid: if any point sits at the strip face and is off its target, the whole group moves."""
    pts = [(b, g) for b, g in zip(bv, gv) if ispt(b) and ispt(g)]
    ride.tol = TOL_PT
    for ax in (0, 1):
        hit = [(b, g, ride.want(ax, b[ax])[1]) for b, g in pts if ride.want(ax, b[ax])[0] and abs(g[ax] - ride.want(ax, b[ax])[1]) > 1e-4]
        if hit:
            d = hit[0][2] - hit[0][1][ax]
            for b, g in pts:
                g[ax] = r6(g[ax] + d)
            ride.stats[tag] += 1


def pair(bv, gv, key, path, ride, tag_root, tol=TOL_PT):
    if key == "bit_sites_um" and isinstance(bv, list) and isinstance(gv, list) and len(bv) == len(gv):
        tag = tag_root + ":" + re.sub(r"\[\d+\]", "[]", path)
        if bv and all(ispt(x) for x in bv):
            group_ride(bv, gv, ride, tag)
        else:
            for x, y in zip(bv, gv):
                if isinstance(x, list) and isinstance(y, list) and len(x) == len(y):
                    group_ride(x, y, ride, tag)
        return
    if isinstance(bv, dict) and isinstance(gv, dict):
        for k in bv:
            if k in gv:
                pair(bv[k], gv[k], k, path + "." + k, ride, tag_root, tol)
    elif isinstance(bv, list) and isinstance(gv, list) and len(bv) == len(gv):
        if key in POINT and ispt(bv):
            ride.point(bv, gv, tol, tag_root + ":" + re.sub(r"\[\d+\]", "[]", path))
            return
        for i, (x, y) in enumerate(zip(bv, gv)):
            pair(x, y, key, path + "[]", ride, tag_root, tol)
    elif isinstance(bv, list) and isinstance(gv, list):
        ride.stats["shape_mismatch:" + tag_root + ":" + key] += 1


def ft_stations(bt, gt, ride):
    for sb, sg in zip(bt.get("ft_slots") or [], gt.get("ft_slots") or []):
        rb, rg = sb.get("regs_um"), sg.get("regs_um")
        if not rb or not rg or len(rb) != len(rg):
            continue
        for face_k, idx in (("in_face", 0), ("out_face", len(rb) - 1)):
            f = sb.get(face_k)
            if f not in ("N", "S", "E", "W"):
                continue
            ax = 1 if f in "NS" else 0
            if ride.G[ax] < 1e-6 or (f in "NE") == bool(ride.flip[ax]):
                continue                      # this face is not the strip face of its axis
            b, g = rb[idx], rg[idx]
            tgt = b[ax] if ride.flip[ax] else b[ax] + ride.G[ax]
            dist = b[ax] if ride.flip[ax] else ride.old[ax] - b[ax]
            if -0.5 <= dist <= TOL_ST and abs(g[ax] - tgt) > 1e-4:
                delta = tgt - g[ax]
                g[ax] = r6(tgt)
                ride.stats["ft_station:" + face_k] += 1
                bs_g, bs_b = sg.get("bit_sites_um"), sb.get("bit_sites_um")
                if idx >= 1 and bs_g and bs_b and len(bs_g) == len(rb) - 1 == len(bs_b):   # pattern j belongs to station j+1: rigid with its station
                    for pb_, pg_ in zip(bs_b[idx - 1], bs_g[idx - 1]):
                        pg_[0] = r6(pb_[0] + g[0] - b[0]); pg_[1] = r6(pb_[1] + g[1] - b[1])


def rect_ride(bt, gt, ride):
    ride.tol = TOL_PT
    for lk, rk in RECT_RIDE.items():
        for eb, eg in zip(bt.get(lk) or [], gt.get(lk) or []):
            rb, rg = eb.get(rk), eg.get(rk)
            if not (isinstance(rb, list) and len(rb) == 4):
                continue
            moved = False
            for ax in (0, 1):
                # the edge of the rect that faces the strip face
                edge = rb[ax] if ride.flip[ax] else rb[ax + 2]
                ok, tgt = ride.want(ax, edge)
                if ok and abs((rg[ax] if ride.flip[ax] else rg[ax + 2]) - tgt) > 1e-4:
                    d = tgt - (rg[ax] if ride.flip[ax] else rg[ax + 2])
                    rg[ax] = r6(rg[ax] + d); rg[ax + 2] = r6(rg[ax + 2] + d); moved = True
            if moved:
                ride.stats["rect:" + lk] += 1


def face_ride(base, grown, split_of):
    BT, GT = base["partition_types"], grown["partition_types"]
    stats = collections.Counter()
    FL = ({"MY", "R180"}, {"MX", "R180"})
    flips = collections.defaultdict(lambda: ([set(), set()]))
    for p in grown["partitions"]:
        o = p.get("orient") or p.get("orientation") or "R0"
        for ax in (0, 1):
            flips[p["type"]][ax].add(o in FL[ax])
    for tn, gt in GT.items():
        bn = split_of.get(tn) or (tn if tn in BT else re.sub(r"__i\d+$", "", tn))
        bt = BT.get(bn)
        if bt is None:
            continue
        W, H = bt["outline_um"]; W2, H2 = gt["outline_um"]
        if (W, H) == (W2, H2):
            continue
        fl = flips.get(tn)
        gro = (W2 - W, H2 - H)
        if fl is None or any(len(fl[ax]) > 1 and gro[ax] > 1e-6 for ax in (0, 1)):
            stats["mixed_or_unused_orient:" + tn] += 1
            continue
        ride = Ride(W, H, W2, H2, [(next(iter(x)) if len(x) == 1 else False) for x in fl], stats, bt)
        for k in bt:
            if k in gt and k != "outline_um":
                pair(bt[k], gt[k], k, k, ride, bn)
        ft_stations(bt, gt, ride)
        rect_ride(bt, gt, ride)
    return stats


def port_centres(base_path, raw, stats):
    """die ports of ft slots WITHOUT an explicit window sit at the face centre of their partition (route_supply.face_point: H/2, W/2).
    A grown outline moves that centre, die_frame_stretch moves the port window only by the step at its low end, so the port
    stayed at the old centre and every lane hop through it grew by the growth (lane hop 2,366 um with the stations 361 um apart).
    The window follows the NEW face centre (same width) when it was at the OLD centre of its face partition."""
    sys.path.insert(0, DIE_PLAN)
    import schema as S
    P1 = S.Plan(raw)
    P0 = S.Plan(json.load(open(base_path)))
    done = 0
    for pr in raw["ports"]:
        pid = pr["id"]
        if pid not in P1.ports or pid not in P0.ports:
            continue
        ends = []
        for side in ("src", "dst"):
            e = pr[side]
            if e["part"] == "$die":
                break
            t = P1.types[P1.parts[e["part"]]["type"]]
            nm = e["bus"]
            slot = nm[:-2] if nm[-2:] in ("_i", "_o") else None
            ss = [x for x in t.get("ft_slots") or [] if x["name"] == slot]
            if not ss or ss[0].get("in_window_um" if nm.endswith("_i") else "out_window_um"):
                break
            ends.append(e["part"])
        else:
            part = P1.face_part(pid)
            f = pr["face"]
            a0, a1 = P0.rect(part), P1.rect(part)
            ax = 1 if f in "EW" else 0
            s0, s1 = a0[ax + 2] - a0[ax], a1[ax + 2] - a1[ax]       # face length before / after
            w = pr["window_um"]
            cur = (w[0] + w[1]) / 2 - a1[ax]                          # window centre relative to the (moved) partition edge
            if abs(cur - s0 / 2) < 2.0 and abs(s1 - s0) > 1e-6:
                d = s1 / 2 - cur
                pr["window_um"] = [r6(w[0] + d), r6(w[1] + d)]
                done += 1
    stats["port_centre"] += done


LIMIT = 400.0


def edge_pins(base_path, raw, stats, limit=LIMIT):
    """clock.landing_network edges whose two pins sit on either side of a growth strip (pin at the strip side of its type, band = from
    the last hard core to the face, on a face of ANY orientation: a relay pin 86 um short of the E face of a grown column is on the
    S face).  Each infrastructure pin belongs to exactly one edge per instance, so a pin is moved by the strip growth along that
    axis when that brings every edge that uses the pin (all instances of the type) to <= limit (or strictly closer when it cannot)."""
    sys.path.insert(0, DIE_PLAN)
    import schema as S
    P = S.Plan(raw)
    B = json.load(open(base_path))["partition_types"]
    net = raw["clock"]["landing_network"]
    pinrec = {}
    for tn, t in raw["partition_types"].items():
        for p in (t.get("clock", {}).get("landing_contract", {}).get("pins") or []):
            pinrec[(tn, p["name"])] = p
    uses = collections.defaultdict(list)
    for e in net["edges"]:
        for side in ("src", "dst"):
            pn = e[side]["part"]
            if pn in P.parts:
                uses[(P.parts[pn]["type"], e[side]["bus"])].append(e)

    def hop(e):
        pts = []
        for side in ("src", "dst"):
            pn = e[side]["part"]; p = pinrec.get((P.parts[pn]["type"], e[side]["bus"]))
            if p is None:
                return 0.0
            pts.append(P.to_die(pn, p["xy_um"]))
        rel = [tuple(r["xy_um"]) for r in e.get("relays") or []]
        q = [pts[0]] + rel + [pts[1]]
        return max(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(q, q[1:]))

    def worst(es):
        return max((hop(e) for e in es), default=0.0)

    bad = [e for e in net["edges"] if hop(e) > limit]
    stats["edge_over_before"] = len(bad)
    flips = collections.defaultdict(lambda: [set(), set()])
    FL = ({"MY", "R180"}, {"MX", "R180"})
    for p in raw["partitions"]:
        o = p.get("orient") or p.get("orientation") or "R0"
        for ax in (0, 1):
            flips[p["type"]][ax].add(o in FL[ax])
    done = set()
    for e in bad:
        for side in ("src", "dst"):
            tn = P.parts[e[side]["part"]]["type"]; key = (tn, e[side]["bus"])
            if key in done or key not in pinrec:
                continue
            done.add(key)
            bt = B.get(re.sub(r"__i\d+$", "", tn)) or B.get(tn)
            gt = raw["partition_types"][tn]
            if bt is None:
                continue
            W, H = bt["outline_um"]; G = (gt["outline_um"][0] - W, gt["outline_um"][1] - H)
            cs = [c for c in bt.get("hard_cores", []) if isinstance(c.get("origin_um"), list) and isinstance(c.get("outline_um"), list)]
            if not cs or max(G) < 1e-6:
                continue
            p = pinrec[key]; old = list(p["xy_um"]); w0 = worst(uses[key]); best = (w0, None)
            for ax in (0, 1):
                if G[ax] < 1e-6 or len(flips[tn][ax]) != 1:
                    continue
                fl = next(iter(flips[tn][ax]))
                if fl:                     # strip on the low face: pins near it stay
                    continue
                far = max(c["origin_um"][ax] + c["outline_um"][ax] for c in cs)
                if not (0.0 <= old[ax] <= (W, H)[ax] + 0.5):
                    continue
                new = list(old); new[ax] = r6(old[ax] + G[ax])
                p["xy_um"] = new; w1 = worst(uses[key]); p["xy_um"] = old
                if w1 < best[0] - 1e-6:
                    best = (w1, new)
            if best[1] is not None:
                p["xy_um"] = best[1]
                for ec in raw["partition_types"][tn].get("clock", {}).get("edge_clocks") or []:
                    if ec.get("port") == key[1] and isinstance(ec.get("tap_um"), list):
                        ec["tap_um"] = list(best[1])
                stats["edge_pin_moved"] += 1
    stats["edge_over_after"] = len([e for e in net["edges"] if hop(e) > limit])


def _sub(pts, limit):
    """insert points on the L1 path (x then y) of every leg > limit so that all legs are <= limit; returns the inserted points per leg"""
    out = [pts[0]]
    for a, b in zip(pts, pts[1:]):
        d = abs(a[0] - b[0]) + abs(a[1] - b[1])
        k = int(math.ceil(d / limit - 1e-9)) - 1
        for i in range(1, k + 1):
            t = d * i / (k + 1)
            dx = abs(b[0] - a[0])
            if t <= dx:
                p = (a[0] + math.copysign(t, b[0] - a[0]), a[1])
            else:
                p = (b[0], a[1] + math.copysign(t - dx, b[1] - a[1]))
            out.append((r6(p[0]), r6(p[1])))
        out.append(b)
    return out


def relay_groups(raw, stats, limit=LIMIT):
    """landing edges over the reach: re-derive the relay sites.  Declared relay groups (fwd_clock_relay: one clock edge + its ctl edges) get
    sites added in every leg over the limit (same sites on every edge of the group); a mon_{ready,fault,clk} triple with no relays gets a
    new group.  Sites sit on the L1 path between the two pins (die frame); die_clock_relay groups (status only, each site needs a
    clock-tree node) are not touched.  Export relays (pin.export_relay_xy_um, local um) legs over the limit get sites the same way."""
    sys.path.insert(0, DIE_PLAN)
    import schema as S
    P = S.Plan(raw)
    net = raw["clock"]["landing_network"]
    pin = {tn: {p["name"]: p for p in (t.get("clock", {}).get("landing_contract", {}).get("pins") or [])} for tn, t in raw["partition_types"].items()}

    def ends(e):
        return [P.to_die(e[s]["part"], pin[P.parts[e[s]["part"]]["type"]][e[s]["bus"]]["xy_um"]) for s in ("src", "dst")]

    def chain(e):
        a, b = ends(e)
        return [a] + [tuple(r["xy_um"]) for r in e.get("relays") or []] + [b]

    def over(e):
        q = chain(e)
        return any(abs(x[0] - y[0]) + abs(x[1] - y[1]) > limit for x, y in zip(q, q[1:]))

    groups = collections.defaultdict(list)
    for e in net["edges"]:
        if e.get("relay_group"):
            groups[e["relay_group"]].append(e)
    for g, es in groups.items():
        clk = [e for e in es if e["kind"] == "clock"]
        if not clk or not any(over(e) for e in es):
            continue
        lead = clk[0]
        pts = _sub(chain(lead), limit)[1:-1]
        old = {tuple(r["xy_um"]): r for r in lead["relays"]}
        rel = []
        for i, p in enumerate(pts):
            rel.append(dict(old.get(tuple(p)) or dict(id="rl_%s_%d" % (g.replace("cland_mon__", ""), i + 1), kind="fwd_clock_relay", xy_um=list(p))))
        for e in es:
            e["relays"] = copy.deepcopy(rel)
        stats["relay_group_extended"] += 1
    byp = collections.defaultdict(dict)
    for e in net["edges"]:
        m = re.match(r"cland_mon_(ready|fault|clk)__(.+)$", e["id"])
        if m and not e.get("relay_group"):
            byp[m.group(2)][m.group(1)] = e
    for part, d in byp.items():
        if set(d) != {"ready", "fault", "clk"} or not any(over(e) for e in d.values()):
            continue
        g = "cland_mon__" + part
        pts = _sub(chain(d["clk"]), limit)[1:-1]
        rel = [dict(id="rl_%s_%d" % (part, i + 1), kind="fwd_clock_relay", xy_um=list(p)) for i, p in enumerate(pts)]
        for e in d.values():
            e["relays"] = copy.deepcopy(rel); e["relay_group"] = g
        stats["relay_group_new"] += 1
    # export relays (local um)
    import schema as S2
    for tn, t in raw["partition_types"].items():
        pins = [p for p in (t.get("clock", {}).get("landing_contract", {}).get("pins") or []) if p.get("export_relay_xy_um")]
        if not pins:
            continue
        taps = {a: (b_, c_) for a, b_, c_ in S2.tap_grid(P, tn)}
        for a, b_, c_, *_ in S2.core_taps(P, tn):
            taps.setdefault(a, (b_, c_))
        for p in pins:
            src = taps.get(p.get("source_clock_tap") or p.get("source_clock_port"))
            if src is None:
                continue
            pts = [tuple(src)] + [tuple(r) for r in p["export_relay_xy_um"]] + [tuple(p["xy_um"])]
            if all(abs(x[0] - y[0]) + abs(x[1] - y[1]) <= limit for x, y in zip(pts, pts[1:])):
                continue
            new = _sub(pts, limit)[1:-1]
            W, H = t["outline_um"]
            p["export_relay_xy_um"] = [[min(max(x, 0.0), W), min(max(y, 0.0), H)] for x, y in new]
            stats["export_relay_extended"] += 1


EGRESS_LEG_UM = 300.0     # R4 collector egress reach
EGRESS_TOL_UM = 10.0


def egress_nodes(raw, stats, notes):
    """collector_egress_um entries name a reset relay of the type's own collector tree (rst_rl_<k>) and carry its site.  After a stretch the
    reset-tree names are remapped (landing_remap identity pass); a name can land on a node 1,640 um away (t40: rst_rl_207 -> rst_rl_510) or on
    a name the tree does not have (t36 row138: rst_rl_785).  Re-resolve every such entry to the NEAREST relay of ITS OWN tree (collector_tree.relays,
    L1 to the entry site), then check the egress legs (entry -> entry -> pin) against the R4 reach and record every leg over it in `notes`."""
    for tn, t in raw["partition_types"].items():
        lc = t.get("clock", {}).get("landing_contract", {})
        eg = lc.get("collector_egress_um")
        ct = lc.get("collector_tree") or {}
        if not eg or not ct.get("relays") or not isinstance(eg, list) or not all(
                isinstance(e, dict) or (isinstance(e, list) and len(e) == 2) for e in eg):
            continue           # KV types carry collector_egress_um as one [x, y] point, not the S81 node list
        rel = {x["q"]: x["xy"] for x in ct["relays"]}
        for e in eg:
            if not (isinstance(e, dict) and str(e.get("node", "")).startswith("rst_rl_")):
                continue
            x = rel.get(e["node"])
            if x is not None and abs(x[0] - e["xy_um"][0]) + abs(x[1] - e["xy_um"][1]) <= EGRESS_TOL_UM:
                continue
            best = min(ct["relays"], key=lambda r: abs(r["xy"][0] - e["xy_um"][0]) + abs(r["xy"][1] - e["xy_um"][1]))
            notes.append("EGRESS-REMAP %s %s -> %s (%.1f um)" % (tn, e["node"], best["q"], abs(best["xy"][0] - e["xy_um"][0]) + abs(best["xy"][1] - e["xy_um"][1])))
            e["node"] = best["q"]
            stats["egress_node_remapped"] += 1
        pts = [tuple(e["xy_um"]) if isinstance(e, dict) else tuple(e) for e in eg]
        for a, b in zip(pts, pts[1:]):
            d = abs(a[0] - b[0]) + abs(a[1] - b[1])
            if d > EGRESS_LEG_UM + 1e-6:
                notes.append("EGRESS-LEG %s %.1f um > %g (R4)" % (tn, d, EGRESS_LEG_UM))
                stats["egress_leg_over"] += 1


def main():
    a = [x for x in sys.argv[1:]]
    if len(a) < 4:
        raise SystemExit(__doc__)
    base, grown, out, rep = a[:4]
    skip = set((a[a.index("--skip") + 1].split(",")) if "--skip" in a else [])
    split_of = {}
    if "--report-stretch" in a:
        r = json.load(open(a[a.index("--report-stretch") + 1]))
        split_of = {k: v["split_of"] for k, v in r["types"].items() if "split_of" in v}
    B = json.load(open(base)); G = json.load(open(grown))
    stats = collections.Counter()
    if "face" not in skip:
        stats = face_ride(B, G, split_of)
    if "ports" not in skip:
        port_centres(base, G, stats)
    if "edges" not in skip:
        edge_pins(base, G, stats)
    if "relays" not in skip:
        relay_groups(G, stats)
    notes = []
    if "egress" not in skip:
        egress_nodes(G, stats, notes)
        for n in notes:
            print(n)
    json.dump(G, open(out, "w"), separators=(",", ":"))
    sha = hashlib.sha256(open(out, "rb").read()).hexdigest()
    json.dump(dict(base=base, grown=grown, out=out, sha256=sha, stats=dict(stats)), open(rep, "w"), indent=1)
    if stats.get("egress_leg_over") and "--strict-egress" in a:
        print("reflow_kv: egress legs over the R4 reach: exit 3"); sys.exit(3)
    print("reflow_kv face-ride:", sum(v for k, v in stats.items() if not k.startswith("shape_")), "records;", len(stats), "kinds ->", out, sha[:12])
    for k, v in stats.most_common(12):
        print("  ", v, k)


if __name__ == "__main__":
    main()
