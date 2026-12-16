#!/usr/bin/env python3
"""S81-LEAF-GEN (12-03): move S81 leaf hard cores BY CONSTRUCTION -- every record that rides a core is re-sited with it,
and `check` fails on a site left stale.

Measured causes (S81-LEAF-FP private place + GRT pairs, same kit, only the floorplan changed):
  court  t74 10000 -> 2412, t75 (place DB GRT) 6822 -> 672: lane cores in front of the vn lane-side face (58-67 um strip)
  strip  t60 45514 -> 13798: feedthrough registers in a 17 um strip between a die pin face and a core
  court  the generator `court`: no lane core in [vn.u_a lane-side face, face + COURT] x [vn.u_a y -/+ MARGIN]
         (COURT 210, MARGIN 60 reproduce the moved lane sets of both probes: t74 ln0 ln3, t75 ln1 ln0)
  move   the generator `move TYPE:INST:DX,DY` (any hard core: the strip / vn-gap forms)

Re-sited with a moved core: lane clock / landing records and core taps (s81_hi_corridor.move_lanes), the hi / ho station
registers of a moved lane (equal arc on the shortest free path, one clean site per lane stage), every other over-reach
station row (leaf_regrid.fix_hops), relay / station / clock START sites (leaf_regrid.seat), clock.soft_reg_banks (each
lane bank keeps its offset from its own station stage; other banks ride the core they stand by; then the nearest legal
translate on the site grid), ft_slots bit sites and registers under a new core box, explicit clock sink sites, and
(--reach-fix) the clock taps / reset reach through reach_fix.py fix classes 1,2,4,5.  A type that fails any step keeps its
base rows (REFUSED); without --add-stage 0 cycles are added by the lane re-site (a lane path needing a hop over 405 um
refuses); with it register stages are added instead (the report names them under "cycles" / add_stage).

  survey PLAN [--types RE] --json OUT                        per type: intruding lanes, in-outline slots, growth needed
  court  PLAN PLAN_OUT REPORT --types T,.. [--root TREE]     row-script form ({in} {out} {report}); --anywhere = tier 2
  move   PLAN PLAN_OUT REPORT --move TYPE:INST:DX,DY ...     rigid moves of any hard cores
  open   PLAN PLAN_OUT REPORT --types T --targets leaf_channel_targets.json [--add-stage]
                                                              smallest core moves that open every pin-demand-short channel
  check  PLAN --base BASE [--types RE] [--json OUT] [--root TREE] [--reach]   exit 1 on any stale / worse item
"""
import argparse, copy, json, math, os, re, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
if os.environ.get("OT_RESITE_TOOLS"):
    HERE = Path(os.environ["OT_RESITE_TOOLS"])
if not (HERE / "s81_hi_corridor.py").exists():      # run as a row script from outside the tree: the launch tree's tools
    HERE = Path.cwd() / "tools/die_plan"
sys.path[:0] = [str(HERE), str(HERE.parents[1])]
import s81_hi_corridor as H  # noqa: E402
import leaf_regrid as LR     # noqa: E402
import kit_istations as KI   # noqa: E402

COURT, MARGIN = 210.0, 60.0
G = LR.G
HOP = LR.HOP
SX, SY = 2.16, 2.16              # legalise lattice: 40 sites x 8 rows (keeps the 0.054 x 0.27 site grid and row parity)
HALO = 2.16
BANK_REACH = 80.0                # a bank moves at most this far from its target to find a legal spot
RIDE = 30.0                      # a non-lane bank this close to a moved core rides it
MAX_ADD_STAGE = 3                 # lane stages --add-stage may add to one class of one type
ADD_STAGE = os.environ.get("OT_RESITE_ADD_STAGE") == "1"   # S81-WIDEN-BIND 12-08: add register stages instead of refusing (see apply_moves)
ADD_REACH = 0.0                   # LEAF-REFUSED 12-08: second, wider search for an ft / face-bus stage block (set by apply_open's last round)
DRIFT = 40.0                     # a lane bank further than this (and 20 um further than in the base) from its station is stale
BANK_RE = re.compile(r"g_ln_(\d+)_u_cst_(h[io])_gd_s_(\d+)_u$")
md = LR.md


LEAF_TYPE = re.compile(r"^ot_s81sl_(kv_)?leaf__")


def sel(P, rex):
    """leaf and kv_leaf types with hard cores; rex = a regex, or a comma list of names (t74, kv_leaf__t4, full name)"""
    if any(c in rex for c in "^$*["):
        ok = lambda n: re.search(rex, n)                                      # noqa: E731
    else:
        want = {x for t in rex.split(",") for x in (t, "ot_s81sl_" + t, "ot_s81sl_leaf__" + t)}
        ok = lambda n: n in want                                              # noqa: E731
    return [(n, t) for n, t in sorted(P["partition_types"].items()) if LEAF_TYPE.match(n) and ok(n) and t.get("hard_cores")]


def corebox(t):
    return {b[0]: b[1:] for b in H.boxes(t)}


def hit(r, b, halo=0.0):
    return r[0] < b[2] + halo and b[0] - halo < r[2] and r[1] < b[3] + halo and b[1] - halo < r[3]


def lanes_of(t):
    return {h["inst"]: h for h in t["hard_cores"] if H.LN.search(h["inst"])}


def vn_a(t):
    B = corebox(t)
    return next((v for k, v in B.items() if k.endswith("u_vn.u_a")), None)


def court_rect(t, court=COURT, margin=MARGIN):
    a = vn_a(t)
    L = lanes_of(t)
    if a is None or not L:
        return None
    cx = sum(h["origin_um"][0] + h["outline_um"][0] / 2 for h in L.values()) / len(L)
    if cx > (a[0] + a[2]) / 2:
        return (a[2], a[1] - margin, a[2] + court, a[3] + margin)
    return (a[0] - court, a[1] - margin, a[0], a[3] + margin)


def lbox_of(h):
    w, hh = h["outline_um"]
    if h.get("orient", "R0") in ("R90", "R270", "MXR90", "MYR90"):
        w, hh = hh, w
    return (h["origin_um"][0], h["origin_um"][1], h["origin_um"][0] + w, h["origin_um"][1] + hh)


def intruders(t, rect):
    return sorted((n for n, h in lanes_of(t).items() if hit(lbox_of(h), rect, -0.01)),
                  key=lambda n: lbox_of(lanes_of(t)[n])[1])


def court_slots(t, rect, moving, extra_w=0.0, anywhere=False, banned=None):
    """greedy nearest legal origin for each moving lane; -> ({inst: (x, y)}, [lanes without a slot]).  Tier 1 (the
    probed form): lane side of the vn face only.  anywhere=True (tier 2, a lane with no tier-1 slot): any legal origin
    outside the court.  extra_w: outline growth on the lane side (die re-floor sizing).  banned {inst: [(x, y)]}: origins
    within 100 um of one are skipped (a slot the re-site refused)."""
    W, Ht = t["outline_um"]
    a = vn_a(t)
    east = rect[0] >= a[2] - 0.01
    face = rect[0] if east else rect[2]
    xmin = LR.EDGE if east else LR.EDGE - extra_w
    if east:
        W += extra_w
    L = lanes_of(t)
    fixed = [lbox_of(h) for n, h in L.items() if n not in moving]
    other = [b[1:] for b in H.boxes(t) if not H.LN.search(b[0])]
    bands = H.band_rects(t)
    ft = LR.ft_points(t)
    taken, out, left = list(fixed), {}, []
    for n in moving:
        h = L[n]
        b0 = lbox_of(h)
        w, hh = b0[2] - b0[0], b0[3] - b0[1]
        best = None
        ban = (banned or {}).get(n, [])
        for i in range(int(math.ceil(xmin / G - 1e-6)), int((W - w - LR.EDGE) / G) + 1):
            x = round(i * G, 3)
            if x + w > W - LR.EDGE + 1e-6:
                continue
            for j in range(1, int((Ht - hh - LR.EDGE) / G) + 1):
                y = round(j * G, 3)
                d = abs(x - b0[0]) + abs(y - b0[1])
                if best is not None and d >= best[0]:
                    continue
                r = (x, y, x + w, y + hh)
                if not anywhere and (x < face - 1e-6 if east else x + w > face + 1e-6):     # tier 1: lane side of the vn face
                    continue
                if any(abs(x - bx) + abs(y - by) < 100.0 for bx, by in ban):
                    continue
                if y + hh > Ht - LR.EDGE + 1e-6 or hit(r, rect) or any(hit(r, o, LR.OBS_GAP - 1e-6) for o in other) or any(hit(r, o, LR.BAND_GAP - 1e-6) for o in bands):
                    continue
                if any(not (x >= o[2] + LR.COL_GAP - 1e-6 or o[0] >= x + w + LR.COL_GAP - 1e-6 or y >= o[3] + LR.ROW_GAP - 1e-6 or o[1] >= y + hh + LR.ROW_GAP - 1e-6) for o in taken):
                    continue
                if any(r[0] - 2.16 < p[0] < r[2] + 2.16 and r[1] - 2.16 < p[1] < r[3] + 2.16 for p in ft):
                    continue
                best = (d, x, y)
        if best is None:
            left.append(n)
            continue
        out[n] = (best[1], best[2])
        taken.append((best[1], best[2], best[1] + w, best[2] + hh))
    return out, left


# ------------------------------------------------------------------------------------------------- station registers
def lane_groups(t):
    """(class, lane inst) -> hi / ho station rows with registers, classed by the kit's own rule (kit_istations.core_class)"""
    names = {int(re.search(r"g_ln\[(\d+)\]", n)[1]): n for n in lanes_of(t)}
    out = {}
    for e in t.get("internal_stations") or []:
        try:
            c, _, lane = KI.core_class(e)
        except Exception:
            continue
        if c in ("hi", "ho") and lane is not None and e.get("regs_um") and int(lane) in names:
            out.setdefault((c, names[int(lane)]), []).append(e)
    return out


CLONEROWS = lambda: os.environ.get("OT_RESITE_CLONEROWS") == "1"      # noqa: E731


def clone_rows(t):
    """S81-LANEROWS 12-09 (OT_RESITE_CLONEROWS=1, fix 2 of the lane mover): a lane with NO hi (or no ho) station row at all gets the
    rows of that class cloned from the staged lanes.  The leaf RTL applies one CS_HI_D / CS_HO_D to all 16 lanes
    (kit_istations.core_stations: a lane without a sited row only has its stages placed by GPL), so the stationless lane's registers are
    in the bound RTL already: the clone describes them (regs count = the class depth, 0 extra cycles; any stage add-stage then
    puts on the class is the existing per-class +1).  One row per conn of the class, the conns being the union over the type's staged
    lanes (u_a and u_b x the class ports); the vn-side end (from_um) is the template row's (one pin per vn port), the lane-side end (to_um) is the
    template's shifted by the lane-origin delta (same orient and outline required).  Partial lanes (some conns of a class) are left as
    they are.  -> (lanes cloned, rows cloned); resite_lane_rows then seats the registers."""
    hc = lanes_of(t)
    lg = lane_groups(t)
    ist = t.setdefault("internal_stations", [])
    lane_no = {n: int(re.search(r"g_ln\[(\d+)\]", n)[1]) for n in hc}
    cloned, nrows = set(), 0
    for c in ("hi", "ho"):
        have = {n for (cc, n) in lg if cc == c}
        miss = sorted(set(hc) - {n for (cc, n) in lane_groups(t) if cc == c} - {n for n in hc if any(
            KI.core_class(e)[0] == c and KI.core_class(e)[2] == lane_no[n] for e in ist)})
        if not miss or not have:
            continue
        tmpl = {}
        for n in sorted(have):
            for e in lg[(c, n)]:
                key = e["conn"].replace("g_ln[%d]" % lane_no[n], "g_ln[#]")
                if key not in tmpl or len(e["regs_um"]) > len(tmpl[key][0]["regs_um"]):
                    tmpl[key] = (e, n)
        D = max(len(e["regs_um"]) for e, _ in tmpl.values())
        for m in miss:
            for key, (e, n) in sorted(tmpl.items()):
                a, b = hc[n], hc[m]
                if a.get("orient", "R0") != b.get("orient", "R0") or a["outline_um"] != b["outline_um"]:
                    raise ValueError(f"cannot clone {c} rows to {m}: orient / outline differ from the template lane {n}")
                d = (b["origin_um"][0] - a["origin_um"][0], b["origin_um"][1] - a["origin_um"][1])
                lane_end = "to_um"                  # every hi / ho row runs vn pin (from_um) -> lane pin (to_um); the class only says the data direction
                row = {k: copy.deepcopy(v) for k, v in e.items() if k not in ("bit_sites_um", "bit_site_cell_um", "face_bit_sites_um")}
                for k in ("conn", "capture", "launch"):
                    if isinstance(row.get(k), str):
                        row[k] = row[k].replace("g_ln[%d]" % lane_no[n], "g_ln[%d]" % lane_no[m])
                row[lane_end] = [round(row[lane_end][0] + d[0], 4), round(row[lane_end][1] + d[1], 4)]
                k0 = len(row["regs_um"])
                row["regs_um"] = [list(q) for q in row["regs_um"]] + [list(row["regs_um"][-1])] * (D - k0)
                row["note"] = (f"S81-LANEROWS 12-09: {c} row cloned from {n} for the stationless lane {m} ({D} stages = the leaf's CS_{c.upper()}_D, "
                               f"0 cycles; the bound RTL has them on every lane); sites by leaf_resite")
                ist.append(row)
                nrows += 1
            cloned.add(m)
    return sorted(cloned), nrows


def resite_lane_rows(t, moved, add_stage=False, force_extra=None):
    """hi / ho registers of every moved lane: equal arc on the free path between the lane group's mean end pins, one
    clean-footprint site per lane stage.  -> (report rows, refusal or None)
    add_stage (S81-WIDEN-BIND 12-08, OWNER rule 3 "data paths add register stages"): a class (hi / ho) with a hop over HOP
    gets +1 lane stage (repeated up to MAX_ADD_STAGE) on EVERY row of that class in the type (one CS_HI_D / CS_HO_D per leaf, the leaf_regrid S81-HI-STAGE
    form: +1 cycle on that class), the rows of its unmoved lanes are re-spaced with it; still over HOP refuses."""
    groups = lane_groups(t)
    depth0 = {id(e): len(e["regs_um"]) for es in groups.values() for e in es if e.get("regs_um")}

    def run(lanes, extra):
        RT = LR.Router(t)
        B = H.boxes(t)
        rep, over = [], set()
        for (c, inst), es in sorted(groups.items()):
            if inst not in lanes and not extra.get(c):
                continue
            es = [e for e in es if e.get("regs_um")]
            if not es:
                continue
            a = [sum(e["from_um"][i] for e in es) / len(es) for i in (0, 1)]
            b = [sum(e["to_um"][i] for e in es) / len(es) for i in (0, 1)]
            vn, lp = (a, b) if c == "hi" else (b, a)
            pts = RT.path(vn, lp)
            if pts is None:
                return rep, f"no free path for {c} {inst}", over
            if c == "ho":
                pts = pts[::-1]
            D = max(depth0[id(e)] for e in es) + extra.get(c, 0)
            Lp = LR.plen(pts)
            n = H.lane_flops(es)
            W, Ht = t["outline_um"]

            def clean(p):
                for r in range(0, 20):
                    ring = [(p[0] + dx * G, p[1] + dy * G) for dx in range(-r, r + 1) for dy in {-(r - abs(dx)), r - abs(dx)}]
                    for s in sorted(ring, key=lambda s: md(s, p)):
                        if LR.EDGE <= s[0] <= W - LR.EDGE and LR.EDGE <= s[1] <= Ht - LR.EDGE and H.clear(s, B) >= 4.32 and H.seat_bank(s, n, B, t["outline_um"])["ok"]:
                            return [round(s[0], 3), round(s[1], 3)]
                return None

            def seats(off):
                """D sites on the path; off = arc of the station nearest the vn end (None: equal arc).  The rows of one lane leave the
                vn face from pins spread along it, so the vn-end hop of a row is (its pin to the group's mean pin) + that arc."""
                if off is None or D == 1:
                    arcs = [Lp * (j + 1) / (D + 1) for j in range(D)] if off is None else [off]
                else:
                    arcs = [off + (Lp - off) * j / D for j in range(D)]
                if c == "ho":                                   # pts run lane -> vn for ho: the vn end is the path end
                    arcs = sorted(Lp - x for x in arcs) if off is not None else arcs
                out = []
                for j, x in enumerate(arcs):
                    q = clean(LR.at(pts, x))
                    if q is None:
                        return None, j
                    out.append(q)
                return out, None

            def hop_of(sites):
                w = 0.0
                for e in es:
                    k = depth0[id(e)] + extra.get(c, 0)
                    chain = [e["from_um"]] + [sites[min(j, D - 1)] for j in range(k)] + [e["to_um"]]
                    w = max(w, max(md(p, q) for p, q in zip(chain, chain[1:])))
                return w

            sites, bad = seats(None)
            if sites is None:
                return rep, f"no clean bank site for {c} {inst} stage {bad}", over
            worst = hop_of(sites)
            if worst > HOP + 1e-6 and add_stage:
                # S81-WIDEN-BIND 12-08: before a stage is added, the vn-end station slides toward the vn face (0 cycles)
                off = Lp / (D + 1) - G
                while off > -G and worst > HOP + 1e-6:
                    alt, _ = seats(max(off, 0.0))
                    if alt is not None and hop_of(alt) < worst - 1e-6:
                        sites, worst = alt, hop_of(alt)
                    off -= 2 * G
            # DIE-S81-KV 12-09 fix 1 (OT_RESITE_ENDSTAGE=1): the end stage of a row is seated near the row's OWN pin; the equal-arc
            # shared station sits near the group MEAN, and the pin spread (up to 321 um) is a hop the stage count cannot shorten
            rowregs = {}
            for e in es:
                k = depth0[id(e)] + extra.get(c, 0)
                regs = [list(sites[min(j, D - 1)]) for j in range(k)]
                if os.environ.get("OT_RESITE_ENDSTAGE") == "1" and k >= 1:
                    for end in (0, k - 1):
                        pin = e["from_um"] if end == 0 else e["to_um"]
                        if md(pin, regs[end]) <= HOP - 8:
                            continue
                        f = 0.5
                        q = clean([pin[0] + (regs[end][0] - pin[0]) * f, pin[1] + (regs[end][1] - pin[1]) * f])
                        if q is not None:
                            regs[end] = q
                rowregs[id(e)] = regs
            if rowregs:
                w2 = 0.0
                for e in es:
                    chain = [e["from_um"]] + rowregs[id(e)] + [e["to_um"]]
                    w2 = max(w2, max(md(a_, b_) for a_, b_ in zip(chain, chain[1:])))
                if os.environ.get("OT_RESITE_ENDSTAGE") == "1":
                    worst = w2
            for e in es:
                e["regs_um"] = rowregs[id(e)]
                tag = f" | S81-LEAF-GEN {c} re-sited for the moved lane"
                if extra.get(c):
                    tag = f" | S81-LEAF-GEN +{extra[c]} per-lane {c} stage (+{extra[c]} cycle, restage LF_CS_{c.upper()}_D): a moved lane's path was over {HOP:g} um a hop"
                if not (e.get("note") or "").endswith(tag):
                    e["note"] = (e.get("note") or "") + tag
            row = dict(cls=c, lane=inst, rows=len(es), stages=D, path_um=round(Lp, 1), worst_hop_um=round(worst, 1))
            if extra.get(c):
                row["add_stage"] = extra[c]
            rep.append(row)
            if worst > HOP + 1e-6:
                over.add(c)
                if not add_stage or extra.get(c, 0) >= MAX_ADD_STAGE:
                    return rep, f"hop {worst:.0f} um > {HOP:g} on {c} {inst} with {D} stages", over
        return rep, None, over

    notes0 = {id(e): e.get("note") for es in groups.values() for e in es}
    regs0 = {id(e): [list(q) for q in e["regs_um"]] for es in groups.values() for e in es if e.get("regs_um")}
    extra = dict(force_extra or {})
    rep, why, over = run(set(moved), extra)
    while over and add_stage and not why:
        for es in groups.values():                      # again from the base rows of this call, one more stage on each over-reach class
            for e in es:
                if id(e) in regs0:
                    e["regs_um"] = [list(q) for q in regs0[id(e)]]
                if notes0[id(e)] is None:
                    e.pop("note", None)
                else:
                    e["note"] = notes0[id(e)]
        for c in over:
            extra[c] = extra.get(c, 0) + 1
        rep, why, over = run(set(moved), extra)
    return rep, why


def stations_to_banks(t, base):
    """S81-WIDEN-BIND 12-08: a lane bank that the bank legaliser had to seat further than DRIFT from its station (and 20 um further
    than in the base) takes its station WITH it: the station register site of that lane / class / stage becomes the bank centroid
    (0 cycles).  -> list of moved stations; ValueError when the moved station puts a hop over HOP."""
    out = []
    d, d0 = bank_drift(t), bank_drift(base)
    banks = {b["id"]: b for b in (t.get("clock") or {}).get("soft_reg_banks") or []}
    for k in sorted(k for k, v in d.items() if v > DRIFT and v > d0.get(k, 0.0) + 20.0):
        m = BANK_RE.search(k)
        ln, c, stage = int(m[1]), m[2], int(m[3])
        inst = next((n for n in lanes_of(t) if n.endswith("g_ln[%d].u_l" % ln)), None)
        es = [e for e in lane_groups(t).get((c, inst), []) if e.get("regs_um")]
        if not es:
            continue
        D = max(len(e["regs_um"]) for e in es)
        i = stage if c == "hi" else D - 1 - stage
        if not 0 <= i < D:
            continue
        cx, cy = centroid(banks[k])
        site = [round(cx, 3), round(cy, 3)]
        for e in es:
            e["regs_um"][min(i, len(e["regs_um"]) - 1)] = list(site)
            worst = max(LR._hops(e))
            if worst > HOP + 1e-6:
                raise ValueError(f"station of bank {k} moved to its bank: hop {worst:.0f} um > {HOP:g}")
            e["note"] = (e.get("note") or "") + f" | S81-LEAF-GEN station {c} stage {stage} moved to its bank ({d[k]:.0f} um off)"
        out.append(dict(bank=k, lane=inst, cls=c, stage=stage, was_off_um=round(d[k], 1), site=site))
    return out


def unbury(t, base):
    """LEAF-REFUSED 12-08 (t7 leafdn_i0: the +1 station of fix_hops landed inside vn.u_b): a station register newly inside a core
    steps to the nearest clear point (trim_hops then judges its hops).  -> list of moves"""
    B = H.boxes(t)
    W, Ht = t["outline_um"]
    new = stale_items(t)["station_in_core"] - stale_items(base)["station_in_core"]
    inn = lambda p: any(b[1] + 1e-6 < p[0] < b[3] - 1e-6 and b[2] + 1e-6 < p[1] < b[4] - 1e-6 for b in B)    # noqa: E731
    out = []
    for i in sorted(new):
        e = t["internal_stations"][i]
        for j, p in enumerate(e["regs_um"]):
            if not inn(p):
                continue
            q = None
            for r in range(1, 160):
                ring = [[round(p[0] + a * G / 2, 3), round(p[1] + b * G / 2, 3)] for a in range(-r, r + 1) for b in {-(r - abs(a)), r - abs(a)}]
                ok = [c for c in ring if LR.EDGE <= c[0] <= W - LR.EDGE and LR.EDGE <= c[1] <= Ht - LR.EDGE and H.clear(c, B) >= 4.32]
                if ok:
                    hops = lambda c: max(LR._hops(dict(e, regs_um=e["regs_um"][:j] + [c] + e["regs_um"][j + 1:])))      # noqa: E731
                    q = min(ok, key=hops if e.get("from_um") and e.get("to_um") else (lambda c: md(c, p)))
                    break
            if q:
                out.append(dict(row=i, stage=j, old=list(p), new=q))
                e["regs_um"][j] = q
    return out


def trim_hops(t, base, reach=60.0, step=1.08):
    """LEAF-REFUSED 12-08 (t36: LR.seat nudged a hi register to a 405.08 um hop): a station row newly over HOP gets one of its
    registers stepped to the nearest site that closes it (0 cycles).  Every row sharing that register site moves with it and none
    of them may go over HOP.  -> list of moves"""
    st = t.get("internal_stations") or []
    st0 = base.get("internal_stations") or []
    ok = lambda i, e: not (e.get("regs_um") and e.get("from_um") and e.get("to_um"))                      # noqa: E731
    new = [i for i, e in enumerate(st) if not ok(i, e) and max(LR._hops(e)) > HOP + 1e-6
           and not (i < len(st0) and st0[i].get("regs_um") and st0[i].get("from_um") and max(LR._hops(st0[i])) > HOP + 1e-6)]
    if not new:
        return []
    B = H.boxes(t)
    W, Ht = t["outline_um"]
    out = []
    n = int(reach / step)
    ring = sorted(((a * step, b * step) for a in range(-n, n + 1) for b in range(-(n - abs(a)), n - abs(a) + 1)), key=lambda d: abs(d[0]) + abs(d[1]))
    for i in new:
        e = st[i]
        if max(LR._hops(e)) <= HOP + 1e-6:
            continue
        for j, old in enumerate(e["regs_um"]):
            share = [(f, k) for f in st if f.get("regs_um") and f.get("from_um") and f.get("to_um")
                     for k, r in enumerate(f["regs_um"]) if abs(r[0] - old[0]) < 1e-3 and abs(r[1] - old[1]) < 1e-3]
            was = [max(max(LR._hops(f)), HOP) for f, _ in share]
            need = min(4.32, H.clear(old, B))

            def fits(q):
                for (f, k), w in zip(share, was):
                    regs = list(f["regs_um"])
                    regs[k] = q
                    limit = HOP if f is e else w
                    if max(LR._hops(dict(f, regs_um=regs))) > limit + 1e-6:
                        return False
                return True
            q = next((c for c in ([round(old[0] + dx, 3), round(old[1] + dy, 3)] for dx, dy in ring)
                      if LR.EDGE <= c[0] <= W - LR.EDGE and LR.EDGE <= c[1] <= Ht - LR.EDGE and fits(c) and H.clear(c, B) >= need), None)
            if q:
                was_at = list(old)
                for f, k in share:
                    f["regs_um"][k] = list(q)
                out.append(dict(row=i, stage=j, rows=len(share), old=was_at, new=q))
                break
    return out


# ------------------------------------------------------------------------------------------------- soft register banks
def bank_box(b, dx=0.0, dy=0.0):
    cw, ch = b["bit_site_cell_um"]
    xs = [p[0] for p in b["bit_sites_um"]]
    ys = [p[1] for p in b["bit_sites_um"]]
    return (min(xs) + dx, min(ys) + dy, max(xs) + cw + dx, max(ys) + ch + dy)


def centroid(b):
    s = b["bit_sites_um"]
    return (sum(p[0] for p in s) / len(s), sum(p[1] for p in s) / len(s))


def station_site(t, ln, c, stage, nstage=None):
    """mean register of bank stage `stage` of lane ln's class c station rows (ho banks count from the vn end)"""
    inst = next((n for n in lanes_of(t) if n.endswith("g_ln[%d].u_l" % ln)), None)
    es = [e for e in lane_groups(t).get((c, inst), []) if e.get("regs_um")]
    if not es:
        return None
    D = max(len(e["regs_um"]) for e in es)
    i = stage if c == "hi" else D - 1 - stage
    if not 0 <= i < D:
        return None
    p = [e["regs_um"][min(i, len(e["regs_um"]) - 1)] for e in es]
    return (sum(q[0] for q in p) / len(p), sum(q[1] for q in p) / len(p))


class Occ:
    """closed rectangles in 10 um buckets"""

    def __init__(self, rects=()):
        self.d = {}
        for r in rects:
            self.add(r)

    def keys(self, r):
        return ((i, j) for i in range(int(r[0] // 10), int(r[2] // 10) + 1) for j in range(int(r[1] // 10), int(r[3] // 10) + 1))

    def add(self, r):
        for k in self.keys(r):
            self.d.setdefault(k, []).append(r)

    def hit(self, r):
        return any(r[0] < o[2] - 1e-6 and o[0] < r[2] - 1e-6 and r[1] < o[3] - 1e-6 and o[1] < r[3] - 1e-6 for k in self.keys(r) for o in self.d.get(k, ()))


def cells(sites, cell, dx=0.0, dy=0.0):
    cw, ch = cell
    return [(x + dx, y + dy, x + dx + cw, y + dy + ch) for x, y in sites]


def legalise(t, sites, cell, target, hard, occ, reach=BANK_REACH):
    """nearest (L1) lattice translate (dx, dy) of a flop group, starting at `target`, with every cell inside the outline,
    clear of the `hard` rects and of the `occ` cells.  -> (dx, dy) or None"""
    W, Ht = t["outline_um"]
    tx, ty = round(target[0] / 0.054) * 0.054, round(target[1] / 0.27) * 0.27
    xs = [p[0] for p in sites]
    ys = [p[1] for p in sites]
    box = (min(xs), min(ys), max(xs) + cell[0], max(ys) + cell[1])
    n = int(reach / SX)
    for r in range(0, n + 1):
        for i in range(-r, r + 1):
            for j in {-(r - abs(i)), r - abs(i)}:
                dx, dy = round(tx + i * SX, 3), round(ty + j * SY, 3)
                b = (box[0] + dx, box[1] + dy, box[2] + dx, box[3] + dy)
                if b[0] < 0 or b[1] < 0 or b[2] > W or b[3] > Ht:
                    continue
                near = [h for h in hard if hit(b, h)]
                cs = cells(sites, cell, dx, dy)
                if near and any(hit(c, h) for c in cs for h in near):
                    continue
                if any(occ.hit(c) for c in cs):
                    continue
                return dx, dy
    return None


def shift_sites(sites, dx, dy):
    return [[round(x + dx, 4), round(y + dy, 4)] for x, y in sites]


def hard_rects(t, halo=HALO):
    return [(b[1] - halo, b[2] - halo, b[3] + halo, b[4] + halo) for b in H.boxes(t)] + [tuple(r) for r in H.band_rects(t)]


def ft_groups(t):
    """(slot dict, stage index, flat list of [x, y]) for every ft bit-site stage"""
    for f in t.get("ft_slots") or []:
        bs = f.get("bit_sites_um") or []
        for j, row in enumerate(bs):
            if row and isinstance(row[0], (list, tuple)):
                yield f, j, row


def resite_banks(t, base, moved, targets=None, occ_extra=()):
    """moved: {inst: (old box, (dx, dy))}.  Re-sites clock.soft_reg_banks and ft bit-site stages of t (base = the type
    before the move).  -> (report, refusal or None)"""
    rep = dict(banks=0, ft=0, max_um=0.0)
    banks = (t.get("clock") or {}).get("soft_reg_banks") or []
    bbase = {b["id"]: b for b in (base.get("clock") or {}).get("soft_reg_banks") or []}
    hard = hard_rects(t)
    new_boxes = [corebox(t)[n] for n in moved]
    new_boxes = [(a - HALO, b - HALO, c + HALO, d + HALO) for a, b, c, d in new_boxes]
    todo = []
    for b in banks:
        m = BANK_RE.search(b["id"])
        target = None
        if m:
            ln, c, j = int(m[1]), m[2], int(m[3])
            inst = next((n for n in lanes_of(t) if n.endswith("g_ln[%d].u_l" % ln)), None)
            new, old = station_site(t, ln, c, j), station_site(base, ln, c, j)
            if new and old and md(new, old) > 0.5:
                bc = centroid(bbase.get(b["id"], b))
                off = (bc[0] - old[0], bc[1] - old[1])
                if abs(off[0]) + abs(off[1]) > DRIFT:      # already stale in the base: heal onto its station
                    off = (0.0, 0.0)
                cur = centroid(b)
                target = (new[0] + off[0] - cur[0], new[1] + off[1] - cur[1])
            elif inst in moved and not new:
                if station_site(t, ln, c, 0) is None:
                    return rep, f"lane bank {b['id']} has no station rows to follow"
                target = moved[inst][1]                   # a stage past the station depth stands at the lane end
        elif targets and b["id"] in targets:
            target = targets[b["id"]]
        else:
            bb = bank_box(b)
            for n, (ob, d) in moved.items():
                if hit(bb, ob, RIDE):
                    target = d
                    break
        if target is None and any(hit(bank_box(b), h) for h in new_boxes) and any(hit(c, h) for h in new_boxes for c in cells(b["bit_sites_um"], b["bit_site_cell_um"])):
            target = (0.0, 0.0)
        if target is not None:
            todo.append((b, target))
    ftodo = []
    for f, j, row in ft_groups(t):
        cell = f.get("bit_site_cell_um") or [1.404, 0.27]
        cs = cells(row, cell)
        if any(hit(c, h) for c in cs for h in new_boxes):
            ftodo.append((f, j, row, cell))
    ids = {id(b) for b, _ in todo}
    fids = {(id(f), j) for f, j, _, _ in ftodo}
    occ = Occ(occ_extra)
    for b in banks:
        if id(b) not in ids:
            for c in cells(b["bit_sites_um"], b["bit_site_cell_um"]):
                occ.add(c)
    for f, j, row in ft_groups(t):
        if (id(f), j) not in fids:
            for c in cells(row, f.get("bit_site_cell_um") or [1.404, 0.27]):
                occ.add(c)
    for f, j, row, cell in ftodo:            # ft stages first: their reach is the tighter rule
        d = legalise(t, row, cell, (0.0, 0.0), hard, occ, reach=160.0)
        if d is None and ADD_REACH:
            d = legalise(t, row, cell, (0.0, 0.0), hard, occ, reach=ADD_REACH)
        if d is None:
            return rep, f"no legal spot for ft {f.get('name')} stage {j} within {ADD_REACH or 160.0:g} um"
        new = shift_sites(row, *d)
        row[:] = new
        regs = f.get("regs_um")
        if regs and j < len(regs) and isinstance(regs[j], (list, tuple)):
            regs[j] = [round(regs[j][0] + d[0], 4), round(regs[j][1] + d[1], 4)] + list(regs[j][2:])
        for c in cells(row, cell):
            occ.add(c)
        rep["ft"] += 1
        rep["max_um"] = max(rep["max_um"], round(abs(d[0]) + abs(d[1]), 1))
    for b, target in sorted(todo, key=lambda x: -len(x[0]["bit_sites_um"])):
        d = legalise(t, b["bit_sites_um"], b["bit_site_cell_um"], target, hard, occ)
        if d is None:
            return rep, f"no legal spot for bank {b['id']} within {BANK_REACH:g} um of its target"
        b["bit_sites_um"] = shift_sites(b["bit_sites_um"], *d)
        for c in cells(b["bit_sites_um"], b["bit_site_cell_um"]):
            occ.add(c)
        rep["banks"] += 1
        rep["max_um"] = max(rep["max_um"], round(abs(d[0] - target[0]) + abs(d[1] - target[1]), 1))
    return rep, None


def seat_sinks(t, moved_boxes):
    """explicit clock sink points under a moved core -> nearest free point"""
    B = H.boxes(t)
    W, Ht = t["outline_um"]
    n = 0
    for key in ("sink_sites_um", "reach_fix_sinks"):
        for r in (t.get("clock") or {}).get(key) or []:
            if any(b[0] < r[0] < b[2] and b[1] < r[1] < b[3] for b in moved_boxes):
                for k in range(1, 200):
                    q = next(((r[0] + dx * G / 2, r[1] + dy * G / 2) for dx in range(-k, k + 1) for dy in (-(k - abs(dx)), k - abs(dx))
                              if 0 <= r[0] + dx * G / 2 <= W and 0 <= r[1] + dy * G / 2 <= Ht and H.clear((r[0] + dx * G / 2, r[1] + dy * G / 2), B) >= 4.32), None)
                    if q:
                        r[0], r[1] = round(q[0], 3), round(q[1], 3)
                        n += 1
                        break
    return n


# ------------------------------------------------------------------------------------------------- apply
def reseat_face_bus(t, moved_boxes, reach=200.0):
    """REDESIGN-LEAF 12-04 (t74 stations 298 leafup_o0 / 299 leafdn_i0 fell inside a moved vn_b: `move` refused station_in_core):
    a face-bus station stage (conn "bus:") whose bit sites or register stand under a moved core takes the nearest legal translate
    of the whole stage block (clear of every core + halo, the outline, the soft banks and the other stages), regs_um with it.
    A stage that stands clear is untouched; none found within `reach` -> ValueError (the move refuses, base restored).
    -> [{row, stage, d}]"""
    B = [b[1:] for b in H.boxes(t)]
    inn = lambda p: any(b[0] + 1e-6 < p[0] < b[2] - 1e-6 and b[1] + 1e-6 < p[1] < b[3] - 1e-6 for b in B)    # noqa: E731
    mb = [tuple(b) for b in moved_boxes]
    near = lambda p: any(b[0] - 1.0 < p[0] < b[2] + 1.0 and b[1] - 1.0 < p[1] < b[3] + 1.0 for b in mb)       # noqa: E731
    hard = hard_rects(t)
    occ = Occ()
    for b in (t.get("clock") or {}).get("soft_reg_banks") or []:
        for c in cells(b["bit_sites_um"], b["bit_site_cell_um"]):
            occ.add(c)
    st = [e for e in t.get("internal_stations") or [] if str(e.get("conn", "")).startswith("bus:") and e.get("bit_sites_um")]
    todo = [(e, j) for e in st for j, blk in enumerate(e["bit_sites_um"])
            if any(inn(p) and near(p) for p in blk) or (j < len(e.get("regs_um") or []) and inn(e["regs_um"][j]) and near(e["regs_um"][j]))]
    skip = {(id(e), j) for e, j in todo}
    for e in st:
        for j, blk in enumerate(e["bit_sites_um"]):
            if (id(e), j) not in skip:
                for c in cells(blk, e["bit_site_cell_um"]):
                    occ.add(c)
    out = []
    for e, j in todo:
        blk, cell = e["bit_sites_um"][j], e["bit_site_cell_um"]
        d = legalise(t, blk, cell, (0.0, 0.0), hard, occ, reach=reach)
        if d is None and ADD_REACH:
            d = legalise(t, blk, cell, (0.0, 0.0), hard, occ, reach=ADD_REACH)
        if d is None:
            raise ValueError(f"face-bus {e['conn']} stage {j}: no legal block within {reach:g} um of its site")
        e["bit_sites_um"][j] = shift_sites(blk, *d)
        if j < len(e.get("regs_um") or []):
            was = list(e["regs_um"][j])
            e["regs_um"][j] = [round(was[0] + d[0], 4), round(was[1] + d[1], 4)]
            if inn(e["regs_um"][j]) and not inn(was):     # LEAF-REG 12-06 (t74 leafdn_i0: LR.seat had already cleared the register; the block shift put it under the second moved core)
                e["regs_um"][j] = was
        for c in cells(e["bit_sites_um"][j], cell):
            occ.add(c)
        e["note"] = (e.get("note") or "") + " | REDESIGN-LEAF face-bus stage re-seated for a moved core"
        out.append(dict(row=e["conn"], stage=j, d=[round(d[0], 3), round(d[1], 3)]))
    return out


def apply_moves(P, tn, moves, root=None, add_stage=None):
    """moves = {inst: (x, y) new origin}.  Edits P type tn in place; on refusal the base type is restored.
    add_stage (default: ADD_STAGE = --add-stage / env OT_RESITE_ADD_STAGE=1): register stages are added instead of refusing (a lane class
    over HOP: +1 lane stage; a station row fix_hops grew: kept), a bank seated off its station takes the station with it, and
    every station row / lane already over HOP in the base is re-seated too (a zero move of one core = the legs-only form)."""
    add_stage = ADD_STAGE if add_stage is None else add_stage
    t = P["partition_types"][tn]
    base = copy.deepcopy(t)
    hc = {h["inst"]: h for h in t["hard_cores"]}
    r = dict(type=tn, moves={n: [list(hc[n]["origin_um"]), list(v)] for n, v in moves.items()})
    try:
        old = {n: lbox_of(hc[n]) for n in moves}
        delta = {n: (v[0] - hc[n]["origin_um"][0], v[1] - hc[n]["origin_um"][1]) for n, v in moves.items()}
        sd = {n: dict(origin_um=list(v), orient=hc[n].get("orient", "R0")) for n, v in moves.items()}
        r["rigid"] = H.move_lanes(t, sd, 0, budgets=P.get("budgets"), root=root)
        ov = [(a, b) for i, (a, *ra) in enumerate(H.boxes(t)) for b, *rb in H.boxes(t)[i + 1:] if hit(ra, rb, -0.001) and (a in moves or b in moves)]
        if ov:
            raise ValueError(f"core overlap after the move: {ov[:3]}")
        lanes = set(moves) & set(lanes_of(t))
        if CLONEROWS():
            cl, nr = clone_rows(t)
            r["cloned_lanes"], r["cloned_rows"] = cl, nr
            lanes |= set(cl)          # the cloned registers are seated now, moved lane or not
        bare = sorted(n for n in lanes if not all((c, n) in (lane_groups(t) if CLONEROWS() else lane_groups(base)) for c in ("hi", "ho")))
        if bare:
            raise ValueError(f"lane(s) without hi and ho station rows (the vn link is not re-sitable, its hop unchecked): {bare}")
        # LEAF-REG 12-06: a moved NON-lane core (vn) drags the vn end of hi / ho rows; a lane whose row is now over HOP and longer than in the base is re-spaced too
        was = {(c, n): max((max(LR._hops(e)) for e in es if e.get("regs_um") and e.get("from_um") and e.get("to_um")), default=0.0) for (c, n), es in lane_groups(base).items()}
        grew = {n for (c, n), es in lane_groups(t).items() for e in es if e.get("from_um") and e.get("to_um") and max(LR._hops(e)) > max(HOP, was.get((c, n), 0.0)) + 1e-6}
        if add_stage:       # S81-WIDEN-BIND 12-08 (OWNER: legs over reach are fixed now, routed or not): every lane with a hop over HOP, also one the base already had
            grew |= {n for (c, n), es in lane_groups(t).items() for e in es if e.get("regs_um") and e.get("from_um") and e.get("to_um") and max(LR._hops(e)) > HOP + 1e-6}
        r["lanes_respaced"] = sorted(grew - lanes)
        r["lane_rows"], why = resite_lane_rows(t, lanes | grew, add_stage=add_stage)
        if why:
            raise ValueError(why)
        r["seated"] = len(LR.seat(t))
        if add_stage:
            # S81-WIDEN-BIND 12-08 (t53__clb66fa5cb: LR.seat moved a lane station 110 um to a clean seat, first hi hop 343 -> 453 um):
            # a lane class left over HOP by the seating gets one more lane stage on every row of the class, then the seating again
            for _k in range(MAX_ADD_STAGE):
                overc = sorted({c for (c, n), es in lane_groups(t).items() for e in es if e.get("regs_um") and e.get("from_um") and e.get("to_um") and max(LR._hops(e)) > HOP + 1e-6})
                if not overc:
                    break
                alln = {n for (c, n) in lane_groups(t) if c in overc}
                more, why = resite_lane_rows(t, alln, add_stage=True, force_extra={c: 1 for c in overc})
                if why:
                    raise ValueError(why + " (after seating)")
                keep = [x for x in r["lane_rows"] if not any(x["cls"] == y["cls"] and x["lane"] == y["lane"] for y in more)]
                for y in more:
                    y["add_stage"] = y.get("add_stage", 0) + sum(x.get("add_stage", 0) for x in r["lane_rows"] if x["cls"] == y["cls"] and x["lane"] == y["lane"])
                r["lane_rows"] = keep + more
                r["seated"] += len(LR.seat(t))
        r["face_bus"] = reseat_face_bus(t, [corebox(t)[n] for n in moves])
        # add_stage: every row over HOP, also those the base already had -- but never a face-bus row ("bus:"): its station count is
        # die-visible (t7 leafdn_i0 +1 -> bind "native stations dn_s_0N_L0: fixed_cycles must equal source + destination")
        before = base.get("internal_stations") or []
        never = dict(from_um=[0.0, 0.0], regs_um=[[1e9, 0.0]], to_um=[0.0, 0.0])      # "was longer than anything": fix_hops leaves the row
        hf = LR.fix_hops(t, [never if str(o.get("conn", "")).startswith("bus:") else {} for o in before] if add_stage else before)
        r["hop_fix"] = dict(resited=len(hf["resited"]), grown=len(hf["grown"]), left=len(hf["left"]))
        if hf["left"] or (hf["grown"] and not add_stage):
            raise ValueError(f"station rows need a new stage or stay over reach: {(hf['grown'] + hf['left'])[:3]}")
        r["banks"], why = resite_banks(t, base, {n: (old[n], delta[n]) for n in moves})
        if why:
            raise ValueError(why)
        r["sinks_seated"] = seat_sinks(t, [corebox(t)[n] for n in moves])
        if add_stage:
            r["stations_to_banks"] = stations_to_banks(t, base)
            r["unbury"] = unbury(t, base)
            r["trim_hops"] = trim_hops(t, base)
            st = {x["cls"]: x["add_stage"] for x in r["lane_rows"] if x.get("add_stage")}
            if st or hf["grown"]:
                r["cycles"] = "; ".join([f"+{n} on CS_{c.upper()}_D" for c, n in sorted(st.items())] + ([f"+1 on {len(hf['grown'])} station row group(s)"] if hf["grown"] else []))
        r["check"] = check_type(tn, t, base)
        if not r["check"]["pass"]:
            raise ValueError("check: " + "; ".join(r["check"]["fail"][:6]))
        t["note"] = t.get("note", "") + f" | S81-LEAF-GEN 12-03: {len(moves)} core(s) moved with every rider re-sited (leaf_resite.py)"
        r["result"] = "moved"
    except (ValueError, SystemExit) as e:
        t.clear()
        t.update(base)
        r["result"] = f"REFUSED {e}"
    return r


def apply_court(P, tn, rect, mv, root=None, anywhere=False, tries=8):
    """slots for the intruding lanes, applied; a slot whose re-site refuses is banned and the search repeats"""
    banned, r = {}, None
    for _ in range(tries):
        t = P["partition_types"][tn]
        sl, left = court_slots(t, rect, mv, banned=banned)
        tier = 1
        if left and anywhere:
            more, left = court_slots(t, rect, mv, banned=banned, anywhere=True)
            sl, tier = more, 2
        if left:
            return r or dict(type=tn, result=f"REFUSED no slot for {left} (tier {2 if anywhere else 1}; outline growth)")
        r = apply_moves(P, tn, sl, root)
        r["tier"] = tier
        if r["result"] == "moved":
            return r
        m = re.search(r"(g_ln\[\d+\]|ln_\d+_|g_ln_\d+_)", r["result"])
        if not m:
            return r
        k = int(re.search(r"\d+", m[1])[0])
        bad = next((n for n in sl if n.endswith("g_ln[%d].u_l" % k)), None)
        if bad is None:                                  # a lane that did not move: nothing to ban
            return r
        banned.setdefault(bad, []).append(sl[bad])
    return r


# ------------------------------------------------------------------------------------------------- open: minimal channel moves
# LEAF-REFUSED (12-08): leaf_refloor's keep-mode solution picks the smallest-area axis bias, not the smallest displacement, so a
# type with 1-3 short channels was given up to 18 core moves and then refused (lanes without station rows, banks without a spot,
# hops 408-416 um).  `open` moves only what the short channels need: for every short pair one of its two cores (or a cluster pushed
# with it) steps apart along that channel's axis; candidates are tried smallest first until one passes every rider re-site.
KEEP_GAP = 15.0                  # a channel of an unlisted pair is never squeezed below min(its gap now, KEEP_GAP)


def core_role(inst):
    """PD-LINT / plan instance name -> role: ln3, vn_a, ve_m, vs, ... (both u_lf.u_vs and u_bound.u_u_lf1_u_vs forms)"""
    m = re.search(r"g_ln[\[_](\d+)", inst)
    if m:
        return "ln" + m[1]
    s = re.sub(r"^.*?u_lf\d*[._]", "", inst)
    s = re.sub(r"^u_bound\.u_", "", s)
    return re.sub(r"^u_", "", s).replace(".u_", "_").replace("_u_", "_")


def role_targets(table, unit):
    """{(role, role): (target um, short)} from a PD-LINT leaf_channel_targets.json.  Only a SHORT pair (pin demand over the tracks)
    is opened; a listed pair that is not short only keeps what it has.  A unit with no rows takes the family maximum of the short
    pairs per role pair (lane roles as ln*)."""
    fam = lambda r: re.sub(r"^ln\d+$", "ln*", r)                              # noqa: E731
    own, famx = {}, {}
    for p in table.get("pairs", []):
        a, b = core_role(p["inst_a"]), core_role(p["inst_b"])
        t, short = float(p["target_um"]), bool(p.get("short"))
        if short:
            k = tuple(sorted((fam(a), fam(b))))
            famx[k] = (max(famx.get(k, (0.0, True))[0], t), True)
        if p["unit"] == unit:
            k = tuple(sorted((a, b)))
            o = own.get(k, (0.0, False))
            own[k] = (max(o[0], t), o[1] or short)
    return own if own else famx


def _lookup(tg, ra, rb):
    k = tuple(sorted((ra, rb)))
    return tg.get(k) or tg.get(tuple(sorted(re.sub(r"^ln\d+$", "ln*", r) for r in k)))


def _sep(a, b, ax):
    return max(b[ax] - a[ax + 2], a[ax] - b[ax + 2])


def _gap(a, b):
    return max(_sep(a, b, 0), _sep(a, b, 1))


def channel_floor(a, b, ra, rb, tg):
    """-> (gap this pair must have after the moves, gap now).  Short pairs: the pin-demand target; other listed pairs: never below
    min(now, target); unlisted pairs: never below min(now, KEEP_GAP)."""
    now = _gap(a, b)
    v = _lookup(tg, ra, rb)
    if v:
        return (v[0] if v[1] else min(now, v[0])), now
    return min(now, KEEP_GAP), now


def short_pairs(boxes, movable, tg):
    """facing pairs closer than their pin-demand target (short rows only) -> [(i, j, axis, target)]"""
    names = sorted(boxes)
    out = []
    for n, i in enumerate(names):
        for j in names[n + 1:]:
            if i not in movable and j not in movable:
                continue
            v = _lookup(tg, core_role(i), core_role(j))
            if not v or not v[1]:
                continue
            a, b = boxes[i], boxes[j]
            ax = 0 if _sep(a, b, 0) >= _sep(a, b, 1) else 1
            if _sep(a, b, 1 - ax) < 0 and 0 <= _sep(a, b, ax) < v[0] - 0.05:
                out.append((i, j, ax, v[0]))
    return out


def _lattice(v):
    return math.ceil(v / G - 1e-9) * G


def push(boxes, movable, outline, tg, start, avoid=(), edge=KEEP_GAP):
    """start = [(inst, axis, sign, distance)].  Move the cores and push every movable core whose channel with a moved one falls
    below its floor, in the same direction.  -> ({inst: (dx, dy)}, None) or (None, reason)."""
    W, Ht = outline
    cur = dict(boxes)
    todo = list(start)
    moved = {}
    for _ in range(400):
        if not todo:
            break
        n, ax, sg, d = todo.pop(0)
        if n not in movable:
            return None, f"{n} is fixed"
        d = _lattice(d)
        b = list(cur[n])
        b[ax] += sg * d
        b[ax + 2] += sg * d
        o0 = boxes[n]
        lo, hi = b[ax], b[ax + 2]
        size = (W, Ht)[ax]
        if lo < min(o0[ax], edge) - 1e-6 or hi > max(o0[ax + 2], size - edge) + 1e-6:
            return None, f"{n} leaves the outline"
        for r in avoid:                       # clock landing bands: never newly covered
            if hit(b, r) and not hit(cur[n], r):
                return None, f"{n} onto a reserved band"
        cur[n] = tuple(b)
        m = moved.setdefault(n, [0.0, 0.0])
        m[ax] = round(m[ax] + sg * d, 4)
        for o in sorted(cur):
            if o == n:
                continue
            floor, _ = channel_floor(boxes[n], boxes[o], core_role(n), core_role(o), tg)
            gap = _gap(cur[n], cur[o])
            if gap >= floor - 0.05 or gap >= _gap(cur_before(cur, n, ax, sg, d), cur[o]) - 1e-6:
                continue
            if _sep(cur[n], cur[o], 1 - ax) >= floor - 0.05:
                continue
            need = (cur[n][ax + 2] + floor - cur[o][ax]) if sg > 0 else (cur[o][ax + 2] + floor - cur[n][ax])
            if o not in movable:
                return None, f"pushes the fixed {o}"
            todo.append((o, ax, sg, need))
    if todo:
        return None, "push does not settle"
    return {k: tuple(v) for k, v in moved.items() if any(v)}, None


def cur_before(cur, n, ax, sg, d):
    b = list(cur[n])
    b[ax] -= sg * d
    b[ax + 2] -= sg * d
    return tuple(b)


def open_candidates(boxes, movable, outline, tg, avoid=(), pinned=(), limit=60):
    """every way of opening each short channel by stepping one of its two cores away (cluster pushes included), ranked by
    (lanes moved, cores moved, total um).  No short pair -> one empty candidate (legs only)."""
    movable = set(movable) - set(pinned)
    pairs = short_pairs(boxes, set(boxes), tg)
    if not pairs:
        return [{}], pairs
    options = []
    for i, j, ax, tgt in pairs:
        lo, hi = (i, j) if boxes[i][ax] < boxes[j][ax] else (j, i)
        options.append((lo, hi, ax, tgt))
    out, seen = [], set()
    for choice in range(3 ** len(options)) if len(options) <= 6 else range(0):
        state, moved, ok = dict(boxes), {}, True
        c = choice
        for lo, hi, ax, tgt in options:
            side = c % 3                                  # 0 upper steps away, 1 lower steps away, 2 half each
            c //= 3
            need = tgt - _sep(state[lo], state[hi], ax)
            if need <= 0.05:
                continue
            start = {0: [(hi, ax, 1, need)], 1: [(lo, ax, -1, need)], 2: [(hi, ax, 1, need / 2), (lo, ax, -1, need / 2)]}[side]
            mv, why = push(state, movable, outline, tg, start, avoid)
            if mv is None:
                ok = False
                break
            for n, (dx, dy) in mv.items():
                a = state[n]
                state[n] = (a[0] + dx, a[1] + dy, a[2] + dx, a[3] + dy)
                m = moved.setdefault(n, [0.0, 0.0])
                m[0] = round(m[0] + dx, 4)
                m[1] = round(m[1] + dy, 4)
        if not ok or short_pairs(state, set(state), tg):
            continue
        mv = {n: tuple(v) for n, v in moved.items() if any(v)}
        k = tuple(sorted(mv.items()))
        if k not in seen:
            seen.add(k)
            out.append(mv)
    out.sort(key=lambda m: (sum(core_role(n).startswith("ln") for n in m), len(m), sum(abs(x) + abs(y) for x, y in m.values())))
    return out[:limit], pairs


def apply_open(P, tn, table, root=None, add_stage=None, limit=60, log=None):
    """open the short channels of one type with the smallest accepted move set"""
    t = P["partition_types"][tn]
    boxes = {k: tuple(v) for k, v in corebox(t).items()}
    hc = {h["inst"]: h for h in t["hard_cores"]}
    tg = role_targets(table, tn)
    lg = lane_groups(t)
    bare = {n for n in lanes_of(t) if not all((c, n) in lg for c in ("hi", "ho"))} if not CLONEROWS() else set()
    cands, pairs = open_candidates(boxes, set(hc), t["outline_um"], tg, H.band_rects(t), bare, limit)
    tried, r = [], None
    for wide in (0.0, 400.0):                            # second round only when every candidate refused with the normal search
        globals()["ADD_REACH"] = wide
        for k, mv in enumerate(cands):
            t = P["partition_types"][tn]
            hc = {h["inst"]: h for h in t["hard_cores"]}
            moves = {n: (round(hc[n]["origin_um"][0] + d[0], 4), round(hc[n]["origin_um"][1] + d[1], 4)) for n, d in mv.items()}
            if not moves:                                # legs only: a zero move of one non-lane core re-seats every over-reach row
                n = next(h["inst"] for h in t["hard_cores"] if not H.LN.search(h["inst"]))
                moves = {n: tuple(hc[n]["origin_um"])}
            r = apply_moves(P, tn, moves, root, add_stage=add_stage)
            tried.append(dict(moves={n: list(d) for n, d in mv.items()}, wide_um=wide, result=r["result"]))
            if log:
                log(f"candidate {k}/{len(cands)} cores {len(mv)} wide {wide:g}: {r['result'][:200]}")
            if r["result"] == "moved":
                r["wide_um"] = wide
                break
        if r is not None and r["result"] == "moved":
            break
    globals()["ADD_REACH"] = 0.0
    if r is None or r["result"] != "moved":
        r = dict(type=tn, result="REFUSED " + (tried[-1]["result"][8:] if tried else "no candidate opens every short channel inside the outline"))
    r.update(type=tn, short_pairs=[[i, j, "xy"[ax], tgt] for i, j, ax, tgt in pairs], candidates=len(cands), tried=tried)
    return r


# ------------------------------------------------------------------------------------------------- explicit floorplan
# REDESIGN-LEAF (12-03): `place` = a drawn core floorplan (explicit lower-left, orient) applied to one leaf type, every
# rider re-sited with it.  Unlike `move` the cores may change orientation, so a rider is carried by the core's rigid
# transform (mirror included), station rows are re-routed between their transformed pins with the SAME stage count, and
# every link over reach is REPORTED with the stage count that would pass (0 cycles are never added here).
TRACK_OFF = {"R0": [0.108, 0.012], "MY": [0.132, 0.012], "MX": [0.108, 0.012], "R180": [0.132, 0.012]}   # per orientation; gen's macro_grid_snap re-checks
VP = "u_lf.u_vp."
LINK_PAT = dict(sw=("u_vs.sw_d",), swr=("u_vsw.o_f", "u_vs.sw_ri"), y=("u_vn.u_b.y", "u_vn.u_b.y_v", "u_vn.u_b.y_i"), vni=("u_vn.u_b.n_pre",))


def layout_insts(t, L):
    """{inst: (x, y, orient)} of a drawn layout {cores: {name: {kind, x, y, w, h, orient}}}; lane slots are assigned to
    lanes by the Hungarian least total centre move.  Refuses a size mismatch or a core without a slot."""
    hc = {h["inst"]: h for h in t["hard_cores"]}
    fixed = dict(vn_a="u_lf.u_vn.u_a", vn_b="u_lf.u_vn.u_b", ve_m="u_lf.u_ve.u_m", ve_s="u_lf.u_ve.u_s", vsw="u_lf.u_vsw",
                 vs="u_lf.u_vs", vq="u_lf.u_vq", rxsf="u_lf.u_rxsf", rxsb="u_lf.u_rxsb", b0=VP + "u_b0", b1=VP + "u_b1")
    slots = {n: c for n, c in L["cores"].items() if c["kind"] == "lane"}
    lanes = sorted(lanes_of(t), key=lambda n: int(re.search(r"g_ln\[(\d+)\]", n)[1]))
    if len(slots) != len(lanes) or set(fixed.values()) | set(lanes) != set(hc) or set(L["cores"]) != set(fixed) | set(slots):
        raise ValueError("layout and type do not name the same cores")
    names = sorted(slots, key=lambda n: int(n[2:]))

    def centre_move(i, n):
        h, c = hc[i], slots[n]
        return abs(h["origin_um"][0] - c["x"]) + abs(h["origin_um"][1] - c["y"])
    a = LR.hungarian([[centre_move(i, n) for n in names] for i in lanes])
    pick = {lanes[k]: names[a[k]] for k in range(len(lanes))}
    pick.update({v: k for k, v in fixed.items()})
    out = {}
    for inst, n in pick.items():
        c, h = L["cores"][n], hc[inst]
        if abs(c["w"] - h["outline_um"][0]) > 1e-3 or abs(c["h"] - h["outline_um"][1]) > 1e-3:
            raise ValueError(f"{inst}: layout size {c['w']}x{c['h']} != plan {h['outline_um']}")
        out[inst] = (c["x"], c["y"], c["orient"], n)
    return out


def xform(old, new):
    """point map of a core's rigid move old record -> new record (placed box = origin + track_offset; MX / MY mirrors)"""
    w, h = old["outline_um"]
    a = [old["origin_um"][i] + old.get("track_offset_um", [0, 0])[i] for i in (0, 1)]
    b = [new["origin_um"][i] + new.get("track_offset_um", [0, 0])[i] for i in (0, 1)]
    o0, o1 = old.get("orient", "R0"), new.get("orient", "R0")
    fx = (o0 in ("MY", "R180")) != (o1 in ("MY", "R180"))
    fy = (o0 in ("MX", "R180")) != (o1 in ("MX", "R180"))

    def f(p):
        x, y = p[0] - a[0], p[1] - a[1]
        return [round(b[0] + (w - x if fx else x), 4), round(b[1] + (h - y if fy else y), 4)] + list(p[2:])
    return f


def core_of(s, insts):
    s = str(s).removeprefix("core:")
    return next((i for i in sorted(insts, key=len, reverse=True) if s == i or s.startswith(i + ".")), None)


def free_site(t, B, p, n, rad=40):
    """nearest 4.32-grid point to p clear of the cores where an n-flop bank seats"""
    W, Ht = t["outline_um"]
    for r in range(rad):
        for s in sorted([(p[0] + dx * G, p[1] + dy * G) for dx in range(-r, r + 1) for dy in {-(r - abs(dx)), r - abs(dx)}], key=lambda s: md(s, p)):
            if LR.EDGE <= s[0] <= W - LR.EDGE and LR.EDGE <= s[1] <= Ht - LR.EDGE and H.clear(s, B) >= 4.32 and H.seat_bank(s, n, B, t["outline_um"])["ok"]:
                return [round(s[0], 3), round(s[1], 3)]
    return None


def need_stages(L):
    return max(1, int(math.ceil(L / HOP - 1e-9)) - 1)


def row_name(e):
    return f"{str(e.get('launch', e.get('conn'))).removeprefix('core:')} -> {str(e.get('capture'))[:40]}"


def route_row(t, RT, B, a, b, D, n):
    """D clean sites at equal arc on the shortest free path a -> b.  -> (sites, path length) or (None, length)"""
    pts = RT.path(a, b)
    if pts is None:
        return None, None
    Lp = LR.plen(pts)
    sites = [free_site(t, B, LR.at(pts, Lp * (j + 1) / (D + 1)), n) for j in range(D)]
    return (None if any(s is None for s in sites) else sites), Lp


def place_stations(t, base, X, court, face_pins):
    """station rows between their transformed ends.  X: {inst: point map}.  -> (rows report, refusals)"""
    insts = [h["inst"] for h in t["hard_cores"]]
    B = H.boxes(t)
    rep, ref = [], []
    face = []
    for e in t.get("internal_stations") or []:
        if str(e.get("conn", "")).startswith("bus:"):
            face.append(e)
            continue
        a, b = core_of(e.get("launch"), insts), core_of(e.get("capture"), insts)
        if a is None or b is None:
            ref.append(f"station row without two core ends: {row_name(e)}")
            continue
        e["from_um"], e["to_um"] = X[a](e["from_um"]), X[b](e["to_um"])
    RT = LR.Router(t)
    for inst in sorted(lanes_of(t)):
        for (c, i), es in sorted(lane_groups(t).items()):
            if i != inst:
                continue
        r, why = resite_lane_rows(t, {inst})
        rep += r
        if why:
            L = max((x["path_um"] for x in r), default=0.0)
            ref.append(f"{inst}: {why}; path {L:.0f} um needs {need_stages(L)} stages")
    lane_ids = {id(e) for es in lane_groups(t).values() for e in es}
    for e in t.get("internal_stations") or []:
        if id(e) in lane_ids or str(e.get("conn", "")).startswith("bus:") or not e.get("regs_um"):
            continue
        D = len(e["regs_um"])
        sites, Lp = route_row(t, RT, B, e["from_um"], e["to_um"], D, e.get("bits", 1) + 1)
        if sites is None:
            ref.append(f"no free path / bank site for {row_name(e)} ({e.get('bits')} b, {D} stages, path {Lp})")
            continue
        e["regs_um"] = sites
        w = max(LR._hops(e))
        rep.append(dict(cls="link", row=row_name(e), bits=e.get("bits"), stages=D, path_um=round(Lp, 1), worst_hop_um=round(w, 1)))
        if w > HOP + 1e-6:
            ref.append(f"hop {w:.0f} um > {HOP:g} on {row_name(e)} with {D} stages; path {Lp:.0f} um needs {need_stages(Lp)} stages")
        e["note"] = (e.get("note") or "") + " | REDESIGN-LEAF re-routed for the drawn core floorplan"
    # face-bus rows with per-bit / per-stage exact seats
    occ = Occ()
    for b_ in (t.get("clock") or {}).get("soft_reg_banks") or []:
        pass
    hard = hard_rects(t)
    for e, eo in [(e, eo) for e, eo in zip(t["internal_stations"], base["internal_stations"]) if str(e.get("conn", "")).startswith("bus:")]:
        name = e["conn"][4:]
        bs, cell = e["bit_sites_um"], e["bit_site_cell_um"]
        D, N = len(bs), e["bits"]
        old = eo["bit_sites_um"]
        spread = max(p[0] for p in old[0]) - min(p[0] for p in old[0])
        if spread < 40.0:                      # one compact block per stage (leafdn): face -> consumer centre
            end = [round(court[0], 3), round(court[1], 3)]
            pts = RT.path(e["from_um"], end)
            Lp = LR.plen(pts)
            e["to_um"] = end
            for j in range(D):
                p = LR.at(pts, Lp * (j + 1) / (D + 1))
                cx, cy = (sum(q[k] for q in old[j]) / N for k in (0, 1))
                d = legalise(t, old[j], cell, (p[0] - cx, p[1] - cy), hard, occ, reach=160.0)
                if d is None:
                    ref.append(f"no legal block for {name} stage {j} near {p}")
                    continue
                bs[j] = shift_sites(old[j], *d)
                e["regs_um"][j] = [round(eo["regs_um"][j][0] + d[0], 4), round(eo["regs_um"][j][1] + d[1], 4)]
                for c_ in cells(bs[j], cell):
                    occ.add(c_)
            w = max(LR._hops(e))
            rep.append(dict(cls="face-block", row=name, bits=N, stages=D, path_um=round(Lp, 1), worst_hop_um=round(w, 1), end=end))
        else:                                  # per-bit seats (leafup): the source pin of a bit = 2*s0 - s1, carried by its core
            cache, worst, lost, owners, dmax = {}, 0.0, 0, {}, 0.0
            soft, A, carried = [], anchors_of(base), {}
            order = sorted(range(D), key=lambda j: j)
            ends = []
            for i in range(N):
                c = (2 * old[0][i][0] - old[1][i][0], 2 * old[0][i][1] - old[1][i][1])
                own = min((max(bx[1] - c[0], 0, c[0] - bx[3]) + max(bx[2] - c[1], 0, c[1] - bx[4]), bx[0]) for bx in H.boxes(base))
                if own[0] > 40.0:                  # soft-logic source: carried like any unplaced soft point (hop still checked)
                    c1 = list(carry(c, base, t, X, A, carried))
                    soft.append(dict(bit=i, was=[round(v, 3) for v in c], now=c1))
                else:
                    c1 = X[own[1]](list(c)) if own[1] in X else list(c)
                    owners[own[1]] = owners.get(own[1], 0) + 1
                ends.append(c1)
                f = face_pins[(name, i)]
                key = (round(c1[0] / 30), round(c1[1] / 30))
                if key not in cache:
                    cache[key] = RT.path(c1, list(f))
                pts = cache[key]
                pts = [list(c1)] + pts[1:-1] + [list(f)] if pts else [list(c1), list(f)]
                Lp = LR.plen(pts)
                dmax = max(dmax, Lp)
                chain = [list(f)]
                for j in range(D):
                    p = LR.at(pts, Lp * (j + 1) / (D + 1))
                    d = legalise(t, [list(p)], cell, (0.0, 0.0), hard, occ, reach=160.0)
                    if d is None:
                        lost += 1
                        continue
                    bs[j][i] = [round(p[0] + d[0], 4), round(p[1] + d[1], 4)]
                    for c_ in cells([bs[j][i]], cell):
                        occ.add(c_)
                    chain.insert(1, bs[j][i])
                chain.append(c1)
                worst = max(worst, max(md(p, q) for p, q in zip(chain, chain[1:])))
            if lost:
                ref.append(f"{name}: {lost} bit seats without a legal spot")
            e["regs_um"] = []
            for j in range(D):                 # representative chain of the row = per-stage mean seat (the mean end below)
                m_ = [round(sum(p[k] for p in bs[j]) / N, 3) for k in (0, 1)]
                e["regs_um"].append(m_ if H.clear(m_, H.boxes(t)) > 0 else free_site(t, H.boxes(t), m_, 1, rad=80))
            e["to_um"] = [round(sum(p[k] for p in ends) / N, 3) for k in (0, 1)]
            rep.append(dict(cls="face-per-bit", row=name, bits=N, stages=D, path_um=round(dmax, 1), worst_hop_um=round(worst, 1), source_cores=owners, soft_sourced=soft))
            if worst > HOP + 1e-6:
                ref.append(f"hop {worst:.0f} um > {HOP:g} on {name} per-bit seats with {D} stages; longest path {dmax:.0f} um needs {need_stages(dmax)} stages")
        e["note"] = (e.get("note") or "") + " | REDESIGN-LEAF face seats re-sited for the drawn core floorplan"
    return rep, ref, occ


def sink_key(inst):
    return "u_u_lf0_" + re.sub(r"[.\[\]]+", "_", inst.removeprefix("u_lf.")).strip("_")


def relax_sites(sites, todo, _near, peers, free, outline, reach=260.0, step=G):
    """each site of `todo` -> the clear grid point (within `reach`) with the least worst Manhattan leg to peers(name),
    ties by the least move; taken only when it improves.  -> number of sites moved"""
    n = 0
    W, Ht = outline
    for k in todo:
        P_ = [p for p in peers(k) if p]
        if not P_:
            continue
        x0, y0 = sites[k][0], sites[k][1]
        cur = max(md((x0, y0), p) for p in P_)
        best = (cur, 0.0, None)
        r = int(reach / step)
        for i in range(-r, r + 1):
            for j in range(-(r - abs(i)), r - abs(i) + 1):
                q = (x0 + i * step, y0 + j * step)
                if not (LR.EDGE <= q[0] <= W - LR.EDGE and LR.EDGE <= q[1] <= Ht - LR.EDGE):
                    continue
                w = max(md(q, p) for p in P_)
                key = (max(w, HOP - 20.0), md(q, (x0, y0)))
                if key < (best[0], best[1]) and w < cur - 1e-6 and free(q):
                    best = (key[0], key[1], q)
        if best[2]:
            sites[k] = [round(best[2][0], 3), round(best[2][1], 3)] + list(sites[k][2:])
            n += 1
    return n


def reset_chains(rs):
    """stage names of the two declared reset chains found in relay_sites.  lpad leafdn[594]: `common` stages (one flop),
    then `branch` stages with one clone per tail rs<n>.  u_vp reset input: `stem` stages, then the `clones` of the last."""
    num = lambda k: int(re.search(r"_0_(\d+)\.q", k)[1])
    nat = lambda k: int(k.rsplit("__rs", 1)[1])
    lp = [k for k in rs if k.startswith("u_y_xd_lpad_leafdn_i0_d_0_")]
    branch = sorted({k.split("__")[0] for k in lp if "__rs" in k}, key=num)
    common = sorted((k for k in lp if "__rs" not in k and k not in branch), key=num)
    tails = ["rs%d" % i for i in sorted({nat(k) for k in lp if "__rs" in k})]
    vr = [k for k in rs if k.startswith("u_y_xd_u_lf0_u_vp_u_rr_rst_n_in_")]
    stem = sorted((k for k in vr if "__rs" not in k), key=num)
    clones = sorted((k for k in vr if "__rs" in k), key=nat)
    return common, branch, tails, stem, clones


def place_relays(t, base, X, court, face_pins):
    """relay_sites (core reset relays, lane reset tree, the leafdn[594] landing reset tree) re-seated on the new geometry.
    No netlist row changes: relay_split / relay_depth stay.  -> (report, legs over reach)"""
    rs, rs0 = t.get("relay_sites") or {}, base.get("relay_sites") or {}
    if not rs:
        return {}, []
    insts = [h["inst"] for h in t["hard_cores"]]
    cname = {sink_key(i): i for i in insts}
    lane = {int(re.search(r"g_ln\[(\d+)\]", i)[1]): i for i in insts if H.LN.search(i)}
    split, union = {}, set()
    for row in t.get("relay_split") or []:
        split[row["flop"]] = [x for c in row["clones"] for x in c["sinks"]]
        union.add(row["flop"])
        for c in row["clones"]:
            split[c["name"]] = c["sinks"]
    st0, st1 = lane_groups(base), lane_groups(t)

    def stage_mean(g, inst, c, j):
        es = [e for e in g.get((c, inst), []) if len(e["regs_um"]) > j]
        return es and [sum(e["regs_um"][j][k] for e in es) / len(es) for k in (0, 1)]

    def link_stage(typ, j, T):
        pat = LINK_PAT[typ]
        for e in T["internal_stations"]:
            L = str(e.get("launch", ""))
            if L.endswith(pat) and len(e.get("regs_um") or []) > j:
                return list(e["regs_um"][j])

    def static(s):
        """(old, new) of a sink with a plan position that is not itself a relay"""
        if s in cname:
            i = cname[s]
            h0 = next(h for h in base["hard_cores"] if h["inst"] == i)
            c = [h0["origin_um"][k] + h0["outline_um"][k] / 2 for k in (0, 1)]
            return c, X[i](c)
        m = re.match(r"g_u_lf0_u_vp_g_ln_(\d+)_u_cst_(h[io])_gd_s_(\d+)_u", s)
        if m:
            a, b = stage_mean(st0, lane[int(m[1])], m[2], int(m[3])), stage_mean(st1, lane[int(m[1])], m[2], int(m[3]))
            return (a, b) if a and b else None
        m = re.match(r"g_u_lf0_u_cst_(sw|swr|y|vni)_gd_s_(\d+)_u", s)
        if m:
            a, b = link_stage(m[1], int(m[2]), base), link_stage(m[1], int(m[2]), t)
            return (a, b) if a and b else None
        return None

    done = {}
    old_c = [0.0, 0.0]
    softs = [v for k, v in rs0.items() if re.match(r"u_u_lf0_u_vp_u_rr\.(rst_n|relay_q\[0\])\[[0-3]\]$", k)]
    if softs:
        old_c = [sum(v[k] for v in softs) / len(softs) for k in (0, 1)]

    def anchor(p):
        d = min((max(bx[1] - p[0], 0, p[0] - bx[3]) + max(bx[2] - p[1], 0, p[1] - bx[4]), bx[0]) for bx in H.boxes(base))
        return X[d[1]](list(p)) if d[1] in X else list(p)

    def solve(k, stack=()):
        if k in done:
            return done[k]
        p = rs0[k]
        m = re.match(r"u_(u_lf0_u\w*?crr\w*)/q", k)
        q = None
        if m:                                      # a core reset relay stands at its core's reset pin
            nm = m[1].replace("_crr", "")
            core = cname.get("u_" + nm) or next((i for key, i in cname.items() if key == "u_" + nm), None)
            if core:
                q = X[core](list(p))
        m = re.match(r"u_u_lf0_u_vp_u_rr\.(?:rst_n|relay_q\[0\])\[(\d+)\]$", k)
        if q is None and m:
            j = int(m[1])
            if j >= 4 and (j - 4) in lane:          # relay j serves lane j - 4 (relay_split rows 6/16/17/18 -> lanes 2/12/13/14)
                q = X[lane[j - 4]](list(p))
            else:                                   # 0..3 serve vp soft logic (driver, writer, SRAM): the court, same offsets
                q = [court[0] + 0.5 * (p[0] - old_c[0]), court[1] + 0.5 * (p[1] - old_c[1])]
        if q is None:
            dv = []
            for s in split.get(k, []):
                if s in rs0 and s != k and s not in stack:
                    n = solve(s, stack + (k,))
                    dv.append((n[0] - rs0[s][0], n[1] - rs0[s][1]))
                else:
                    r = static(s)
                    if r:
                        dv.append((r[1][0] - r[0][0], r[1][1] - r[0][1]))
            if dv:
                q = [p[0] + sum(d[0] for d in dv) / len(dv), p[1] + sum(d[1] for d in dv) / len(dv)]
            else:
                q = anchor(p)
        W, Ht = t["outline_um"]
        done[k] = [round(min(max(q[0], LR.EDGE), W - LR.EDGE), 3), round(min(max(q[1], LR.EDGE), Ht - LR.EDGE), 3)] + list(p[2:])
        return done[k]

    def isentry(k):
        return k.startswith("u_y_xd_") or k.startswith("u_lpad_leafdn_i0.r[0]")
    for k in rs0:
        if not isentry(k):
            solve(k)
    # lpad leafdn[594] tree: common y_xd_0..2 from the pin, then per branch y_xd_3 -> y_xd_4 -> r -> q at equal arc
    RT = LR.Router(t)

    def spread(a, b, n):
        pts = RT.path(a, b) or [list(a), list(b)]
        L = LR.plen(pts)
        return [list(LR.at(pts, L * (j + 1) / (n + 1))) for j in range(n)]
    common, branch, tails, stem, clones = reset_chains(rs0)
    heads = [k for k in done if re.match(r"u_lpad_leafdn_i0\.q\[594\]__rs\d+$", k)]
    if heads:
        pin = list(face_pins[("leafdn_i0", 594)])
        cen = [sum(done[k][i] for k in heads) / len(heads) for i in (0, 1)]
        com = spread(pin, cen, 2 * len(common))[:len(common)]
        for key, v in zip(common, com):
            done[key] = v
        br = []
        for n in tails:
            sp = spread(com[-1], done[f"u_lpad_leafdn_i0.q[594]__{n}"][:2], len(branch) + 1)
            for key, v in zip([f"{x}__{n}" for x in branch] + [f"u_lpad_leafdn_i0.r[0][594]__{n}"], sp):
                done[key] = v
            br.append(sp)
        for j, key in enumerate(branch):
            if key in rs0:
                done[key] = [sum(sp[j][i] for sp in br) / len(br) for i in (0, 1)]
    if stem:
        src = done.get("u_lpad_leafdn_i0.q[594]__rs4") or anchor(rs0[stem[0]])
        ends = [done.get("u_u_lf0_u_vp_u_rr.sync_q[0]__" + c.rsplit("__", 1)[1]) for c in clones]
        ends = [e for e in ends if e] or [done.get("u_u_lf0_u_vp_u_rr.sync_q[0]") or anchor(rs0[stem[-1]])]
        dst = [sum(e[i] for e in ends) / len(ends) for i in (0, 1)]
        for k, v in zip(stem, spread(src[:2], dst, len(stem) + (1 if clones else 0))):
            done[k] = v
        for c in clones:
            e = done.get("u_u_lf0_u_vp_u_rr.sync_q[0]__" + c.rsplit("__", 1)[1]) or dst
            done[c] = spread(done[stem[-1]][:2], e[:2], 1)[0]
    for k in rs0:
        if k not in done:
            done[k] = anchor(rs0[k])
    B = H.boxes(t)
    for k, v in done.items():
        if H.clear(v, B) < 4.32:
            q = free_site(t, B, v, 2, rad=60)
            if q is None:
                raise ValueError(f"relay site {k}: no clear point near {v}")
            v = q + list(v[2:])
        rs[k] = [round(v[0], 3), round(v[1], 3)] + list(v[2:])

    def where(n, sites, T):
        if n in sites:
            return sites[n]
        if n == "pin leafdn[594]":
            return face_pins[("leafdn_i0", 594)]
        r = static(n)
        return r and (r[0] if T is base else r[1])

    def legs(sites, T):
        out = {}
        for k, ss in split.items():
            if k not in sites or k in union:
                continue
            for s in ss:
                if s in sites:
                    out[(k, s)] = md(sites[k], sites[s])
                else:
                    r = static(s)
                    if r:
                        out[(k, s)] = md(sites[k], r[0] if T is base else r[1])
        common, branch, tails, stem, clones = reset_chains(rs0)
        for n in tails:
            ch = common + [f"{x}__{n}" for x in branch] + [f"u_lpad_leafdn_i0.r[0][594]__{n}", f"u_lpad_leafdn_i0.q[594]__{n}"]
            if all(c in sites for c in ch):
                out[("pin leafdn[594]", ch[0])] = md(face_pins[("leafdn_i0", 594)], sites[ch[0]])
                for a, b in zip(ch, ch[1:]):
                    out[(a, b)] = md(sites[a], sites[b])
        for a, b in list(zip(stem, stem[1:])) + [(stem[-1], c) for c in clones if stem]:
            if a in sites and b in sites:
                out[(a, b)] = md(sites[a], sites[b])
        return out
    # a core reset relay stands at its pin; every other relay on an over-reach leg moves to the min-max point of its legs
    fixed = lambda k: bool(re.match(r"u_u_lf0_u\w*?crr\w*/q$", k)) or k not in rs
    def free(q):
        return H.clear(q, B) >= 4.32
    for _ in range(6):
        cur = legs(rs, t)
        inc = {}
        for (a_, b_), v in cur.items():
            inc.setdefault(a_, []).append(b_)
            inc.setdefault(b_, []).append(a_)
        todo = sorted({n for k, v in cur.items() if v > HOP for n in k if not fixed(n)})
        changed = relax_sites(rs, todo, {n: [p for p in (where(m, rs, t) for m in inc[n]) if p] for n in todo},
                              lambda n: [where(m, rs, t) for m in inc[n]], free, t["outline_um"])
        if not changed:
            break
    a, b = legs(rs0, base), legs(rs, t)
    over = sorted(([k[0], k[1], round(v, 1)] for k, v in b.items() if v > HOP), key=lambda r: -r[2])
    return dict(sites=len(rs), legs=len(b), max_leg_um=[round(max(a.values(), default=0), 1), round(max(b.values(), default=0), 1)],
                legs_over_405=[sum(v > HOP for v in a.values()), len(over)]), over


def anchors_of(base):
    """(distance-to-point, point map key) anchors of the base type: core boxes and station registers"""
    st = []
    for i, e in enumerate(base.get("internal_stations") or []):
        for j, r in enumerate(e.get("regs_um") or []):
            st.append((r[0], r[1], i, j))
    return H.boxes(base), st


def carry(p, base, t, X, A, cache):
    """new position of a point of unplaced soft logic: carried by its nearest anchor (core box -> the core's rigid map,
    station register -> that register's displacement); an estimate until a placed dump of the new floorplan exists"""
    B, st = A
    dc = min((max(bx[1] - p[0], 0, p[0] - bx[3]) + max(bx[2] - p[1], 0, p[1] - bx[4]), bx[0]) for bx in B)
    ds = min((abs(p[0] - x) + abs(p[1] - y), i, j) for x, y, i, j in st) if st else (1e9, 0, 0)
    if dc[0] <= ds[0] and dc[1] in X:
        q = X[dc[1]]([p[0], p[1]])
    else:
        e, eo = t["internal_stations"][ds[1]], base["internal_stations"][ds[1]]
        q = [p[0] + e["regs_um"][ds[2]][0] - eo["regs_um"][ds[2]][0], p[1] + e["regs_um"][ds[2]][1] - eo["regs_um"][ds[2]][1]]
    key = (round(q[0]), round(q[1]))
    if key not in cache:
        W, Ht = t["outline_um"]
        q = [min(max(q[0], LR.EDGE), W - LR.EDGE), min(max(q[1], LR.EDGE), Ht - LR.EDGE)]
        if H.clear(q, H.boxes(t)) < 2.16:
            q = free_site(t, H.boxes(t), q, 1, rad=80) or q
        cache[key] = [round(q[0], 3), round(q[1], 3)]
    return cache[key]


def place_sinks(tn, t, base, X, plan_path, bins_out):
    """clock sink inventory (sink points + the native sink bins) carried to the new floorplan, bins recomposed with the new
    plan rows (sink_bins_compose)"""
    A, cache, rep = anchors_of(base), {}, {}
    ck = t.get("clock") or {}
    for key in ("sink_sites_um", "reach_fix_sinks"):
        for r in ck.get(key) or []:
            r[0], r[1] = carry(r, base, t, X, A, cache)
        rep[key] = len(ck.get(key) or [])
    if ck.get("sink_bins_file"):
        import taps as TP, sink_bins_compose as SC
        src = TP.input_path(ck["sink_bins_file"], Path(plan_path).resolve().parent)
        doc = json.loads(Path(src).read_text())
        nat = doc.get("native_bins_file")
        if not nat:
            raise ValueError("sink bins have no native base to carry")
        nd = json.loads(Path(TP.input_path(nat, Path(plan_path).resolve().parent)).read_text())
        b = nd["bin_um"]
        acc = {}
        for x, y, n in nd["bins"]:
            k = SC.snap(*carry((x, y), base, t, X, A, cache), b)
            acc[k] = acc.get(k, 0) + n
        nd["bins"] = [[k[0], k[1], v] for k, v in sorted(acc.items())]
        nd["source"] = f"REDESIGN-LEAF estimate: {nat} carried to the drawn floorplan by nearest core / station anchor; NOT a placed dump"
        bins_out = Path(bins_out).resolve()
        bins_out.mkdir(parents=True, exist_ok=True)
        natp = bins_out / f"{tn}__native_carried.json"
        natp.write_text(json.dumps(nd))
        rep.update(native_regs=sum(v[2] for v in nd["bins"]), native_bins=str(natp), composed_from=nat)
    return rep


def apply_layout(P, tn, layout, plan_path, root=None, bins_out=None):
    t = P["partition_types"][tn]
    base = copy.deepcopy(t)
    new = layout_insts(t, layout)
    r = dict(type=tn, layout=layout.get("name"), lanes={n: v[3] for n, v in sorted(new.items()) if H.LN.search(n)}, refusals=[])
    if any(abs(t["outline_um"][i] - layout["outline_um"][i]) > 1e-3 for i in (0, 1)):
        raise ValueError(f"outline {t['outline_um']} != layout {layout['outline_um']}")
    if t.get("ft_slots"):
        raise ValueError("place: a type with feed-throughs is not handled")
    X, moves = {}, {}
    for h in t["hard_cores"]:
        x, y, o, _ = new[h["inst"]]
        h0 = copy.deepcopy(h)
        if o != h.get("orient", "R0"):
            h["orient"] = o
            h["track_offset_um"] = list(TRACK_OFF[o])
        h["origin_um"] = [round(x, 4), round(y, 4)]
        X[h["inst"]] = xform(h0, h)
        moves[h["inst"]] = [h0["origin_um"], h0.get("orient", "R0"), h["origin_um"], o]
    r["moves"] = moves
    B = H.boxes(t)
    ov = [(a, b) for i, (a, *ra) in enumerate(B) for b, *rb in B[i + 1:] if hit(ra, rb, -0.001)]
    if ov:
        raise ValueError(f"core overlap: {ov[:3]}")
    insts = set(moves)

    def walk(o):
        if isinstance(o, dict):
            inst = o.get("inst") if o.get("inst") in insts else next((k for k in insts if str(o.get("name", "")).startswith(k + ".")), None)
            if inst:
                for k in ("xy", "pin_um", "tap_um"):
                    if isinstance(o.get(k), list) and len(o[k]) >= 2 and all(isinstance(v, (int, float)) for v in o[k][:2]):
                        o[k] = X[inst](o[k])
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(t.get("clock") or {})
    import gen_phys, reach_fix as RF
    RF.set_repo(root)
    raw, _ = RF.load_raw(str(plan_path))
    face_pins = {(n, b): (x, y) for n, b, _, x, y, f in gen_phys.type_pins(RF.plan_obj(raw, str(plan_path)), tn)}
    c = layout["court"]
    court = ((c[0] + c[1]) / 2, (c[2] + c[3]) / 2)
    r["stations"], ref, focc = place_stations(t, base, X, court, face_pins)
    r["refusals"] += ref
    aim = layout.get("aim") or {}              # {soft bank id of a 1-flop core link: pin-level midpoint}
    for bid, xy in aim.items():
        m = re.match(r"g_u_lf0_u_cst_(sw|swr|y|vni)_gd_s_(\d+)_u$", bid)
        for e in t["internal_stations"]:
            L_ = str(e.get("launch", ""))
            if m and e.get("regs_um") and L_.endswith(LINK_PAT[m[1]]):
                e["regs_um"][int(m[2])] = list(xy)
                e["note"] = (e.get("note") or "") + " | REDESIGN-LEAF station at the pin-level midpoint"
                w_ = max(LR._hops(e))
                r["stations"].append(dict(cls="aimed", row=row_name(e), bank=bid, site=list(xy), worst_hop_um=round(w_, 1)))
                if w_ > HOP + 1e-6:
                    r["refusals"].append(f"hop {w_:.0f} um > {HOP:g} on {row_name(e)} after the pin-level aim")
    r["relays"], r["relay_legs_over"] = place_relays(t, base, X, court, face_pins)
    r["seated"] = len(LR.seat(t))
    # station-following soft banks that are not lane banks
    targets = {}
    for b in (t.get("clock") or {}).get("soft_reg_banks") or []:
        m = re.match(r"g_u_lf0_u_cst_(sw|swr|y|vni)_gd_s_(\d+)_u$", b["id"])
        if b["id"] in aim:
            cur = centroid(b)
            targets[b["id"]] = (aim[b["id"]][0] - cur[0], aim[b["id"]][1] - cur[1])
        elif m:
            for e, eo in zip(t["internal_stations"], base["internal_stations"]):
                if str(e.get("launch", "")).endswith(LINK_PAT[m[1]]) and e.get("regs_um"):
                    j = int(m[2])
                    cur = centroid(b)
                    off = (cur[0] - eo["regs_um"][j][0], cur[1] - eo["regs_um"][j][1])
                    if abs(off[0]) + abs(off[1]) > DRIFT:
                        off = (0.0, 0.0)
                    targets[b["id"]] = (e["regs_um"][j][0] + off[0] - cur[0], e["regs_um"][j][1] + off[1] - cur[1])
                    break
    old = {n: lbox_of(h) for n, h in ((h["inst"], h) for h in base["hard_cores"])}
    r["banks"], why = resite_banks(t, base, {n: (old[n], (t_o[0] - old[n][0], t_o[1] - old[n][1])) for n, t_o in ((h["inst"], h["origin_um"]) for h in t["hard_cores"])},
                                   targets=targets, occ_extra=[c_ for e in t["internal_stations"] if e.get("bit_sites_um") for row in e["bit_sites_um"] for c_ in cells(row, e["bit_site_cell_um"])])
    if why:
        r["refusals"].append(why)
    r["sinks_seated"] = seat_sinks(t, [corebox(t)[n] for n in moves])
    r["core_taps"] = len(H.retap_lanes(t, insts, root=root, budgets=P.get("budgets")))
    try:
        r["added_taps_moved"] = H.clear_added_taps(t, only=insts, budgets=P.get("budgets"))
    except SystemExit as e:
        r["refusals"].append(str(e))
    if bins_out:
        r["sinks"] = place_sinks(tn, t, base, X, plan_path, bins_out)
    t["note"] = t.get("note", "") + f" | REDESIGN-LEAF 12-03: drawn core floorplan {layout.get('name')} applied (leaf_resite.py place)"
    return r


# ------------------------------------------------------------------------------------------------- check
def sync_station_bits(t):
    """S81-LEAF-OVF 12-16: a station whose register count changed (reach_fix class 4 adds regs_um) keeps its per-bit / per-stage
    sites in step: stage j of the new chain takes the nearest old stage's bit pattern re-centred on the new register site
    regs_um[j].  Only stations that carry bit_sites_um.  -> [(station idx, stages before, stages after)]"""
    out = []
    for i, e in enumerate(t.get("internal_stations") or []):
        bs, regs = e.get("bit_sites_um"), e.get("regs_um")
        if not bs or not regs or len(bs) == len(regs):
            continue
        d0, d1 = len(bs), len(regs)
        new = []
        for j in range(d1):
            k = int(round(j * (d0 - 1) / (d1 - 1))) if d1 > 1 and d0 > 1 else 0
            blk = bs[min(d0 - 1, max(0, k))]
            cx, cy = (sum(p[m] for p in blk) / len(blk) for m in (0, 1))
            new.append([[round(p[0] - cx + regs[j][0], 4), round(p[1] - cy + regs[j][1], 4)] for p in blk])
        e["bit_sites_um"] = new
        e["note"] = (e.get("note") or "") + f" | LEAF-RESITE bit sites re-derived for {d1} stages (were {d0})"
        out.append((i, d0, d1))
    return out


def station_bit_errors(t):
    """{station idx: text} of stations whose bit_sites_um stage count differs from regs_um, or whose stages differ in bit count / from `bits`"""
    out = {}
    for i, e in enumerate(t.get("internal_stations") or []):
        bs = e.get("bit_sites_um")
        if not bs:
            continue
        n = len(e.get("regs_um") or [])
        w = {len(b) for b in bs}
        if len(bs) != n:
            out[i] = f"{len(bs)} bit-site stages vs {n} registers"
        elif len(w) > 1 or (e.get("bits") and w != {e["bits"]}):
            out[i] = f"bit-site counts {sorted(w)} vs bits {e.get('bits')}"
    return out


def stale_items(t):
    """{family: set of keys} of sites standing inside a core box, and rows over reach: what a move leaves behind"""
    B = [b[1:] for b in H.boxes(t)]
    inn = lambda p: any(b[0] + 1e-6 < p[0] < b[2] - 1e-6 and b[1] + 1e-6 < p[1] < b[3] - 1e-6 for b in B)    # noqa: E731
    out = {k: set() for k in ("bank_in_core", "ft_in_core", "station_in_core", "relay_in_core", "sink_in_core", "start_in_core", "hop_over", "bank_overlap")}
    seen = Occ()
    for b in (t.get("clock") or {}).get("soft_reg_banks") or []:
        cs = cells(b["bit_sites_um"], b["bit_site_cell_um"])
        bb = bank_box(b)
        if any(hit(bb, k) for k in B) and any(hit(c, k, -1e-6) for c in cs for k in B):
            out["bank_in_core"].add(b["id"])
        if any(seen.hit(c) for c in cs):
            out["bank_overlap"].add(b["id"])
        for c in cs:
            seen.add(c)
    for f, j, row in ft_groups(t):
        cs = cells(row, f.get("bit_site_cell_um") or [1.404, 0.27])
        if any(hit(c, k, -1e-6) for c in cs for k in B):
            out["ft_in_core"].add("%s.%d" % (f.get("name"), j))
        if any(seen.hit(c) for c in cs):
            out["bank_overlap"].add("ft %s.%d" % (f.get("name"), j))
    for i, e in enumerate(t.get("internal_stations") or []):
        if not e.get("regs_um"):
            continue
        if any(inn(p) for p in e["regs_um"]) or any(inn(p) for row in e.get("bit_sites_um") or [] for p in row):
            out["station_in_core"].add(i)
        if e.get("from_um") and e.get("to_um") and max(LR._hops(e)) > HOP + 1e-6:
            out["hop_over"].add(i)
    for k, v in (t.get("relay_sites") or {}).items():
        if isinstance(v, list) and len(v) >= 2 and isinstance(v[0], (int, float)) and inn(v):
            out["relay_in_core"].add(k)
    ck = t.get("clock") or {}
    for key in ("sink_sites_um", "reach_fix_sinks"):
        for i, r in enumerate(ck.get(key) or []):
            if inn(r):
                out["sink_in_core"].add((key, i))
    for key in LR.CLOCK_SITE_KEYS:
        def walk(o, path):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k in LR.SITE_KEYS and isinstance(v, list) and len(v) >= 2 and isinstance(v[0], (int, float)):
                        if inn(v):
                            out["start_in_core"].add(path + "/" + k)
                    else:
                        walk(v, path + "/" + k)
            elif isinstance(o, list):
                for i, v in enumerate(o):
                    walk(v, "%s[%d]" % (path, i))
        walk(ck.get(key), key)
    return out


def bank_drift(t):
    out = {}
    for b in (t.get("clock") or {}).get("soft_reg_banks") or []:
        m = BANK_RE.search(b["id"])
        if m:
            s = station_site(t, int(m[1]), m[2], int(m[3]))
            if s:
                out[b["id"]] = md(centroid(b), s)
    return out


def check_type(tn, t, base):
    """every item must be no worse than the base type, and nothing of a moved core may be left behind"""
    fail = []
    a, b = stale_items(t), stale_items(base)
    for k in a:
        new = a[k] - b[k]
        if new:
            fail.append(f"{k}: {len(new)} new ({sorted(map(str, new))[:3]})")
    sb, sb0 = station_bit_errors(t), station_bit_errors(base)
    newb = sorted(i for i in sb if i not in sb0)
    if newb:
        fail.append(f"station_bits: {len(newb)} station(s) with bit sites out of step with their registers ({[(i, sb[i]) for i in newb[:3]]})")
    d, d0 = bank_drift(t), bank_drift(base)
    stale = sorted(k for k, v in d.items() if v > DRIFT and v > d0.get(k, 0.0) + 20.0)
    if stale:
        fail.append(f"bank_stale: {len(stale)} soft banks off their station ({stale[:3]}, worst {max(d[k] for k in stale):.0f} um)")
    moved = {h["inst"] for h in t["hard_cores"] for o in base["hard_cores"] if o["inst"] == h["inst"] and o["origin_um"] != h["origin_um"]}
    if moved:
        # core clock pins: the tap of a moved lane is legal and near the moved core
        bad = H.core_tap_errors(t, moved)
        if bad:
            fail.append(f"core_tap: {bad[:3]}")
        for tp in (t.get("clock") or {}).get("taps") or []:
            if tp.get("kind") == "core" and tp.get("name", "").rsplit(".", 1)[0] in moved:
                bx = corebox(t)[tp["name"].rsplit(".", 1)[0]]
                dist = max(bx[0] - tp["xy"][0], 0, tp["xy"][0] - bx[2]) + max(bx[1] - tp["xy"][1], 0, tp["xy"][1] - bx[3])
                if dist > 60.0:
                    fail.append(f"core_tap_stale: {tp['name']} {dist:.0f} um from its core")
        n, n0 = set(H.added_tap_errors(t)), set(H.added_tap_errors(base))
        if n - n0:
            fail.append(f"added_tap: {sorted(n - n0)[:3]}")
        L = [lbox_of(h) for h in lanes_of(t).values()]
        bands = H.band_rects(t)
        if any(hit(lbox_of(h), r) for n_, h in lanes_of(t).items() if n_ in moved for r in bands):
            fail.append("lane_on_band")
        # LEAF-REFUSED 12-08 (S81 leaf t61: a moved ve_m sat on the ft2_i landing band, global place "no legal site in reserved band"):
        # every other moved core too; an overlap the base plan already had is not new
        old = corebox(base)
        onb = sorted(n_ for n_, bx in corebox(t).items() if n_ in moved and n_ not in lanes_of(t)
                     and any(hit(bx, r) and not hit(old[n_], r) for r in bands))
        if onb:
            fail.append(f"macro_on_band: {onb[:3]}")
    return dict(type=tn, **{"pass": not fail}, fail=fail, moved=sorted(moved),
                counts={k: [len(b[k]), len(a[k])] for k in a}, bank_drift_max_um=[round(max(d0.values(), default=0), 1), round(max(d.values(), default=0), 1)])


def plan_env(plan, root):
    """a temporary plan copy resolves its side files (core pin tables, sink bins) where the ORIGINAL plan did"""
    os.environ.setdefault("OT_PLAN_ROOT", str(Path(plan).resolve().parent))
    if root:
        os.environ.setdefault("OT_REPO_ROOT", str(Path(root).resolve()))


def reach_run(mode, plan, types, root, out_dir, extra=()):
    rex = "^(%s)$" % "|".join(map(re.escape, types))
    j = Path(out_dir) / f"reach_{mode}_{Path(plan).stem}.json"
    cmd = [sys.executable, "-B", str(HERE / "reach_fix.py"), mode, str(plan), "--types", rex, "-j", "4"] + (["--repo", root] if root else [])
    cmd += (["--json", str(j)] if mode == "check" else ["--event", str(j)]) + list(extra)
    p = subprocess.run(cmd, capture_output=True, text=True)      # OT_PLAN_ROOT / OT_REPO_ROOT: set by plan_env (the temp plans stand outside the tree)
    if not j.exists():
        raise SystemExit(f"reach_fix {mode} rc {p.returncode}: {p.stderr[-2000:]}")
    return json.loads(j.read_text()), p.returncode


def reach_compare(base_plan, new_plan, types, root, tmp):
    """reach_fix classes 1 (tap radius), 2 (tap sinks), 4 (signal hop), 5 (reset reach) no worse than the base"""
    a, _ = reach_run("check", base_plan, types, root, tmp)
    b, _ = reach_run("check", new_plan, types, root, tmp)
    A = {r["type"]: r for r in a["rows"]}
    fail, tab = [], {}
    for r in b["rows"]:
        o = A[r["type"]]
        tab[r["type"]] = {c: [o.get(c), r.get(c)] for c in ("c1", "c2", "c4", "c5")}
        w = [c for c in ("c1", "c2", "c4", "c5") if (r.get(c) or 0) > (o.get(c) or 0)]
        if w or (r.get("error") and not o.get("error")):
            fail.append(f"{r['type']}: worse {w} {r.get('error', '')} {(r.get('reset') or {}).get('raw_detail', [])[:3]}")
    return fail, tab


def anchor_check(plan, types, root):
    """every reset_tree_anchor name resolves on the tree the new plan builds (stale anchors fail closed)"""
    import reach_fix as RF, reset_anchor as RA, reset_tree as RT
    RF.set_repo(root)
    raw, _ = RF.load_raw(plan)
    P = RF.plan_obj(raw, plan)
    fail = []
    for tn in types:
        t = copy.deepcopy(raw["partition_types"][tn])
        if (t.get("clock") or {}).get(RA.KEY):
            try:
                RA.resolve(tn, t, RT.for_type(P, tn), root)
            except (RA.AnchorError, OSError) as e:
                fail.append(str(e)[:300])
    return fail


def place_main(a, P, base):
    """place: one drawn floorplan on one type.  Writes {out} always (a refused link stands in the report, the plan is then
    for review / private probe only) and exits 2 when anything was refused."""
    (tn, _), = sel(P, a.types)
    out = Path(a.out).resolve()
    bins = Path(a.bins_out or str(out) + ".sink_bins").resolve()
    layout = json.load(open(a.layout))
    r = apply_layout(P, tn, layout, a.plan, a.root, bins)
    rep = [r]
    t = P["partition_types"][tn]
    if r.get("sinks", {}).get("native_bins"):
        import sink_bins_compose as SC, sink_bins_from_place as SB
        t["clock"]["sink_bins_file"] = r["sinks"]["native_bins"]
        natp = Path(r["sinks"]["native_bins"])
        doc, srep = SC.compose_bins(P, tn, json.loads(natp.read_text()), str(natp), SC._sha(natp), None)
        comp = bins / f"{tn}__composed.json"
        comp.write_text(json.dumps(doc) + "\n")
        retap = SB.apply_bins(P, {tn: str(comp)}, str(Path(a.plan).resolve()))
        t = P["partition_types"][tn]
        r["sinks"].update(composed=str(comp), composed_n=doc.get("n"), added=doc.get("added"), apply_bins=str(retap)[:1500])
    with tempfile.TemporaryDirectory() as tmp:
        mid, bp, fixed = Path(tmp) / "mid.json", Path(tmp) / "base.json", Path(tmp) / "fixed.json"
        json.dump(P, open(mid, "w"))
        json.dump(base, open(bp, "w"))
        if a.reach:
            ev, rc = reach_run("fix", mid, [tn], a.root, tmp, ["--out-plan", str(fixed), "--classes", "1,2,4,5", "--ref-plan", str(bp)])
            P = json.load(open(fixed))
            r["station_bits_resynced"] = sync_station_bits(P["partition_types"][tn])
            r["sinks_seated_after_reach_fix"] = seat_sinks(P["partition_types"][tn], [corebox(P["partition_types"][tn])[n] for n in r["moves"]])
            json.dump(P, open(fixed, "w"))
            f, tab = reach_compare(bp, fixed, [tn], a.root, tmp)
            f += anchor_check(fixed, [tn], a.root)
            r["reach_fix"] = dict(rc=rc, applied=ev.get("applied"), cycles_added=ev.get("cycles_added"), event=ev)
            r["reach"] = tab
            r["refusals"] += ["reach: " + x for x in f]
    r["check"] = check_type(tn, P["partition_types"][tn], base["partition_types"][tn])
    r["refusals"] += ["check: " + x for x in r["check"]["fail"]]
    json.dump(rep, open(a.report, "w"), indent=1)
    json.dump(P, open(out, "w"))
    Path(str(out) + ".drop_list").write_text(
        f"partition_types.{tn}.clock.landing_contract.collector_tree* # leaf_resite place: the reset tree is re-solved for the drawn floorplan\n")
    print("LEAF_RESITE_PLACE", tn, "REFUSALS", len(r["refusals"]))
    for x in r["refusals"]:
        print("  ", x[:400])
    print("LEAF_RESITE_PLACE relays", r.get("relays"), "reach", r.get("reach"))
    return 2 if r["refusals"] else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("survey", "court", "move", "open", "check", "place"))
    ap.add_argument("plan")
    ap.add_argument("out", nargs="?")
    ap.add_argument("report", nargs="?")
    ap.add_argument("--types", default=r"^ot_s81sl_(kv_)?leaf__t")
    ap.add_argument("--move", action="append", default=[])
    ap.add_argument("--targets", help="open: PD-LINT leaf_channel_targets.json (pin-demand channel targets)")
    ap.add_argument("--limit", type=int, default=60, help="open: candidate move sets tried per type")
    ap.add_argument("--root", default=None)
    ap.add_argument("--base")
    ap.add_argument("--anywhere", action="store_true", help="court: tier 2 slots (outside the court, any side of vn) when no lane-side slot exists")
    ap.add_argument("--json")
    ap.add_argument("--layout", help="place: drawn floorplan JSON {name, outline_um, court, cores{name:{kind,x,y,w,h,orient}}}")
    ap.add_argument("--bins-out", help="place: directory for the carried / recomposed clock sink bins (default <out>.sink_bins)")
    ap.add_argument("--court", type=float, default=COURT)
    ap.add_argument("--margin", type=float, default=MARGIN)
    ap.add_argument("--add-stage", action="store_true", help="court / move: add register stages instead of refusing (+1 lane stage on a hi / ho class over 405 um, +1 station rows kept, a bank off its station takes the station with it); also env OT_RESITE_ADD_STAGE=1")
    ap.add_argument("--reach", action="store_true", help="check: also reach_fix classes 1,2,4,5 and the reset anchors; court/move: run reach_fix fix first")
    a = ap.parse_args()
    if a.add_stage:
        globals()["ADD_STAGE"] = True
    P = json.load(open(a.plan))
    if a.root is None and (Path.cwd() / "physical/die_plan").is_dir():
        a.root = str(Path.cwd())
    if a.cmd == "survey":
        rep = []
        for tn, t in sel(P, a.types):
            rect = court_rect(t, a.court, a.margin)
            if rect is None:
                rep.append(dict(type=tn, result="no vn.u_a / lanes"))
                continue
            mv = intruders(t, rect)
            sl, left = court_slots(t, rect, mv)
            r = dict(type=tn, court=[round(v, 2) for v in rect], intruders=len(mv), placed=len(sl), outline=t["outline_um"], grow_x_um=0.0)
            if left:
                east = rect[0] >= vn_a(t)[2] - 0.01
                r["tier2_fits"] = not court_slots(t, rect, mv, anywhere=True)[1]
                for k in range(1, 4):
                    g = k * math.ceil((LR.LW + LR.COL_GAP) / G) * G
                    if not court_slots(t, rect, mv, g)[1]:
                        r["grow_x_um"] = round(g, 2)
                        break
                else:
                    r["grow_x_um"] = None
                r["grow_side"] = "E" if east else "W"
            r["result"] = "clean" if not mv else ("fits" if not left else "needs room")
            rep.append(r)
            print("SURVEY", tn.split("__", 1)[1], r["result"], "intruders", len(mv), "placed", len(sl), "grow", r["grow_x_um"], r.get("grow_side", ""))
        from collections import Counter
        print(Counter(r["result"] for r in rep))
        json.dump(rep, open(a.json, "w"), indent=1) if a.json else None
        return 0
    if a.cmd == "check":
        B = json.load(open(a.base))
        rep, types = [], []
        for tn, t in sel(P, a.types):
            r = check_type(tn, t, B["partition_types"][tn])
            rep.append(r)
            types.append(tn)
            print("LEAF_RESITE_CHECK", tn, "PASS" if r["pass"] else "FAIL", r["fail"][:6])
        fail = [r for r in rep if not r["pass"]]
        if a.reach:
            plan_env(a.base, a.root)
            with tempfile.TemporaryDirectory() as tmp:
                f, tab = reach_compare(a.base, a.plan, types, a.root, tmp)
            f += anchor_check(a.plan, types, a.root)
            print("LEAF_RESITE_REACH", "PASS" if not f else "FAIL", json.dumps(tab), f[:6])
            rep.append(dict(reach=tab, fail=f))
            fail += f
        json.dump(rep, open(a.json, "w"), indent=1) if a.json else None
        return 1 if fail else 0
    plan_env(a.plan, a.root)
    base = copy.deepcopy(P)
    if a.cmd == "place":
        return place_main(a, P, base)
    jobs = {}
    if a.cmd == "court":
        for tn, t in sel(P, a.types):
            rect = court_rect(t, a.court, a.margin)
            if not intruders(t, rect):
                jobs[tn] = "clean"
            else:
                jobs[tn] = ("court", rect, intruders(t, rect))
    elif a.cmd == "open":
        table = json.load(open(a.targets))
        jobs = {tn: ("open", table) for tn, _ in sel(P, a.types)}
    else:
        for m in a.move:
            tn, inst, d = m.split(":")
            tn = tn if tn.startswith("ot_") else "ot_s81sl_leaf__" + tn
            t = P["partition_types"][tn]
            h = next(h for h in t["hard_cores"] if h["inst"].endswith(inst))
            dx, dy = map(float, d.split(","))
            jobs.setdefault(tn, {})[h["inst"]] = (round(h["origin_um"][0] + dx, 4), round(h["origin_um"][1] + dy, 4))
    rep = []
    for tn, j in jobs.items():
        if isinstance(j, str):
            r = dict(type=tn, result=j)
        elif isinstance(j, tuple) and j[0] == "open":
            r = apply_open(P, tn, j[1], a.root, limit=a.limit, log=lambda m: print("LEAF_RESITE_OPEN", tn, m, flush=True))
        elif isinstance(j, tuple):
            r = apply_court(P, tn, j[1], j[2], a.root, anywhere=a.anywhere)
        else:
            r = apply_moves(P, tn, j, a.root)
        rep.append(r)
        print("LEAF_RESITE", tn, r["result"], {n.split(".")[-2] + "." + n.split(".")[-1] if "." in n else n: v[1] for n, v in r.get("moves", {}).items()},
              "banks", r.get("banks"), "lane_rows", len(r.get("lane_rows") or []))
    moved = [r["type"] for r in rep if r["result"] == "moved"]
    if moved and a.reach:
        with tempfile.TemporaryDirectory() as tmp:
            mid, fixed, bp = Path(tmp) / "mid.json", Path(tmp) / "fixed.json", Path(tmp) / "base.json"
            json.dump(P, open(mid, "w"))
            json.dump(base, open(bp, "w"))
            ev, rc = reach_run("fix", mid, moved, a.root, tmp, ["--out-plan", str(fixed), "--classes", "1,2,4,5", "--ref-plan", str(bp)])
            P = json.load(open(fixed))
            for tn_ in moved:
                sync_station_bits(P["partition_types"][tn_])
            json.dump(P, open(fixed, "w"))
            f, tab = reach_compare(bp, fixed, moved, a.root, tmp)
            f += anchor_check(fixed, moved, a.root)
        rep.append(dict(reach_fix=dict(applied=ev.get("applied"), rc=rc, cycles_added=ev.get("cycles_added")), reach=tab, reach_fail=f))
        print("LEAF_RESITE_REACH applied", ev.get("applied"), "cycles", ev.get("cycles_added"), "fail", f)
        for tn in moved:
            c = check_type(tn, P["partition_types"][tn], base["partition_types"][tn])
            if not c["pass"]:
                f.append(f"{tn}: after reach fix: {c['fail'][:3]}")
        if f:
            print("LEAF_RESITE_FAIL", f)
            json.dump(rep, open(a.report, "w"), indent=1)
            return 1
    json.dump(rep, open(a.report, "w"), indent=1)
    if not moved or any(r.get("result", "").startswith("REFUSED") for r in rep):
        return 1
    json.dump(P, open(a.out, "w"))
    if a.reach:         # row_gate COMPOSEDROP: what the re-solve of the reset tree drops from its published snapshot, declared
        Path(a.out + ".drop_list").write_text("".join(
            f"partition_types.{n}.clock.landing_contract.collector_tree* # leaf_resite: the reset tree is re-solved after the core move\n" for n in moved))
    return 0


if __name__ == "__main__":
    sys.exit(main())
