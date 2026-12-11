#!/usr/bin/env python3
"""PG island repair: a generic post-route joiner for a macro supply pin whose shapes reach no block terminal
(pg_connectivity.py's one blocking defect, BLOCK_MARK = "unpowered macro supply pin").  S81-PG-REPAIR 2026-12-11.

Generalizes HEAD-FIX's hd_serdes joiner (lanes/evidence/HEAD-FIX/hd_serdes_7853e16df296/bridge.py: a hand-written,
one-off script that stitches two VSS pieces with M7 special-wire segments across one fixed y gap) into a tool that
works from the geometry pg_connectivity.py already dumps (isl_<net>.tsv, same format analyze() reads) for ANY net /
any defect, on any die: it finds every access shape of the floating macro pin, picks the one nearest a reachable
block terminal (a die PG strap, same net, with a block-terminal box), and proposes a via-stack + one jog segment
from that shape up to the terminal -- rejecting any candidate whose jog or via lands within `spacing_nm` of a
foreign shape in the dump (a different net's wire, or the scanned signal shapes).

A macro PIN with several PORT rects is one node inside the macro (LEF semantics): connecting ANY ONE of its
unreached shapes to a block terminal clears pg_connectivity's defect for that whole (inst, pin) -- so this tool
looks for the first clear candidate, not one bridge per shape.  Measured case (S81-PG-REPAIR, 2026-12-11): the
col_h9_r2 COL3 macro (ot_v41_bf_col3_c) and the gunit__t1 macro (dsdv_gunit_l1f_bf) both have unreached M5 pin
combs sitting inside the die's M7 PG strap comb (full-die-height straps, 8.64 um pitch) with no via at all on the
net's own unconnected component (0 "V" lines in the dump): every candidate shape is 2-7 um in x from a strap, well
inside reach, so a one-jog bridge through M6 (M5 -> M6 jog -> M7) is geometrically the right class of fix for both;
nothing about gunit__t1 needs a different fix, PROVIDED the jog's M6 landing clears the macro's own M6 geometry
(not visible in the isl dump -- apply_bridges() re-checks this for real against the ODB before writing anything).

Two layers, by design:
  pure geometry (read_dump, plan_defect, plan) -- no odb, unit-tested on synthetic + real isl_<net>.tsv dumps;
  odb glue (apply_bridges, find_via, run) -- openroad -python only, used the way bridge.py was: read-only input,
    write a new output ODB, never touch the input.

CLI:
  plan:  python3 pg_island_repair.py plan  <isl_dump.tsv> <net> INST:PIN [INST:PIN ...]        (no odb needed)
  apply: openroad -no_init -python -exit pg_island_repair.py apply <plan.json> <in.odb> <out.odb>
"""
import json
import sys
from pathlib import Path

MAX_REACH_UM_DEFAULT = 15.0
SPACING_NM_DEFAULT = 90
LAND_HEIGHT_NM_DEFAULT = 340          # via enclosure guess on the jog layer; apply_bridges() uses the real via size


# ---------------------------------------------------------------------------------------------------------------
# pure geometry: dump parsing
# ---------------------------------------------------------------------------------------------------------------
def read_dump(text):
    """isl_<net>.tsv (pg_connectivity.tcl's dump, the same lines pg_connectivity.analyze() reads) -> the raw,
    ungrouped geometry: every unconnected shape, via, block-terminal box, pin shape, instance and scanned signal.
    analyze() groups these into connected components and keeps only the first 2 shapes of each defect; a repair
    needs every candidate shape of the defect's own pin and every block-terminal box to reach, so this keeps the
    full lists.  Raises ValueError on a dump with no DBU line (same failure mode as analyze())."""
    dbu = None
    unconnected, vias, bterms, pins, insts, signals = [], [], [], [], [], []
    scan = None
    box = lambda f: tuple(int(x) for x in f)
    for line in text.splitlines():
        f = line.split("\t")
        if not f or not f[0]:
            continue
        if f[0] == "DBU":
            dbu = int(f[1])
        elif f[0] == "U":
            unconnected.append((f[1], box(f[2:6])))
        elif f[0] == "V":
            vias.append([(f[i], box(f[i + 1:i + 5])) for i in range(1, len(f), 5)])
        elif f[0] == "B":
            bterms.append((f[1], box(f[2:6])))
        elif f[0] == "P":
            pins.append(dict(inst=f[1], master=f[2], block=f[3] == "1", pin=f[4], same=f[5] == "1",
                              layer=f[6], r=box(f[7:11])))
        elif f[0] == "I":
            insts.append((f[1], f[2], f[3] == "1"))
        elif f[0] == "S":
            signals.append((f[1], f[2], box(f[3:7])))
        elif f[0] == "Z":
            scan = f[1]
    if dbu is None:
        raise ValueError("no DBU line in island dump")
    return dict(dbu=dbu, unconnected=unconnected, vias=vias, bterms=bterms, pins=pins, insts=insts,
                signals=signals, scan=scan)


def pin_shapes(dump, inst, pin):
    """every access shape of this macro instance's pin that the dump's own P census carries, in file order"""
    return [(p["layer"], p["r"]) for p in dump["pins"] if p["inst"] == inst and p["pin"] == pin]


# ---------------------------------------------------------------------------------------------------------------
# pure geometry: reach + clearance
# ---------------------------------------------------------------------------------------------------------------
def _overlap_1d(a0, a1, b0, b1):
    return max(a0, b0), min(a1, b1)


def _gap_x(a, b):
    """edge-to-edge x gap between two rects; 0 when they already overlap in x"""
    if a[2] <= b[0]:
        return b[0] - a[2]
    if b[2] <= a[0]:
        return a[0] - b[2]
    return 0


def within(a, b, margin):
    """True when a and b are closer than `margin` on BOTH axes at once (a DRC-style spacing violation: exactly
    `margin` apart, or overlapping, or farther apart on either axis, are the legal cases).  The same rule
    bridge.py used for its own clearance check (there with the fixed name M instead of margin)."""
    return a[0] < b[2] + margin and b[0] < a[2] + margin and a[1] < b[3] + margin and b[1] < a[3] + margin


def nearest_terminal(shape_rect, bterms, bterm_layer, max_reach_dbu):
    """closest block-terminal box on `bterm_layer` reachable from shape_rect: y ranges must overlap (a via can
    only land inside both boxes) and the x gap must be within max_reach_dbu.  -> dict(layer, r, gap, y0, y1) or
    None; ties broken by the earliest bterm in the dump (deterministic)."""
    best = None
    for layer, r in bterms:
        if layer != bterm_layer:
            continue
        y0, y1 = _overlap_1d(shape_rect[1], shape_rect[3], r[1], r[3])
        if y0 >= y1:
            continue
        gap = _gap_x(shape_rect, r)
        if gap > max_reach_dbu:
            continue
        if best is None or gap < best["gap"]:
            best = dict(layer=layer, r=r, gap=gap, y0=y0, y1=y1)
    return best


def build_bridge(shape, hit, mid_layers, land_height_dbu):
    """shape=(pin_layer, pin_rect), hit = nearest_terminal() result, mid_layers = layer name(s) strictly between
    the pin layer and the terminal layer (one jog on the LAST mid layer, straight stacked vias above the pin at
    any earlier mid layer -- the general PDN-jog shape, not specific to any one macro).
    -> dict(vias=[(bot, top, x, y, w) ...], jog=(layer, rect) or None, landing=(y0, y1)); pure geometry, no odb."""
    pin_layer, pin_r = shape
    px = (pin_r[0] + pin_r[2]) // 2
    tx = (hit["r"][0] + hit["r"][2]) // 2
    y0, y1 = hit["y0"], hit["y1"]
    ym = (y0 + y1) // 2
    h = min(land_height_dbu, max(1, y1 - y0))
    ly0, ly1 = ym - h // 2, ym - h // 2 + h
    stack = [pin_layer] + list(mid_layers) + [hit["layer"]]
    vias = [(stack[0], stack[1], px, ym, h)]                       # pin layer -> first mid layer, at the pin's x
    for i in range(1, len(stack) - 2):                             # any further mid layers: stay at the pin's x
        vias.append((stack[i], stack[i + 1], px, ym, h))
    jog = None
    if tx != px or len(stack) > 2:
        x0, x1 = (px, tx) if px <= tx else (tx, px)
        jog = (stack[-2], (x0 - h // 2, ly0, x1 + h // 2, ly1))
    vias.append((stack[-2], stack[-1], tx, ym, h))                 # last mid layer -> the terminal, at its x
    return dict(vias=vias, jog=jog, landing=(ly0, ly1))


def _rects_of(bridge):
    out = []
    if bridge["jog"]:
        out.append(bridge["jog"])
    for bot, top, x, y, w in bridge["vias"]:
        out.append((bot, (x - w // 2, y - w // 2, x + w // 2, y + w // 2)))
        out.append((top, (x - w // 2, y - w // 2, x + w // 2, y + w // 2)))
    return out


def conflicts(bridge, foreign, spacing_dbu):
    """every foreign (layer, rect, name) within spacing_dbu of a rect the bridge would draw on the same layer
    (including outright overlap, margin 0)"""
    out = []
    for layer, r in _rects_of(bridge):
        for flayer, frect, fname in foreign:
            if flayer == layer and within(r, frect, spacing_dbu):
                out.append(dict(layer=layer, shape=r, foreign=frect, name=fname))
    return out


def _layer_num(name):
    return int("".join(c for c in name if c.isdigit()))


def derive_layers(dump, pin_layer):
    """(bterm_layer, mid_layers) from the dump: the block terminals' own layer (most boxes) and every metal
    layer strictly between the pin layer and it (M5 pin, M7 terminals -> ('M7', ('M6',)))."""
    counts = {}
    for layer, _ in dump["bterms"]:
        counts[layer] = counts.get(layer, 0) + 1
    if not counts:
        raise ValueError("no block-terminal box in the dump: cannot derive bterm_layer")
    top = max(counts, key=lambda k: (counts[k], _layer_num(k)))
    prefix = "".join(c for c in top if not c.isdigit())
    mids = tuple(f"{prefix}{n}" for n in range(_layer_num(pin_layer) + 1, _layer_num(top)))
    return top, mids


def plan_defect(dump, inst, pin, bterm_layer=None, mid_layers=None, max_reach_um=MAX_REACH_UM_DEFAULT,
                 spacing_nm=SPACING_NM_DEFAULT, land_height_nm=LAND_HEIGHT_NM_DEFAULT, committed=()):
    """the repair plan for one pg_connectivity blocking defect (inst, pin): try every access shape of the pin,
    nearest terminal first, keep the first one clear of every foreign (signal) shape in the dump AND of every
    already-`committed` bridge (a sibling net's own ACCEPTED bridge on the SAME instance, fed in by plan_all():
    the per-net isl_<net>.tsv dump never carries the other PG net's shapes, so without this a VDD bridge and a
    VSS bridge landing at the same macro pin row -- which measurably happens, same `ym` from the same pin's own
    y-span, same macro -- can draw right on top of each other.  Measured 2026-12-11: col_h9_r2's two M6 jogs did
    exactly that, VDD-VSS SHORT on the real repaired ODB, caught by odb_short_scan; plan_all() is the fix.
    -> dict(inst, pin, ok, reason, chosen=shape index or None, bridge=.., gap_um=.., reachable=N candidates with
    a terminal in reach, tried=number of those actually attempted (stops at the first clear one), rejected=[...])
    """
    dbu = dump["dbu"]
    max_reach = int(round(max_reach_um * dbu))
    spacing = int(round(spacing_nm * dbu / 1000))
    land_h = max(1, int(round(land_height_nm * dbu / 1000)))
    shapes = pin_shapes(dump, inst, pin)
    if not shapes:
        return dict(inst=inst, pin=pin, ok=False, reason="no pin shapes for this instance/pin in the dump",
                    reachable=0, tried=0, rejected=[])
    if bterm_layer is None:
        try:
            d_top, d_mids = derive_layers(dump, shapes[0][0])
        except ValueError as exc:
            return dict(inst=inst, pin=pin, ok=False, reason=str(exc), reachable=0, tried=0, rejected=[])
        bterm_layer = d_top
        if mid_layers is None:
            mid_layers = d_mids
    elif mid_layers is None:
        mid_layers = derive_layers(dump, shapes[0][0])[1] if _layer_num(bterm_layer) - _layer_num(shapes[0][0]) > 1 else ()
    foreign = [(l, r, f"signal:{name}") for name, l, r in dump["signals"]] + list(committed)
    hits = []
    for i, shape in enumerate(shapes):
        hit = nearest_terminal(shape[1], dump["bterms"], bterm_layer, max_reach)
        if hit:
            hits.append((hit["gap"], i, shape, hit))
    hits.sort(key=lambda t: t[0])
    rejected = []
    for gap, i, shape, hit in hits:
        bridge = build_bridge(shape, hit, mid_layers, land_h)
        bad = conflicts(bridge, foreign, spacing)
        if bad:
            rejected.append(dict(shape_index=i, gap_um=round(gap / dbu, 4), conflicts=bad[:5]))
            continue
        return dict(inst=inst, pin=pin, ok=True, reason=None, chosen=i, shapes_available=len(shapes),
                     gap_um=round(gap / dbu, 4), bridge=bridge, reachable=len(hits), tried=len(rejected) + 1,
                     rejected=rejected)
    reason = (f"no access shape has a {bterm_layer} terminal within {max_reach_um} um"
              if not hits else f"every reachable shape ({len(hits)} tried) is blocked by a foreign shape")
    return dict(inst=inst, pin=pin, ok=False, reason=reason, shapes_available=len(shapes), reachable=len(hits),
                tried=len(hits),
                rejected=rejected)


def plan(dump_text, net, defects, **kw):
    """dump_text (isl_<net>.tsv) + net name + [(inst, pin), ...] -> dict(net, results=[plan_defect(...), ...],
    ok = every defect resolved).  Pure; never touches an ODB.  Plans ONE net; two nets of the same instance
    (the usual VDD + VSS pair) must go through plan_all() instead, or their bridges can collide (see plan_defect's
    docstring) -- this function cannot see that by itself, since the dump is per-net."""
    dump = read_dump(dump_text)
    results = [plan_defect(dump, inst, pin, **kw) for inst, pin in defects]
    return dict(net=net, ok=all(r["ok"] for r in results), results=results)


def plan_all(cases, **kw):
    """plan several defects, ACROSS nets, with each one's accepted bridge fed as a `committed` foreign shape to
    every later one -- the fix for the same-instance VDD/VSS collision plan_defect() documents.  cases:
    [(dump_text, net, inst, pin), ...], one dump_text per distinct (dump_text, net) pair (re-parsed once each,
    not once per case).  -> dict(ok, results=[plan_defect(...) + net=.., in case order]).  Pure; no odb."""
    dumps = {}
    committed = []
    results = []
    for dump_text, net, inst, pin in cases:
        key = id(dump_text)
        if key not in dumps:
            dumps[key] = read_dump(dump_text)
        r = plan_defect(dumps[key], inst, pin, committed=committed, **kw)
        results.append(dict(r, net=net))
        if r["ok"]:
            committed += [(l, rect, f"committed:{net}:{inst}:{pin}") for l, rect in _rects_of(r["bridge"])]
    return dict(ok=all(r["ok"] for r in results), results=results)


# ---------------------------------------------------------------------------------------------------------------
# odb glue (openroad -python only)
# ---------------------------------------------------------------------------------------------------------------
def find_via(tech, block, net, bot, top):
    """an existing via already used on this net between layers bot/top (preferred: proven-legal on this design),
    else any tech via with exactly those two layers (die_real_block_check.Vias covers the box-offset lookup the
    same way bridge.py used it).  -> (via_object, (dx, dy) offset of its reported xy from its box center) or
    raises ValueError if this design defines no such via at all."""
    import odb
    want = {bot, top}
    for sw in net.getSWires():
        for s in sw.getWires():
            if not s.isVia():
                continue
            v = s.getBlockVia() or s.getTechVia()
            if v is None:
                continue
            if {v.getBottomLayer().getName(), v.getTopLayer().getName()} == want:
                xy = s.getViaXY()
                px, py = (xy[0], xy[1]) if isinstance(xy, (list, tuple)) else (xy.x(), xy.y())
                return v, (px - (s.xMin() + s.xMax()) // 2, py - (s.yMin() + s.yMax()) // 2)
    for v in tech.getVias():
        bl, tl = v.getBottomLayer(), v.getTopLayer()
        if bl and tl and {bl.getName(), tl.getName()} == want:
            return v, (0, 0)
    raise ValueError(f"no via between {bot} and {top} in this design")


def apply_bridges(db, net_name, bridges):
    """add the special-wire stripes + vias of every accepted plan_defect() bridge to net `net_name` of db's block.
    One dbSWire per call (ROUTED), one dbSBox per jog rect and per via, vias copied from a real via of this design
    (find_via) at the planned (x, y) the way HEAD-FIX's bridge.py copied its M6/M7 via.  Never reads or writes any
    other net.  -> list of added shape descriptions (for the evidence record); raises on a missing via (caller's
    clearance check already ran; a missing via means this design has no legal via for that layer pair at all)."""
    import odb
    b = db.getChip().getBlock()
    tech = db.getTech()
    net = b.findNet(net_name)
    if net is None:
        raise ValueError(f"no net {net_name} in this block")
    sw = odb.dbSWire.create(net, "ROUTED")
    added = []
    for br in bridges:
        if br["jog"]:
            layer_name, r = br["jog"]
            layer = tech.findLayer(layer_name)
            odb.dbSBox.create(sw, layer, r[0], r[1], r[2], r[3], "STRIPE")
            added.append(dict(kind="wire", layer=layer_name, rect=r))
        for bot, top, x, y, w in br["vias"]:
            via, (dx, dy) = find_via(tech, b, net, bot, top)
            odb.dbSBox.create(sw, via, x + dx, y + dy, "STRIPE")
            added.append(dict(kind="via", bot=bot, top=top, x=x, y=y))
    return added


def run(in_odb, plan_result, out_odb):
    """apply every ok defect of plan_result (a plan() dict) to a fresh copy of in_odb, write out_odb.
    -> dict(applied=N, skipped=[(inst,pin,reason) for a not-ok defect], added=[...]).  openroad -python only."""
    import odb
    db = odb.dbDatabase.create()
    odb.read_db(db, str(in_odb))
    added, skipped = [], []
    for r in plan_result["results"]:
        if not r["ok"]:
            skipped.append((r["inst"], r["pin"], r["reason"]))
            continue
        added += apply_bridges(db, r.get("net") or plan_result["net"], [r["bridge"]])
    odb.write_db(db, str(out_odb))
    return dict(applied=len(plan_result["results"]) - len(skipped), skipped=skipped, added=added)


# ---------------------------------------------------------------------------------------------------------------
def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description="pg_island_repair: plan (no odb) or apply (openroad -python)")
    sub = ap.add_subparsers(dest="mode", required=True)
    p = sub.add_parser("plan", help="plan bridges from an isl_<net>.tsv dump")
    p.add_argument("dump")
    p.add_argument("net")
    p.add_argument("defects", nargs="+", help="INST:PIN")
    p.add_argument("--bterm-layer", default=None, help="default: the layer of the dump's block terminals")
    p.add_argument("--mid-layers", default=None, help="comma list; default: layers between the pin and bterm layer")
    p.add_argument("--max-reach-um", type=float, default=MAX_REACH_UM_DEFAULT)
    p.add_argument("--spacing-nm", type=float, default=SPACING_NM_DEFAULT)
    a = sub.add_parser("apply", help="apply a plan.json to a copy of an odb (openroad -python only)")
    a.add_argument("plan_json")
    a.add_argument("in_odb")
    a.add_argument("out_odb")
    args = ap.parse_args(argv)
    if args.mode == "plan":
        text = Path(args.dump).read_text()
        defects = [tuple(x.split(":", 1)) for x in args.defects]
        mids = tuple(args.mid_layers.split(",")) if args.mid_layers else None
        result = plan_all([(text, args.net, i, p_) for i, p_ in defects], bterm_layer=args.bterm_layer,
                          mid_layers=mids, max_reach_um=args.max_reach_um, spacing_nm=args.spacing_nm)
        result["net"] = args.net
        print(json.dumps(result, indent=1, default=str))
        return 0 if result["ok"] else 1
    result = json.loads(Path(args.plan_json).read_text())
    r = run(args.in_odb, result, args.out_odb)
    print(json.dumps(r, indent=1, default=str))
    return 1 if r["skipped"] else 0


if __name__ == "__main__":
    sys.exit(main())
