#!/usr/bin/env python3
"""rows_kv_xgrow.py PLAN_IN PLAN_OUT REPORT --types REGEX --grow-x D [--strip S] [--core-gap D] [--street-x X]   (KV-DIEPLAN-P 12-06; script row for row_gate)

ANY TYPE SET (KV-GATES 12-06, was the private rows_kv_pcgrow of KV-PC-HUB): --types picks the types, --street-x the in-type cut; the
die rule below is unchanged (die cuts, straddling partitions grow, partitions east move, die outline grows).  --stack applies the cut on
types an earlier row already declared in frame_shift_um (e.g. hub_Wi after rows_kv_hgstrip); the declaration accumulates.


KV-PC-HUB spacing arms for the PC types (GRT congestion sits on single M7 clock-tap edges of kv3_pc_v1__cl23f6a148).  The PC types stand in two
16-deep columns (W 864..2013.12, E 9720..10869.12) whose cores are 2 rows x 4 (pcf, pcc | street | pcc, pcf).  Two growth forms, in x only
(--grow-y is refused: 16 stacked partitions per column, +16 D of die height, every E/W port window is a y range):
  street  --grow-x D (alias --core-gap D): the central street between the two pcc core pairs (type frame x 483.84..665.28) gets D um more,
          cut at x_t = --street-x (default 574.56, hard-core free); contents with x >= cut move +D east in the type frame.
  strip   --strip S: S um more at each of the W and E margins of the type (west strip: all contents +S; east strip: outline only, the
          east face items ride the face); the 65 um margins that hold the ft stations at x ~1136 and the edge clock ports.
Every die-frame cut of a PC partition is a die cut (x_die, amount); any other partition that has a cut strictly inside it (hroot, sys: they
straddle the PC columns) is grown by the same cuts (cuts at its edges too), every partition east of a cut moves east by its amount, the die
outline grows by the sum, and die-frame records follow g(x) = x + sum(amount of cuts <= x).  Amounts are rounded UP to the 8.64 lattice.
Orientation: a mirrored partition (MY, R180) maps die x to type x_t = W - (x_die - o).  A shared type must receive the same type-frame cuts from
every partition that uses it and must not be used by a partition that does not claim them.
Idempotent: plan["kv_pcgrow"] records the parameters; same parameters = copy through, other parameters = violation.
SELF-GATES (exit non-zero): lattice; no hard core crosses a cut; type cut lists consistent; no overlap / nothing outside the die; abutting
pairs keep abutting; N/S windows of types/ports are not stretched (width kept); E/W windows identical; other types byte-identical;
hard cores shift uniformly by the cuts below them; hops over 405 um after the station re-fit; monitor relays placed;
BAND-AREA (KV-PV-REBUILD / COORD 12-16), the one landing-band class this row REFUSES on: shift_type is the row's only writer of
landing band geometry (widen_die_ft_bands moves die_ft_bands[].span_um, refit_insert touches no band) and a rigid move preserves
area exactly, so the row may not change ANY band's area.  Measured over the 49 cut types of the KV plan of record, the corrected
map leaves all 1,471 bands at exactly 1.0x, while the published row grew 87 of them (54 over 50x) and shrank 97 to a minimum of
0.5854x -- so the tolerance is 1e-3 um2, not a factor.  The test needs no window, no pin and no face, which is what lets it cover
the monitor rings: their placement is still "PROPOSED legal macro-free band; mapped anchoring pending", so there is no mapped
anchor a hop could honestly be measured from, and three of them (kv3_hub_C monitor_3 / monitor_4, kv3_pv_v12 monitor_0) are 126x
their own area_reserve_um2 in the published plan.  VACUOUS-PASS: comparing zero bands is reported as a violation, never a pass.

BAND-REACH and STALE-PIN are measured and LISTED, and do not refuse (KV-PV2NE, KV-PV-REBUILD and COORD all reached this, 12-16).
Every soft landing band of a grown type is measured from the REAL face window rather than the pin the contract records -- the
plan's own check reads collector_local_sources pin_xy_um, so when a cut threw the band and that pin together it passed on a stale
pin while the real window stayed put (kv3_pv_v4n i_vport_W_N_vo_d2: 543 bits with no register for ~1,070 um) -- and the far hop is
reported both ways so a later tool can tell a stale pin masking a fine band from a genuinely over one.  But the quantity cannot
separate a real defect from a sound band: kv3_hg i_kvs_hroot_Q_o_cN and kv3_hg_v1p6's copy of it score IDENTICALLY at 1547.1 um
off a copied rect and a copied window, while the netlist trace proves one real and one sound.  64 of 187 reach refusals were sound
that way (53 ft*_i, 11 *u_ctl_qo, 12 the hroot pair), and 60 of 74 pin refusals are ft*_i whose recorded pin sits 3.5-8.4 um off a
narrow window -- inside one 8.64 um site row, which is writer convention, not a thrown ring.  Blocking belongs on the traced run.
"""
import copy, json, math, os, re, sys
from pathlib import Path

G = 8.64
EPS = 1e-6
KEY = "kv_pcgrow"
REACH_UM = 405 - 2.16          # cland_band_fit.REACH: the collector reach rule less one site row
HOP_TOL = 1e-3
AREA_TOL = 1e-3                # um2: a rigid move preserves area exactly, so this only absorbs the r6 rounding of the corners
RESERVE_REPORT = 4.0           # reported only: 4x area_reserve_um2 already flags 207 bands of the KV base, so it cannot gate
_FS = None


def _frame_shift():
    """frame_shift, imported lazily (main() binds its own local FS): the siblings of this directory are importable only once it
    is on sys.path, so the module-level census helpers cannot import it at import time."""
    global _FS
    if _FS is None:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import frame_shift
        _FS = frame_shift
    return _FS


def r6(v):
    return round(v, 6)


def up(v):
    return r6(math.ceil(v / G - 1e-9) * G) if v > 0 else 0.0


def lattice(v, name):
    """sizes must already be multiples of the 8.64 lattice (207.36, 397.44): a silently rounded size would not match a plan name"""
    if v < 0 or abs(v / G - round(v / G)) > 1e-6:
        raise SystemExit(f"KV_PCGROW: {name} {v} is not a multiple of the {G} um lattice (use {round(v / G) * G:.2f} or {math.ceil(v / G) * G:.2f})")
    return r6(round(v / G) * G)


def arg(a, flag, default=None):
    return a[a.index(flag) + 1] if flag in a else default


def orient(p):
    return p.get("orient") or p.get("orientation") or "R0"


def collector_piecewise(side, gtypes, fx):
    """sidecar collector.types.<grown type> type-frame x records follow the type's piecewise cut map fx(tn, x) (rows_kv_hgstrip.shift_collector_geometry
    does the uniform +s form): bands[].rect_um, N/S bus_geometry windows, local_sources / children / mask points, collector_root_xy, reset_entry_um.
    Not moved (as in hgstrip): collector tree, edges[].hop_um."""
    n = dict(types=0, points=0, rects=0, windows=0)
    for tn, t in ((side.get("collector") or {}).get("types") or {}).items():
        if tn not in gtypes:
            continue
        n["types"] += 1
        f = lambda x, tn=tn: fx(tn, x)  # noqa: E731

        def pt(v):
            if v:
                v[0] = f(v[0])
                n["points"] += 1

        def rect(v):
            if v:
                v[0], v[2] = f(v[0]), f(v[2])
                n["rects"] += 1

        def points(d):
            pt(d.get("xy_um"))
            pt(d.get("pin_xy_um"))
            for q in d.get("status_pins_xy_um") or []:
                pt(q)
        for v in (t.get("bands") or {}).values():
            rect(v.get("rect_um"))
        for g in (t.get("bus_geometry") or {}).values():
            if g.get("face") in ("N", "S") and g.get("window_um"):
                g["window_um"] = [f(x) for x in g["window_um"]]
                n["windows"] += 1
        for q in t.get("local_sources") or []:
            points(q)
            rect((q.get("band") or {}).get("rect_um"))
        for q in t.get("children") or []:
            points(q)
        mk = t.get("mask") or {}
        for q in mk.get("children") if isinstance(mk.get("children"), list) else []:   # an int = a child count, no points
            if isinstance(q, dict):
                points(q)
        pt(mk.get("up_xy"))
        for k in ("collector_root_xy", "reset_entry_um"):
            pt(t.get(k))
    return n


def far_hop(rects, p):
    """the quantity max_pin_to_band_hop_um is defined as (clock_landing_plan._storage_band, rows_kv_pvbands.far_hop): Manhattan
    from the entry pin to the band's FAR corner, over every rect of a multi-rect band.  The ring entry has no register before it."""
    return max(max(abs(x - p[0]) for x in (r[0], r[2])) + max(abs(y - p[1]) for y in (r[1], r[3])) for r in rects)


def window_pin(g, w, h):
    """the real entry pin of a bus: the centre of its type-local face window (clock_landing_plan._bus_xy)"""
    lo, hi = g["window_um"]
    at = (float(lo) + float(hi)) / 2.0
    if g["face"] in ("N", "S"):
        return (at, 0.0 if g["face"] == "S" else float(h))
    return (0.0 if g["face"] == "W" else float(w), at)


def band_census(raw, tn, wins):
    """{band: (far hop from the REAL window, pin class, pin, window, far hop from the RECORDED pin)} for every soft landing band
    of type tn -- both hops, so a later tool can tell a stale pin masking a fine band from a genuinely over one.  pin class, as the
    KV-PV-REBUILD census: interior (the recorded pin is not on the bus's face at all) / onface_inside / onface_STALE (on the face
    but outside the window it is supposed to be the centre of).  Bands with no resolvable window are returned as None."""
    t = (raw.get("partition_types") or {}).get(tn) or {}
    w, h = t.get("outline_um") or (0.0, 0.0)
    lc = ((t.get("clock") or {}).get("landing_contract")) or {}
    srcs = {q.get("name"): q for q in lc.get("collector_local_sources") or [] if isinstance(q, dict)}
    out = {}
    for bn, b in (lc.get("bands") or {}).items():
        if not isinstance(b, dict) or not _frame_shift().numlist(b.get("rect_um"), (4,)):
            continue
        g = (wins or {}).get(bn)
        if not g:
            out[bn] = None                      # monitor_* rings and anything whose window the plan does not resolve
            continue
        p = window_pin(g, w, h)
        rects = [r for r in (b.get("rects_um") or [b["rect_um"]]) if _frame_shift().numlist(r, (4,))] or [b["rect_um"]]
        q = (srcs.get(bn) or {}).get("pin_xy_um")
        cls = "none"
        if _frame_shift().numlist(q, (2,)):
            lo, hi = g["window_um"]
            onface = (abs(q[1] - (0.0 if g["face"] == "S" else h)) < 1e-3 if g["face"] in ("N", "S")
                      else abs(q[0] - (0.0 if g["face"] == "W" else w)) < 1e-3)
            at = q[1] if g["face"] in ("E", "W") else q[0]
            cls = "interior" if not onface else ("onface_inside" if lo - 1e-3 <= at <= hi + 1e-3 else "onface_STALE")
        # both hops, as KV-PV-REBUILD asked (12-16): the one from the REAL window is what the rule is about, but a later tool
        # needs the one from the RECORDED pin beside it to tell a stale pin masking a fine band from a genuinely over band.
        # kv3_pv_v3 i_vport_W_N_vo_d2 is the case: 402.316 from the window, in reach by 0.52 um, 443.713 from its own pin.
        out[bn] = (r6(far_hop(rects, p)), cls, list(q) if _frame_shift().numlist(q, (2,)) else None,
                   [r6(g["window_um"][0]), r6(g["window_um"][1])],
                   (r6(far_hop(rects, q)) if _frame_shift().numlist(q, (2,)) else None))
    return out


def band_areas(raw, tn):
    """{band: total rect area um2} for EVERY band of type tn, window or no window.  The reach census above has to skip a band
    whose window the plan does not resolve -- which is exactly the monitor rings, whose placement is still "PROPOSED legal
    macro-free band; mapped anchoring pending", so they have no mapped anchor to measure a hop from (KV-PV-REBUILD 12-16).  A
    rigid move preserves AREA whatever the anchor is, so this half of the gate needs no window, no pin and no face, and it is
    the half that covers them."""
    lc = ((((raw.get("partition_types") or {}).get(tn) or {}).get("clock") or {}).get("landing_contract")) or {}
    out = {}
    for bn, b in (lc.get("bands") or {}).items():
        if not isinstance(b, dict) or not _frame_shift().numlist(b.get("rect_um"), (4,)):
            continue
        rects = [r for r in (b.get("rects_um") or [b["rect_um"]]) if _frame_shift().numlist(r, (4,))] or [b["rect_um"]]
        out[bn] = r6(sum(abs(r[2] - r[0]) * abs(r[3] - r[1]) for r in rects))
    return out


def band_reserves(raw, tn):
    """{band: area_reserve_um2} -- the area clock_landing_plan reserved for the band.  Reported beside the area delta, never
    gated on: it is an invariant only inside the monitor class."""
    lc = ((((raw.get("partition_types") or {}).get(tn) or {}).get("clock") or {}).get("landing_contract")) or {}
    return {bn: float(b["area_reserve_um2"]) for bn, b in (lc.get("bands") or {}).items()
            if isinstance(b, dict) and isinstance(b.get("area_reserve_um2"), (int, float))
            and not isinstance(b.get("area_reserve_um2"), bool) and b["area_reserve_um2"] > 0}


def band_reach_gate(base, plan, gtypes, base_windows=None):
    """the landing-band census of every grown type, run on the row's INPUT and its OUTPUT so the row is judged on its own damage.
    Returns (report, violations).  Two halves, and only ONE of them refuses:

    BAND-AREA refuses.  shift_type is the row's only writer of landing band geometry and a rigid move preserves area exactly, so
    any area change is the row's doing.  It needs no window, no pin and no face, which is what lets it cover the monitor rings --
    whose placement is still "PROPOSED legal macro-free band; mapped anchoring pending", so they have no mapped anchor a hop
    could honestly be measured from.  Comparing zero bands is itself a violation, never a pass.

    BAND-REACH and STALE-PIN are measured and LISTED only.  Every band is measured from the REAL face window rather than the pin
    the contract records, and the far hop is reported both ways, but the quantity cannot separate a real defect from a sound
    band: two types score identically off a copied rect and a copied window while the netlist trace proves one of each, so the
    measure contains no information a threshold could act on.  Blocking belongs on the traced run; this half feeds it the list."""
    wb = base_windows if base_windows is not None else _frame_shift().bus_windows(base)
    wn = _frame_shift().bus_windows(plan)
    rep = dict(reach_um=REACH_UM, measured=0, no_window=0, over_in=0, over_out=0, stale_in=0, stale_out=0,
               bands_seen=0, areas=0, over_reserve=0, worst=[], broke=[], pins=[], resized=[])
    viol = []
    for tn in sorted(gtypes):
        bef, aft = band_census(base, tn, wb.get(tn)), band_census(plan, tn, wn.get(tn))
        for bn in sorted(aft):
            a = aft[bn]
            if a is None:
                rep["no_window"] += 1
                continue
            rep["measured"] += 1
            b = bef.get(bn)
            rep["over_out"] += a[0] > REACH_UM + HOP_TOL
            rep["stale_out"] += a[1] == "onface_STALE"
            rep["over_in"] += bool(b and b[0] > REACH_UM + HOP_TOL)
            rep["stale_in"] += bool(b and b[1] == "onface_STALE")
            rep["worst"].append([a[0], tn, bn, a[1], (b[0] if b else None)])
            if a[0] > REACH_UM + HOP_TOL and (b is None or a[0] > b[0] + HOP_TOL):
                rep["broke"].append(dict(type=tn, band=bn, far_hop_um=a[0], was_um=(b[0] if b else None), window_um=a[3],
                                         recorded_pin_xy_um=a[2], pin_class=a[1]))
            if a[1] == "onface_STALE" and (b is None or b[1] != "onface_STALE"):
                rep["pins"].append(dict(type=tn, band=bn, recorded_pin_xy_um=a[2], window_um=a[3], far_hop_um=a[0],
                                        far_hop_from_recorded_pin_um=a[4]))
        # BAND-AREA, the anchor-free half: shift_type is this row's ONLY writer of landing band geometry (widen_die_ft_bands
        # moves die_ft_bands[].span_um, refit_insert touches no band), and a rigid move preserves area exactly.  So the row may
        # not change ANY band's area, and this half needs no window -- it is what covers the no_window bands above.
        ai, ao = band_areas(base, tn), band_areas(plan, tn)
        res = band_reserves(plan, tn)
        for bn, a in sorted(ao.items()):
            rep["bands_seen"] += 1
            was = ai.get(bn)
            rsv = res.get(bn)
            # the reserve ratio is REPORTED beside the delta, never gated on.  It is tight only inside the monitor class (1.034x
            # good vs 126x blown, where KV-PV-REBUILD measured it); over REFLOOR's 2,529 non-monitor bands it already runs 0.695x
            # to 11.7x before any cut (kv3_hroot i_kvs_ctl_o_hroot_Q).  Gating on it would refuse a CORRECT plan: at 4x, over
            # these 49 cut types, the published row flags 97 bands and the re-derived, provably area-exact plan still flags 30
            # (207 over the whole plan).  Measure it, report it, do not refuse on it -- COORD 12-16.
            if rsv and a > rsv * RESERVE_REPORT:
                rep["over_reserve"] += 1
            if was is None:
                continue                        # a band this row created or renamed: no before to compare
            rep["areas"] += 1
            if abs(a - was) > AREA_TOL:
                rep["resized"].append(dict(type=tn, band=bn, area_um2=a, was_um2=was,
                                           factor=(r6(a / was) if was else None),
                                           area_reserve_um2=rsv, over_reserve_x=(r6(a / rsv) if rsv else None)))
    rep["worst"] = sorted(rep["worst"], reverse=True)[:12]
    # AREA refuses.  shift_type is this row's only writer of landing band geometry, a rigid move preserves area exactly, and the
    # measurement says so: all 1,471 bands of the 49 cut types land at exactly 1.0x under the corrected map.
    if rep["resized"]:
        rep["resized"].sort(key=lambda d: -(d["factor"] or 0))
        w = rep["resized"][0]
        viol.append(f"{len(rep['resized'])} landing bands resized by a row that may only translate them "
                    f"(worst {w['type']}.{w['band']} {w['was_um2']} -> {w['area_um2']} um2, {w['factor']}x)")
        rep["resized"] = rep["resized"][:10]
    # VACUOUS-PASS: a gate that measured nothing must not report success.  With no ports and no type-local windows every band
    # resolves no_window, so the reach census alone can be empty while the row is unexamined; the area census cannot, because it
    # needs no window.  Zero bands compared for area means the gate did not run.
    if rep["areas"] == 0:
        viol.append(f"BAND-AREA measured 0 of {rep['bands_seen']} landing bands over {len(gtypes)} grown types: the gate did "
                    f"not run (no band resolvable on both sides) and cannot be read as a pass")
    # REACH and STALE-PIN report only, they do not refuse (KV-PV2NE / KV-PV-REBUILD / COORD 12-16, reviewer-confirmed).  The
    # quantity cannot separate a real defect from a sound band: kv3_hg i_kvs_hroot_Q_o_cN and kv3_hg_v1p6's copy of it score
    # IDENTICALLY at 1547.1 um because the rect and the window are copied, yet the netlist trace proves one real and one sound.
    # 64 of 187 refusals were sound that way (53 ft*_i, 11 *u_ctl_qo, 12 the hroot pair), and 60 of 74 pin refusals are ft*_i
    # whose pin sits 3.5-8.4 um off a narrow window -- inside one 8.64 um site row, which is writer convention, not a thrown
    # ring.  Blocking belongs on the traced run; this half's job is to hand that run the list and both hop numbers.
    rep["broke"], rep["pins"] = rep["broke"][:40], rep["pins"][:40]
    rep["reach_class"] = "report-only: see broke[] / pins[]; refusal belongs on the netlist-traced run"
    return rep, viol


def tap_view(R, S, raw, types, tn, path):
    """the view schema._grid_taps needs: a recentred type reads indexed face pins and plan sinks, so it needs the whole Plan
    (rigid_refloor.tap_renames does the same); every other type the two-attribute view."""
    if (types[tn].get("clock") or {}).get("tap_recentre"):
        return S.Plan(dict(raw, partition_types=types), str(path))
    return R._TapView(raw, types)


def main(argv):
    pin, pout, report = argv[:3]
    a = argv[3:]
    if "--grow-y" in a and float(arg(a, "--grow-y")) != 0:
        raise SystemExit("KV_PCGROW: --grow-y refused (16 stacked partitions per column; E/W windows are y ranges)")
    tools = Path(os.environ.get("OT_KVS_TOOLS") or Path.cwd() / "tools" / "die_plan")
    sys.path.insert(0, str(tools))
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import rigid_refloor as R
    import schema as S
    import frame_shift as FS
    import rows_kv_hgstrip as H
    rx = re.compile(arg(a, "--types", r"^kv3_pc"))
    D = lattice(float(arg(a, "--grow-x", arg(a, "--core-gap", "0"))), "--grow-x")
    Sst = lattice(float(arg(a, "--strip", "0")), "--strip")
    xs_t = float(arg(a, "--street-x", "574.56"))
    asbuilt = arg(a, "--asbuilt")
    viol, rep = [], {}
    base = json.loads(Path(pin).read_text())
    plan = copy.deepcopy(base)
    params = dict(types=rx.pattern, street_um=D, strip_um=Sst, street_x=xs_t)
    rep["params"] = params
    if not (D or Sst):
        raise SystemExit("KV_PCGROW: nothing to do (--grow-x 0 and --strip 0)")
    pt = plan["partition_types"]
    parts = {p["name"]: p for p in plan["partitions"]}
    W0, H0 = plan["die"]["outline_um"]
    pcparts = {n: p for n, p in parts.items() if rx.search(p["type"])}
    # idempotence signature: the declared frame_shift_um of the PC types (the schema has no free marker key).  A PC type that already
    # carries a declaration was grown by an earlier run of this row: same parameters = copy through, other = refuse.
    fsd = base.get(FS.KEY) or {}
    pctypes = sorted({p["type"] for p in pcparts.values()})
    declared = [tn for tn in pctypes if tn in fsd]
    if declared and "--stack" not in a:
        want = [r6(Sst), r6(Sst + D + Sst)]
        if all(fsd.get(tn) == want for tn in pctypes):
            Path(pout).write_text(json.dumps(base, indent=1))
            rep.update(idempotent_copy=True, violations=[])
            Path(report).write_text(json.dumps(rep, indent=1))
            print("KV_PCGROW already applied with the same parameters (frame_shift_um signature): copied")
            return 0
        raise SystemExit(f"KV_PCGROW: PC types already carry frame_shift_um {fsd[declared[0]]}; parameters {params} would declare {want}")
    # ---- die cuts from the PC partitions
    def tcuts(w):
        c = []
        if Sst:
            c.append((0.0, Sst, "W"))
        if D:
            c.append((xs_t, D, "street"))
        if Sst:
            c.append((w, Sst, "E"))
        return c
    dcuts = {}          # x_die -> (amount, kind of the PC cut)
    for n, p in pcparts.items():
        w = pt[p["type"]]["outline_um"][0]
        o = p["origin_um"][0]
        mir = orient(p) in ("MY", "R180")
        for xt, amt, kind in tcuts(w):
            xd = r6(o + (w - xt if mir else xt))
            if xd in dcuts and abs(dcuts[xd][0] - amt) > EPS:
                viol.append(f"die cut {xd}: amounts {dcuts[xd][0]} / {amt}")
            dcuts[xd] = (amt, kind)
    cuts = sorted(dcuts.items())           # [(x, (amt, kind))]
    rep["die_cuts"] = [[x, v[0], v[1]] for x, v in cuts]
    rep["die_cut_columns"] = sorted({p["origin_um"][0] for p in pcparts.values()})
    # hard-core free check of street cut in every PC type
    for tn in {p["type"] for p in pcparts.values()}:
        for c in pt[tn].get("hard_cores") or []:
            if D and c["origin_um"][0] - EPS < xs_t < c["origin_um"][0] + c["outline_um"][0] + EPS:
                viol.append(f"{tn}: street cut {xs_t} crosses hard core {c['inst']}")
    # ---- which partitions claim which cuts
    claims = {}         # name -> list of (x_die, amt)
    for n, p in parts.items():
        w = pt[p["type"]]["outline_um"][0]
        o = p["origin_um"][0]
        inner = [(x, v[0]) for x, v in cuts if o + EPS < x < o + w - EPS]
        if n in pcparts or inner:
            claims[n] = [(x, v[0]) for x, v in cuts if o - EPS <= x <= o + w + EPS]
            if n not in pcparts:
                claims[n] = [c for c in claims[n]]
    for n, p in claims.items():
        pass
    rep["claiming_partitions"] = {k: len([n for n in claims if (n.split("_")[0] == k)]) for k in sorted({n.split("_")[0] for n in claims})}
    # type frame cut lists
    tlist = {}
    for n, cl in claims.items():
        p = parts[n]
        w = pt[p["type"]]["outline_um"][0]
        o = p["origin_um"][0]
        mir = orient(p) in ("MY", "R180")
        lst = sorted((r6((w - (x - o)) if mir else (x - o)), amt) for x, amt in cl)
        tn = p["type"]
        if tn in tlist and tlist[tn] != lst:
            viol.append(f"{tn}: inconsistent type cuts {tlist[tn]} vs {lst} ({n})")
        tlist.setdefault(tn, lst)
    for n, p in parts.items():
        if n not in claims and p["type"] in tlist:
            viol.append(f"{n} of grown type {p['type']} does not claim the cuts")
    gtypes = sorted(tlist)
    rep["grown_types"] = {tn: tlist[tn] for tn in gtypes}
    rep["grown_partitions"] = len(claims)
    # ---- shift types
    old_types = {tn: copy.deepcopy(pt[tn]) for tn in gtypes}
    saved_r6 = FS.r6
    tstat = {}
    base_windows = FS.bus_windows(base)        # one pass over the ports for every grown type (RING-WINDOW)

    def fx(tn, x):
        w = old_types[tn]["outline_um"][0]
        return r6(x + sum(amt for xt, amt in tlist[tn] if x >= (xt - 1e-3 if xt >= w - EPS else (-1e-4 if xt <= EPS else xt)) - 1e-9))

    for tn in gtypes:
        t = pt[tn]
        w, h = t["outline_um"]
        tot = sum(amt for _, amt in tlist[tn])
        wst = sum(amt for xt, amt in tlist[tn] if xt <= EPS)
        # N/S bus windows must not straddle an interior cut
        for b in t.get("buses", []):
            if "window_um" in b and b.get("face") in ("N", "S"):
                for xt, amt in tlist[tn]:
                    if EPS < xt < w - EPS and b["window_um"][0] < xt < b["window_um"][1]:
                        viol.append(f"{tn}: bus {b.get('name')} window {b['window_um']} straddles cut {xt}")
        for hc in t.get("hard_cores") or []:
            for xt, amt in tlist[tn]:
                if EPS < xt < w - EPS and hc["origin_um"][0] < xt < hc["origin_um"][0] + hc["outline_um"][0]:
                    viol.append(f"{tn}: cut {xt} crosses hard core {hc['inst']}")
        st = {}
        # RING-WINDOW: the landing rings follow their face window, so the window map is carried along the per-cut loop (the
        # type-local window of a KV bus lives on the die PORT, not in the type, so shift_type cannot re-derive it between cuts).
        wins = copy.deepcopy(base_windows.get(tn) or {})
        for xt, amt in sorted(tlist[tn], reverse=True):
            thr = (xt - 1e-3) if xt >= w - EPS else (-1e-4 if xt <= EPS else xt)
            FS.r6 = (lambda v, amt=amt, thr=thr: v if (v - amt) >= thr - 1e-9 else r6(v - amt))
            try:
                FS.shift_type(t, amt, amt, st, windows=wins, tname=tn)
            finally:
                FS.r6 = saved_r6
            mvw = (lambda v, amt=amt, thr=thr: r6(v + amt) if v >= thr - 1e-9 else r6(v))
            for g in wins.values():
                if g.get("face") in ("N", "S"):
                    g["window_um"] = FS.rigid_window(g["window_um"], mvw)
        # ft slot registers on the west face stay on it; east face rides (it did: threshold W - 1e-3)
        for sl in t.get("ft_slots") or []:
            for rg in sl.get("regs_um") or []:
                if wst and abs(rg[0] - wst) < 0.5 - 1e-9 and abs(rg[0] - wst) < 0.5:
                    rg[0] = r6(rg[0] - wst)
                    st["edge_reg_w"] = st.get("edge_reg_w", 0) + 1
        plan.setdefault(FS.KEY, {})
        old_fs = plan[FS.KEY].get(tn) or [0.0, 0.0]
        plan[FS.KEY][tn] = [r6(old_fs[0] + wst), r6(old_fs[1] + tot)]
        ins = (plan.get("reset", {}).get("in_sites") or {}).get(tn)
        if isinstance(ins, list) and len(ins) == 2:
            ix = ins[0]
            nx_ = ix if ix <= 12.0 else ix + tot if ix >= w - 12.0 else fx(tn, ix)
            plan["reset"]["in_sites"][tn] = [r6(min(max(nx_, 0.0), w + tot)), ins[1]]
        ren = {}
        if (t.get("clock") or {}).get("tap_mode", "grid") in ("grid", "grid+sinks", "grid+explicit"):
            try:
                og = S._grid_taps(tap_view(R, S, base, old_types, tn, pin), tn)
                ng = S._grid_taps(tap_view(R, S, plan, pt, tn, pin), tn)
                m = {}
                for name, x, y in og:
                    fxx = fx(tn, x)
                    m[name] = min(ng, key=lambda q: abs(q[1] - fxx) + abs(q[2] - y))[0]
                ck = t.get("clock", {})
                if ck.get("tap_mode") == "grid+explicit":
                    if len(set(m.values())) != len(m) and len(ng) >= len(og):
                        m = {"clk": "clk"}
                        used = {"clk"}
                        cand = sorted((abs(nx - fx(tn, x)) + abs(ny - y), old, new) for old, x, y in og if old != "clk"
                                      for new, nx, ny in ng if new != "clk")
                        for _, old, new in cand:
                            if old not in m and new not in used:
                                m[old] = new
                                used.add(new)
                    for i, ad in enumerate(ck.get("added_taps") or []):
                        m[ad["name"]] = f"clk_t{len(ng) + i}"
                if len(set(m.values())) == len(m):
                    ren = {k: v for k, v in m.items() if k != v and k != "clk"}
                else:
                    viol.append(f"{tn}: tap rename map not one-to-one")
            except Exception as e:  # noqa: BLE001
                st["tap_rename_error"] = f"{type(e).__name__}: {str(e)[:120]}"
            if ren:
                fn = lambda x, ren=ren: R.TAP_REF_RE.sub(lambda mm: ren.get(mm.group(0), mm.group(0)), x)  # noqa: E731
                pt[tn] = t = R._rename(t, fn)
        st["tap_renames"] = len(ren)
        st["density_added_moved"] = len(FS.relegalize_density_added(plan, tn, pin))
        st["taps_legalized"] = len(R.legalize_taps(t, G))
        if (t.get("clock") or {}).get("added_taps") and (t.get("clock") or {}).get("tap_recentre"):
            st["added_taps_cleared"] = "skipped: recentred type (s81_hi_corridor has no plan view for it); NORMALIZE / G0 judge the taps"
        elif (t.get("clock") or {}).get("added_taps"):
            try:
                import s81_hi_corridor as HC
                st["added_taps_cleared"] = len(HC.clear_added_taps(t, budgets=plan.get("budgets")))
            except ImportError:
                st["added_taps_cleared"] = "no s81_hi_corridor"
        tstat[tn] = st
    rep["type_shift_counts"] = tstat
    rep["intended_drops"] = [f"DROP partition_types.{tn}.*  # x-shifted coordinate records of a grown type" for tn in gtypes]
    rep["normalize_drops"] = [f"partition_types.{tn}.clock.added_taps*  # renumber with the tap base (NORMALIZE TAPNAME)" for tn in gtypes]
    rep["tap_types"] = list(gtypes)

    # ---- die map
    def A(x, east_edge=False):
        xx = x - 2 * EPS if east_edge else x
        return sum(v[0] for cx, v in cuts if cx <= xx + EPS)

    class MapLike:
        d_origin = staticmethod(lambda x: A(x))
    def g(x, east_edge=False):
        return r6(x + A(x, east_edge))
    moved = {}
    for n, p in parts.items():
        o = p["origin_um"][0]
        w = old_types[p["type"]]["outline_um"][0] if p["type"] in old_types else pt[p["type"]]["outline_um"][0]
        cl = {x for x, _ in claims.get(n, [])}
        sh = sum(v[0] for cx, v in cuts if cx < o - EPS or (abs(cx - o) <= EPS and cx not in cl))
        if sh:
            p["origin_um"] = [r6(o + sh), p["origin_um"][1]]
            moved[n] = sh
    newW = r6(W0 + sum(v[0] for _, v in cuts))
    plan["die"]["outline_um"] = [newW, H0]
    rep["partitions_moved"] = len(moved)
    rep["partitions_moved_by_prefix"] = {k: sum(1 for n in moved if n.split("_")[0] == k) for k in sorted({n.split("_")[0] for n in moved})}
    rep["partitions_moved_amount"] = {str(k): sum(1 for v in moved.values() if abs(v - k) < 1e-6) for k in sorted(set(round(v, 3) for v in moved.values()))}
    rep["partitions_grown"] = sorted(claims)
    rep["die_ft_bands_widened"], fv = H.widen_die_ft_bands(plan, base, set(gtypes))
    viol += fv
    rep["relay_sites"] = {}
    for tn in gtypes:           # partial shift: sites west of a cut stay, so only the in-core count is gated
        def _in(t, x, y):
            return any(c["origin_um"][0] < x < c["origin_um"][0] + c["outline_um"][0] and c["origin_um"][1] < y < c["origin_um"][1] + c["outline_um"][1] for c in t.get("hard_cores") or [])
        rs, rb = pt[tn].get("relay_sites") or {}, base["partition_types"][tn].get("relay_sites") or {}
        if rs:
            ni, oi = sum(_in(pt[tn], *v) for v in rs.values()), sum(_in(base["partition_types"][tn], *v) for v in rb.values())
            rep["relay_sites"][tn] = [len(rs), ni, oi, sum(1 for k, v in rs.items() if rb.get(k) != v)]
            if ni > oi:
                viol.append(f"{tn}: relay_sites in hard cores {ni} > base {oi}")
    nmap, ewn = 0, 0
    for pr in plan["ports"]:
        if "window_um" not in pr:
            continue
        if pr["face"] in ("N", "S"):
            lo, hi = pr["window_um"]
            na, nb = g(lo), g(hi, True)
            if abs((nb - na) - (hi - lo)) > 1e-4:
                viol.append(f"port {pr['id']} window width changes {hi - lo}->{nb - na} (spans a cut)")
            pr["window_um"] = [na, r6(na + (hi - lo))]
            for sg in pr.get("segments") or []:
                sa, sb = sg["window_um"]
                nsa = g(sa)
                sg["window_um"] = [nsa, r6(nsa + (sb - sa))]
            nmap += 1
        else:
            ewn += 1
    rep["ports_ns_mapped"], rep["ports_ew_kept"] = nmap, ewn
    io_moved = pg_moved = stretched = 0
    for io in plan["die"].get("io", []):
        if "rect_um" in io:
            lo, y0, hi, y1 = io["rect_um"]
            na, nb = g(lo), g(hi, True)
            stretched += abs((nb - na) - (hi - lo)) > 1e-4
            io["rect_um"] = [na, y0, nb, y1]
            io_moved += 1
    for d in plan["die"].get("pg", {}).get("domains", []):
        for holder in (d, d.get("bumps") or {}):
            if FS.numlist(holder.get("rect_um"), (4,)):
                lo, y0, hi, y1 = holder["rect_um"]
                na, nb = g(lo), g(hi, True)
                stretched += abs((nb - na) - (hi - lo)) > 1e-4
                holder["rect_um"] = [na, y0, nb, y1]
                pg_moved += 1
    rep["die_io_moved"], rep["pg_rects_moved"], rep["die_rects_stretched"] = io_moved, pg_moved, stretched
    sp = plan["clock"]["spine"]
    old_root = list(sp["root_um"])
    sp["root_um"] = [g(old_root[0]), old_root[1]]
    rep["clock_root"] = [old_root, sp["root_um"]]
    # ---- geometry self-gates
    names = sorted(parts)
    rects = {n: (parts[n]["origin_um"][0], parts[n]["origin_um"][1], parts[n]["origin_um"][0] + pt[parts[n]["type"]]["outline_um"][0],
                 parts[n]["origin_um"][1] + pt[parts[n]["type"]]["outline_um"][1]) for n in names}
    for n, r in rects.items():
        if r[0] < -EPS or r[2] > newW + EPS or r[3] > H0 + EPS:
            viol.append(f"{n} outside die {r}")
    xs = sorted(rects.items(), key=lambda kv: kv[1][0])
    for i, (n1, ra) in enumerate(xs):
        for n2, rb in xs[i + 1:]:
            if rb[0] >= ra[2] - EPS:
                break
            if ra[1] < rb[3] - EPS and rb[1] < ra[3] - EPS:
                viol.append(f"overlap {n1} {n2}")

    def abut(P_, T_):
        out = set()
        rr = {n: (q["origin_um"][0], q["origin_um"][1], q["origin_um"][0] + T_[q["type"]]["outline_um"][0], q["origin_um"][1] + T_[q["type"]]["outline_um"][1]) for n, q in P_.items()}
        ks = sorted(rr)
        for i, x in enumerate(ks):
            for y in ks[i + 1:]:
                ra, rb = rr[x], rr[y]
                if ((abs(ra[2] - rb[0]) < 1e-3 or abs(rb[2] - ra[0]) < 1e-3) and ra[1] < rb[3] - 1e-3 and rb[1] < ra[3] - 1e-3) or \
                   ((abs(ra[3] - rb[1]) < 1e-3 or abs(rb[3] - ra[1]) < 1e-3) and ra[0] < rb[2] - 1e-3 and rb[0] < ra[2] - 1e-3):
                    out.add((x, y))
        return out
    b0 = abut({p["name"]: p for p in base["partitions"]}, base["partition_types"])
    b1 = abut(parts, pt)
    rep["abutting_pairs"] = [len(b0), len(b1)]
    if b0 - b1:
        viol.append(f"{len(b0 - b1)} abutting pairs lost their abutment: {sorted(b0 - b1)[:4]}")
    out = R.content_outside(plan, base, gtypes)
    if out:
        viol.append(f"content outside outline: {json.dumps(out)[:300]}")
    for tn in gtypes:
        a_, b_ = base["partition_types"][tn].get("hard_cores") or [], pt[tn].get("hard_cores") or []
        for c, d in zip(a_, b_):
            want = round(sum(amt for xt, amt in tlist[tn] if c["origin_um"][0] >= (xt - 1e-3 if xt >= old_types[tn]["outline_um"][0] - EPS else (-1e-4 if xt <= EPS else xt))), 4)
            if abs(round(d["origin_um"][0] - c["origin_um"][0], 4) - want) > 1e-3:
                viol.append(f"{tn}: core {c['inst']} shift {round(d['origin_um'][0] - c['origin_um'][0], 4)} != {want}")
                break
    others = [k for k in base["partition_types"] if k not in gtypes and base["partition_types"][k] != pt[k]]
    if others:
        viol.append(f"other types changed: {others[:5]}")
    bp = {q["id"]: q for q in base["ports"]}
    ew = [q["id"] for q in plan["ports"] if q["face"] in ("E", "W") and q.get("window_um") != bp[q["id"]].get("window_um")]
    if ew:
        viol.append(f"{len(ew)} E/W windows changed")
    # ---- station re-fit + monitor relays (as rows_kv_hgstrip)
    hops_before = R.new_hop_overs(base, plan, 405.0)
    rep["hops_over_after_shift"] = len(hops_before)
    if os.environ.get("KV_PCGROW_FIT", "1") != "0" and hops_before:
        grown_parts = {n: pt[parts[n]["type"]] for n in claims}
        H.refit_insert(plan, base, grown_parts, rep, R, S)
    rep["hops_over_final"] = R.new_hop_overs(base, plan, 405.0)
    rep["stations_over_new"] = R.new_station_overs(base, plan, 405.0)
    rep["station_in_core_new"] = R.stations_in_core(plan, base)
    rep["die_relays_stale"] = R.drop_stale_die_relays(plan)
    if rep["hops_over_final"]:
        viol.append(f"{len(rep['hops_over_final'])} lanes over 405 um after the re-fit")
    rep["band_reach"], brv = band_reach_gate(base, plan, gtypes, base_windows)
    viol += brv
    try:
        import reach_relay_plan as RRP
        import reset_tree as RT
        Pm = S.Plan(plan)
        ln = plan["clock"]["landing_network"]
        if (ln.get("start_tree") or {}).get("provider") is None:
            unpl = []
            reset_n = 0                      # the stack row before this one (hgstrip) already placed monitor relays: re-derive them on the grown frame
            for e_ in ln["edges"]:
                if e_["id"].startswith("cland_mon_") and e_.get("relays"):
                    e_.pop("relays")
                    reset_n += 1
            rep["monitor_relay_edges_reset"] = reset_n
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
            sc = Path.cwd() / sc
        side = json.loads(sc.read_text())
        rep["sidecar_collector_geometry"] = collector_piecewise(side, gtypes, fx)
        rep["sidecar_regions"], sv = H.map_sidecar_regions(MapLike, side, plan, base)
        rep["sidecar_regions"]["sidecar"] = str(sc)
        viol += sv
        if not viol:
            real = sc.resolve()
            if not real.is_relative_to(Path.cwd().resolve().parent):
                raise SystemExit(f"{real} lies outside the gate out dir {Path.cwd().resolve().parent}; the gate must run on a private fork")
            tmp = real.with_name(real.name + f".{os.getpid()}.tmp")
            tmp.write_text(json.dumps(side, separators=(",", ":")) + "\n")
            os.replace(tmp, real)
    serr = S.validate_structure(plan)
    rep["validate_structure_errors"] = serr[:10]
    if serr:
        viol.append(f"schema.validate_structure: {len(serr)} errors: {serr[:3]}")
    Path(pout).write_text(json.dumps(plan, indent=1))
    rep.update(die_old=[W0, H0], die_new=[newW, H0], die_growth_x=r6(newW - W0), violations=viol)
    Path(report).write_text(json.dumps(rep, indent=1, default=str))
    print("KV_PCGROW", json.dumps({k: v for k, v in rep.items() if k not in ("type_shift_counts", "partitions_grown", "hops_over_final", "grown_types")}, default=str)[:3000])
    if viol:
        raise SystemExit("KV_PCGROW SELF-GATE FAIL: " + "; ".join(viol[:12]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
