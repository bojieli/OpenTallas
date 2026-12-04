#!/usr/bin/env python3
"""Die PDN by construction (DIECOMP/PDN).  Connectivity only: no IR / EM.

Everything is read from the plan and the types' abstract LEFs; no die coordinate is typed here.
  * PG domains are an attribute of the TYPE: a type with a second power pin (e.g. VDDPHY) next to VDD is "mixed";
    its secondary domain is the bbox of that pin's shapes in the type frame, placed with every instance.  The grid of
    the domain is the plan's existing domain grid (electrical sizing stays where it was decided).
  * pdngen gives a hard instance ONE voltage domain, so the native macro grid of a mixed instance cannot connect both
    supplies (HEAD: hd_serdes core VDD had no die via).  And a region box lying wholly inside any hard instance gets
    no shapes (PDN-0232 / 0233; measured with and without a macro grid).  So mixed instances are PARKED outside the
    die while pdngen builds the region straps (their M8 / M9 obstructions stand in as dbObstructions), then restored,
    and every supply pin gets explicit VIA78 contacts (pg_regions.PIN_VIAS_TCL).
  * Die VSS is ONE metal component by construction: pdngen joins no two region grids, so at every region edge (core /
    PHY and between regions of one kind) explicit VSS straps (M9 across horizontal edges, M8 across vertical ones)
    join facing VSS stripes; no instance pin is relied on.
    The pass fails when the die metal with all instances removed has more than one VSS component, or when a possible
    crossing has no tie.  Ties are drawn by ot_pg_connect_pins after pdngen.
  * The text is composed by the existing generator path (die_trial.psm_pdn_tcl -> pg_regions.pdn_tcl +
    PARTS_BY_REGION_TCL); nothing is forked.  Two substitutions that belong in those functions are applied here and
    fail loudly if their anchor moves.

  pdn.py --plan plan_pg.json --lef ... --check pdn.tcl          (die VSS one component with all instances removed)
  pdn.py --plan P.json --lef MODULE=a.lef ... [--mode park|kit] [--window x0 y0 x1 y1] [--keep INST_TYPE ...] --out DIR
"""
import argparse, copy, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "die_plan"))
import pg_union as U           # noqa: E402  (LEF reader + placement)
import die_trial as T          # noqa: E402
import pg_regions as G         # noqa: E402

GROUND = "VSS"
ANCHOR = '      if {[[$ot_i getMaster] getType] ne "BLOCK"} continue\n'
TIE_MIN_W = 0.4                # um, least cross overlap of the two stripes a tie joins
TIE_GAP = 69.12                # um, largest end-to-end gap bridged (two core M9 pitches; as infra_pg_domains.stitch_tcl)
TIE_EXT = 40.0                 # um, tie overlap into each stripe (pdngen trims stripe ends back to their last via)
PHASE = 34.56                  # window origins are multiples of this: every plan strap lattice keeps its die phase


def type_pg(lef):
    """-> {pin: [(layer, rect)]} supply pins of one LEF."""
    out = {}
    for pin, layer, r, _ in lef["pins"]:
        out.setdefault(pin, []).append((layer, r))
    return out


def pg_types(plan, lefs):
    """per type with an abstract: supply nets; mixed types get their secondary domain boxes (type frame)."""
    out = {}
    for t, v in plan["partition_types"].items():
        lef = lefs.get(v.get("module")) or lefs.get(t)
        if lef is None:
            continue
        pins = type_pg(lef)
        sec = sorted(p for p in pins if p not in ("VDD", GROUND))
        dom = {}
        for p in sec:
            rs = [r for _, r in pins[p]]
            dom[p] = [min(r[0] for r in rs), min(r[1] for r in rs), max(r[2] for r in rs), max(r[3] for r in rs)]
        for p, box in dom.items():
            low = [r for _, r in pins.get("VDD", []) if r[0] < box[2] and box[0] < r[2] and r[1] < box[3] and box[1] < r[3]]
            if low:
                raise ValueError(f"{t}: {len(low)} VDD pin shapes lie inside the {p} box {box}; the abstract has no "
                                 "separable PHY footprint")
        out[t] = dict(nets=sorted(pins), secondary=sec, domains=dom, mixed=bool(sec and "VDD" in pins),
                      lef=lef)
    return out


def placed(p, lef, r):
    return list(U.place(r, p["origin_um"][0], p["origin_um"][1], lef["w"], lef["h"], p.get("orient", "R0")))


def die_domains(plan, types):
    """the plan's die.pg.domains replaced by one domain per instance and secondary net, derived from the type."""
    old = plan["die"]["pg"].get("domains", [])
    grids = {}
    for d in old:
        grids.setdefault(d["nets"][0], set()).add(json.dumps(d["grid"], sort_keys=True))
    out = []
    for p in plan["partitions"]:
        t = types.get(p["type"])
        if not t:
            continue
        for net, box in t["domains"].items():
            g = grids.get(net, set())
            if len(g) != 1:
                raise ValueError(f"net {net}: the plan must hold exactly one domain grid, found {len(g)}")
            out.append(dict(name=f"{net.lower()}_{p['name']}", nets=[net, GROUND],
                            rect_um=[round(v, 3) for v in placed(p, t["lef"], box)], grid=json.loads(next(iter(g)))))
    return out


class Shim:
    """what die_trial.psm_pdn_tcl reads from a plan."""

    def __init__(self, plan):
        self.die = plan["die"]
        self.W, self.H = plan["die"]["outline_um"]
        self.parts = {p["name"]: p for p in plan["partitions"]}
        self.types = plan["partition_types"]

    def rect(self, n):
        p = self.parts[n]
        w, h = self.types[p["type"]]["outline_um"]
        return [p["origin_um"][0], p["origin_um"][1], p["origin_um"][0] + w, p["origin_um"][1] + h]


def explicit_loads(plan, types):
    """explicit pin contacts of the mixed instances: [{inst, pin, net, rects (die um, M7)}]."""
    loads = []
    for p in plan["partitions"]:
        t = types.get(p["type"])
        if not t or not t["mixed"]:
            continue
        for pin, shapes in type_pg(t["lef"]).items():
            rects = [[round(v, 4) for v in placed(p, t["lef"], q)] for layer, q in shapes if layer == "M7"]
            if rects:
                loads.append(dict(inst=p["name"], pin=pin, net=pin, rects=rects))
    return loads


def die_metal(plan, lefs):
    """die straps as pdngen makes them (pg_regions.region_model), cut by every instance's M8 / M9 obstructions,
    as [(net, layer, rect um, region name)], plus the obstructions."""
    die = plan["die"]
    W, H = die["outline_um"]
    obs = []
    for p in plan["partitions"]:
        lef = lefs.get(plan["partition_types"][p["type"]].get("module")) or lefs.get(p["type"])
        if lef is None:
            continue
        for lay in ("M8", "M9"):
            obs += [(lay, placed(p, lef, r)) for r in lef["obs"].get(lay, ())]
    regs = [(n, [v / G.DBU for v in r]) for n, r, _, _, _ in G.plan_regions(die)]
    straps = []
    for net, lay, x0, y0, x1, y1 in G.region_model(G.plan_regions(die), (0, 0, G._d(W), G._d(H))):
        r = (x0 / G.DBU, y0 / G.DBU, x1 / G.DBU, y1 / G.DBU)
        cx, cy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
        name = next(n for n, (a, b, c, d) in regs if a <= cx <= c and b <= cy <= d)
        straps.append((net, lay, r, name))
    straps, _ = U.cut_straps(straps, obs)
    return straps, obs


class Bins:
    """rects of one layer binned on their narrow axis."""

    def __init__(self, ax, rects):
        self.ax, self.b = ax, {}
        for r, q in rects:
            for k in range(int(r[ax] // 20), int(r[ax + 2] // 20) + 1):
                self.b.setdefault(k, []).append((r, q))

    def near(self, lo, hi):
        seen = {}
        for k in range(int(lo // 20), int(hi // 20) + 1):
            for r, q in self.b.get(k, ()):
                seen[(r, q)] = None
        return seen


def vss_ties(straps, obs):
    """-> sorted [(layer, x0, y0, x1, y1)]: one VSS tie wherever a VSS stripe faces a VSS stripe of ANOTHER region
    across a region edge on the same layer (core / PHY edges and the seams between two regions of one kind: pdngen
    joins neither), and no other net and no obstruction of that layer lies under the tie."""
    out = set()
    for layer, ax in (("M9", 0), ("M8", 1)):        # ax = cross axis, al = along axis
        al = 1 - ax
        mine = Bins(ax, [(r, g) for n, lay, r, g in straps if n == GROUND and lay == layer])
        block = Bins(ax, [(r, None) for n, lay, r, g in straps if n != GROUND and lay == layer]
                     + [(tuple(r), None) for lay, r in obs if lay == layer])
        for n, lay, p, g in straps:
            if n != GROUND or lay != layer:
                continue
            near = [(c[al] - p[al + 2], c, h) for c, h in mine.near(p[ax], p[ax + 2])
                    if min(c[ax + 2], p[ax + 2]) - max(c[ax], p[ax]) >= TIE_MIN_W - U.EPS and c[al] >= p[al + 2] - U.EPS]
            if not near:
                continue
            gap, c, h = min(near)
            if h == g or gap > TIE_GAP:
                continue
            w0, w1 = max(c[ax], p[ax]), min(c[ax + 2], p[ax + 2])
            a, b = max(p[al], p[al + 2] - TIE_EXT), min(c[al + 2], c[al] + TIE_EXT)
            r = (w0, a, w1, b) if layer == "M9" else (a, w0, b, w1)
            if any(q[0] < r[2] + U.OBS_SPACE - U.EPS and r[0] - U.OBS_SPACE + U.EPS < q[2] and
                   q[1] < r[3] + U.OBS_SPACE - U.EPS and r[1] - U.OBS_SPACE + U.EPS < q[3]
                   for q, _ in block.near(r[ax] - U.OBS_SPACE, r[ax + 2] + U.OBS_SPACE)):
                continue
            out.add((layer,) + tuple(round(v, 3) for v in r))
    return sorted(out)


def check_vss(plan, lefs, ties, metal=None):
    """die VSS with all instances removed -> dict(components, ties, missing): missing = possible crossings without
    their tie.  Union-find only (pg_union.run on straps + ties, no pins)."""
    straps, obs = metal or die_metal(plan, lefs)
    missing = sorted(set(vss_ties(straps, obs)) - {tuple(q) for q in ties})
    extra = [(GROUND, q[0], tuple(q[1:]), "tie") for q in ties]
    rep = U.run(dict(plan, partitions=[]), {}, straps + extra)
    sizes = rep["component_sizes"].get(GROUND, dict(count=0, largest=[]))
    others = {n: rep["component_sizes"][n]["count"] for n in rep["component_sizes"] if n != GROUND}
    return dict(components=sizes["count"], largest=sizes["largest"], ties=len(ties), missing=missing, other_nets=others)


def tie_tcl(ties):
    return ("set ot_pg_vss_ties {\n" + "".join("  {%s %.3f %.3f %.3f %.3f}\n" % q for q in ties) + "}\n" if ties
            else "set ot_pg_vss_ties {}\n")


PARK_TCL = r"""
# PARK: the mixed instances leave the die while pdngen runs (its M8 / M9 obstructions stay as dbObstructions);
# ot_pg_connect_pins (call it right after pdngen) restores them and then makes the explicit pin vias.
set ot_pg_parked {}
set ot_pg_park_obs {}
set ot_k 0
foreach ot_n $ot_mixed {
  set ot_i [$b findInst $ot_n]
  if {$ot_i eq "NULL"} { error "OT_PG_PARK no instance $ot_n" }
  lassign [$ot_i getLocation] ot_x ot_y
  set ot_bb [$ot_i getBBox]
  set ot_x0 [$ot_bb xMin]; set ot_y0 [$ot_bb yMin]; set ot_w [expr {[$ot_bb xMax]-$ot_x0}]; set ot_h [expr {[$ot_bb yMax]-$ot_y0}]
  set ot_o [$ot_i getOrient]
  foreach ot_ob [[$ot_i getMaster] getObstructions] {
    set ot_ly [$ot_ob getTechLayer]
    if {[$ot_ly getName] ni {M8 M9}} continue
    set u0 [$ot_ob xMin]; set u1 [$ot_ob xMax]; set v0 [$ot_ob yMin]; set v1 [$ot_ob yMax]
    if {$ot_o in {MY R180}} { set s $u0; set u0 [expr {$ot_w-$u1}]; set u1 [expr {$ot_w-$s}] }
    if {$ot_o in {MX R180}} { set s $v0; set v0 [expr {$ot_h-$v1}]; set v1 [expr {$ot_h-$s}] }
    if {$ot_o ni {R0 MY MX R180}} { error "OT_PG_PARK orient $ot_o" }
    lappend ot_pg_park_obs [odb::dbObstruction_create $b $ot_ly [expr {$ot_x0+$u0}] [expr {$ot_y0+$v0}] [expr {$ot_x0+$u1}] [expr {$ot_y0+$v1}]]
  }
  lappend ot_pg_parked [list $ot_i $ot_x $ot_y]
  set ot_status [$ot_i getPlacementStatus]
  $ot_i setPlacementStatus NONE
  $ot_i setLocation [expr {2*[[$b getDieArea] xMax] + $ot_k*($ot_w+20000)}] [expr {2*[[$b getDieArea] yMax]}]
  $ot_i setPlacementStatus $ot_status
  incr ot_k
}
puts "OT_PG_PARKED $ot_k obstructions [llength $ot_pg_park_obs]"
rename ot_pg_connect_pins ot_pg_pin_vias
proc ot_pg_connect_pins {} {
  global ot_pg_parked ot_pg_park_obs
  foreach q $ot_pg_parked {
    lassign $q i x y
    set s [$i getPlacementStatus]
    $i setPlacementStatus NONE; $i setLocation $x $y; $i setPlacementStatus $s
  }
  foreach o $ot_pg_park_obs { odb::dbObstruction_destroy $o }
  puts "OT_PG_UNPARKED [llength $ot_pg_parked]"
  global ot_pg_vss_ties
  set block [ord::get_db_block]
  set tech [ord::get_db_tech]
  set dbu [$tech getDbUnitsPerMicron]
  set sw [odb::dbSWire_create [$block findNet VSS] ROUTED]
  foreach q $ot_pg_vss_ties {
    lassign $q ly x0 y0 x1 y1
    odb::dbSBox_create $sw [$tech findLayer $ly] [expr {round($x0*$dbu)}] [expr {round($y0*$dbu)}] [expr {round($x1*$dbu)}] [expr {round($y1*$dbu)}] STRIPE
  }
  puts "OT_PG_VSS_TIES [llength $ot_pg_vss_ties]"
  ot_pg_pin_vias
}
"""


def compose(plan, loads, mixed):
    """pdn.tcl through die_trial.psm_pdn_tcl, with the explicit contacts, no native grid for the mixed instances, and the park step."""
    orig, parts_tcl = G.pdn_tcl, T.PARTS_BY_REGION_TCL
    if ANCHOR not in parts_tcl:
        raise SystemExit("PARTS_BY_REGION_TCL anchor moved")
    G.pdn_tcl = lambda die, ld=(), parts=None: orig(die, loads, parts)
    t = parts_tcl.replace(ANCHOR, ANCHOR + "      if {[lsearch -exact $ot_mixed [$ot_i getName]] >= 0} continue\n")
    t = t.replace("incr ot_blocks } }", "incr ot_blocks } }\nincr ot_blocks -[llength $ot_mixed]", 1)
    T.PARTS_BY_REGION_TCL = "set ot_mixed {%s}\n" % " ".join(mixed) + t
    try:
        text = T.psm_pdn_tcl(Shim(plan))
    finally:
        G.pdn_tcl, T.PARTS_BY_REGION_TCL = orig, parts_tcl
    return indexed_vias(text) + (PARK_TCL if mixed and loads else "")


def indexed_vias(text):
    """PIN_VIAS_TCL walks every M8 shape of the net for every pin rect (about 1e9 Tcl steps on HEAD).  Same selection,
    with the shapes bucketed by 50 um of y."""
    a = "        lappend boxes [list [$s xMin] [$s yMin] [$s xMax] [$s yMax]]\n"
    b = "      dict set metal $netname $boxes\n"
    c = "    foreach r [dict get $metal $netname] {\n"
    if "proc ot_pg_connect_pins" not in text:
        return text
    for k in (a, b, c):
        if k not in text:
            raise SystemExit("PIN_VIAS_TCL anchor moved")
    text = text.replace(b, "      set idx [dict create]\n      foreach r $boxes {\n        for {set k [expr {[lindex $r 1]/"
                           "(50*$dbu)}]} {$k <= [lindex $r 3]/(50*$dbu)} {incr k} {dict lappend idx $k $r}\n      }\n"
                           "      dict set metal $netname $idx\n")
    return text.replace(c, "    set near {}\n    set m [dict get $metal $netname]\n    for {set k [expr {$y0/(50*$dbu)}]} "
                           "{$k <= $y1/(50*$dbu)} {incr k} {if {[dict exists $m $k]} {lappend near {*}[dict get $m $k]}}\n"
                           "    foreach r $near {\n")


def crop(plan, win):
    """the instances inside / cut by a window, moved to its origin.  The window origin is a multiple of PHASE."""
    x0, y0, x1, y1 = win
    if any(abs(v / PHASE - round(v / PHASE)) > 1e-6 for v in (x0, y0)):
        raise ValueError(f"window origin must be a multiple of {PHASE} um")
    out = copy.deepcopy(plan)
    out["die"]["outline_um"] = [round(x1 - x0, 3), round(y1 - y0, 3)]
    keep = []
    for p in out["partitions"]:
        w, h = out["partition_types"][p["type"]]["outline_um"]
        x, y = p["origin_um"]
        if x >= x0 and y >= y0 and x + w <= x1 + 1e-6 and y + h <= y1 + 1e-6:
            p["origin_um"] = [round(x - x0, 3), round(y - y0, 3)]
            keep.append(p)
    out["partitions"] = keep
    for d in out["die"]["pg"].get("domains", []):
        a = d["rect_um"]
        d["rect_um"] = [round(v, 3) for v in (max(a[0], x0) - x0, max(a[1], y0) - y0, min(a[2], x1) - x0, min(a[3], y1) - y0)]
    out["die"]["pg"]["domains"] = [d for d in out["die"]["pg"].get("domains", [])
                                   if d["rect_um"][0] < d["rect_um"][2] and d["rect_um"][1] < d["rect_um"][3]]
    return out


def build(plan, lefs, mode="park"):
    """-> (pdn tcl text, description dict, plan with the derived domains)."""
    types = pg_types(plan, lefs)
    mixed = sorted(p["name"] for p in plan["partitions"] if types.get(p["type"], {}).get("mixed"))
    out = copy.deepcopy(plan)
    if mode == "kit":              # control: the plan's own domains and the existing generator, nothing added
        domains, loads = out["die"]["pg"].get("domains", []), []
        text = T.psm_pdn_tcl(Shim(out))
    else:
        domains = die_domains(plan, types)
        out["die"]["pg"]["domains"] = domains
        loads = explicit_loads(out, types)
        text = compose(out, loads, mixed)
    ties, vss = [], None
    if mode == "park" and mixed:
        metal = die_metal(out, lefs)
        ties = vss_ties(*metal)
        vss = check_vss(out, lefs, ties, metal)
        if vss["components"] != 1 or vss["missing"]:
            raise ValueError(f"die VSS is {vss['components']} components with all instances removed "
                             f"(sizes {vss['largest']}), {len(vss['missing'])} crossings without a tie")
        text += tie_tcl(ties)
    regs = G.plan_regions(out["die"])
    empty = [dict(region=n, rect_um=[v / G.DBU for v in r]) for n, r, _, specs, _ in regs
             if not (any(s and s["V"] for s in specs) and any(s and not s["V"] for s in specs))]
    # a region box lying wholly inside a hard instance gets no shapes from pdngen (PDN-0232 / 0233; HEAD ot_pg_12,
    # inside lk_WN0): report every such box among the instances that stay placed during pdngen.
    covered = []
    for p in out["partitions"]:
        if mode == "park" and p["name"] in mixed:
            continue
        w, h = out["partition_types"][p["type"]]["outline_um"]
        x, y = p["origin_um"]
        for n, r, _, _, _ in regs:
            a = [v / G.DBU for v in r]
            if x <= a[0] and y <= a[1] and a[2] <= x + w + 1e-6 and a[3] <= y + h + 1e-6:
                covered.append(dict(region=n, rect_um=a, inside=p["name"]))
    if covered and mode != "kit":
        raise ValueError(f"PG regions wholly inside a placed hard instance (pdngen would leave them empty): {covered}")
    desc = dict(mode=mode, vss=vss, ties={l: sum(q[0] == l for q in ties) for l in ("M8", "M9")}, types={t: dict(nets=v["nets"], mixed=v["mixed"], domains_type_um=v["domains"])
                                  for t, v in types.items()},
                domains=domains, mixed_instances=mixed,
                explicit=[dict(inst=q["inst"], pin=q["pin"], rects=len(q["rects"])) for q in loads],
                regions=[dict(name=n, rect_um=[v / G.DBU for v in r], nets=list(nn)) for n, r, nn, _, _ in regs],
                regions_without_crossing=empty, regions_inside_a_placed_instance=covered)
    return text, desc, out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--plan", required=True)
    ap.add_argument("--lef", action="append", default=[])
    ap.add_argument("--lef-dir", action="append", default=[])
    ap.add_argument("--mode", choices=["kit", "park"], default="park")
    ap.add_argument("--window", type=float, nargs=4)
    ap.add_argument("--out")
    ap.add_argument("--check", metavar="PDN_TCL", help="check the VSS ties of a generated pdn.tcl (--plan = its plan_pg.json)")
    a = ap.parse_args(argv)
    plan = json.load(open(a.plan))
    if a.window:
        plan = crop(plan, a.window)
    lefs = U.load_lefs(a.lef_dir, a.lef)
    if a.check:
        rep = check_vss(plan, lefs, [(lay, *r) for _, lay, r, _ in U.ties_from_tcl(a.check)])
        ok = rep["components"] == 1 and not rep["missing"]
        print("VSS components", rep["components"], "largest", rep["largest"][:4], "ties", rep["ties"],
              "crossings without a tie", len(rep["missing"]),
              "(other nets' die-metal components", rep["other_nets"], ")", "PASS" if ok else "FAIL")
        sys.exit(0 if ok else 1)
    if not a.out:
        ap.error("--out is required")
    text, desc, new = build(plan, lefs, a.mode)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "pdn.tcl").write_text(text)
    (out / "pdn.json").write_text(json.dumps(desc, indent=1) + "\n")
    (out / "plan_pg.json").write_text(json.dumps(new) + "\n")
    print("mode", a.mode, "domains", len(desc["domains"]), "mixed", len(desc["mixed_instances"]),
          "explicit pin sets", len(desc["explicit"]), "regions", len(desc["regions"]),
          "no-crossing", len(desc["regions_without_crossing"]),
          "regions-inside-instance", [q["region"] for q in desc["regions_inside_a_placed_instance"]])


if __name__ == "__main__":
    main()
