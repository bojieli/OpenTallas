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
    Core VDD (one net, one voltage domain) is tied the same way; a tie never joins two nets or crosses a region whose
    domain lacks the net, and VDDPHY is never tied (its supply islands are only reported).
  * Sources are the plan's bump map (core C4 lattice of die_trial.bump_grid, PHY rows of die.pg.domains[].bumps).  A
    die-metal component with no bump site over its M9 is UNFED.  The pass fails when VSS is not one component, a VDD
    component is unfed, a possible crossing has no tie, or a tie touches another net.  Ties are drawn by
    ot_pg_connect_pins after pdngen, which also checks them against the other nets' shapes in the database.
  * The text is composed by the existing generator path (die_trial.psm_pdn_tcl -> pg_regions.pdn_tcl +
    PARTS_BY_REGION_TCL); nothing is forked.  Two substitutions that belong in those functions are applied here and
    fail loudly if their anchor moves.

  pdn.py --plan plan_pg.json --lef ... --check pdn.tcl          (die metal with all instances removed: components, sources, ties)
  pdn.py --plan P.json --lef MODULE=a.lef ... [--mode park|kit] [--window x0 y0 x1 y1] [--keep INST_TYPE ...] --out DIR
"""
import argparse, copy, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "die_plan"))
import pg_union as U           # noqa: E402  (LEF reader + placement)
import die_trial as T          # noqa: E402
import phy_bumps               # noqa: E402
import pg_regions as G         # noqa: E402

GROUND = "VSS"
TIED = (GROUND, "VDD")         # nets joined across region edges, in this order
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


def terminals(plan, lefs):
    """-> one failure per declared secondary-supply domain of the plan that overlaps placed instances but holds no M7
    pin shape of its net on any of them: the supply then reaches no macro (a stale / planned abstract without the pin,
    HEAD 12-04), and die_domains would silently drop the domain."""
    out = []
    pins = {}
    for t, v in plan["partition_types"].items():
        lef = lefs.get(v.get("module")) or lefs.get(t)
        if lef is not None:
            pins[t] = (lef, type_pg(lef))
    for d in plan["die"]["pg"].get("domains", []):
        net, box = d["nets"][0], d["rect_um"]
        if net == "VDD":
            continue
        inside, found = [], 0
        for p in plan["partitions"]:
            w, h = plan["partition_types"][p["type"]]["outline_um"]
            x, y = p["origin_um"]
            if not hit((x, y, x + w, y + h), box):
                continue
            inside.append(p["name"])
            if p["type"] in pins:
                lef, pg = pins[p["type"]]
                found += sum(hit(placed(p, lef, r), box) for layer, r in pg.get(net, ()) if layer == "M7")
        if inside and not found:
            out.append(f"PG domain {d['name']}: no {net} macro terminal in it (instances {sorted(inside)[:4]} publish no "
                       f"{net} M7 pin there)")
    return out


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


def regions_of(plan):
    """{region name: (rect um, nets)}"""
    return {n: ([v / G.DBU for v in r], set(nn)) for n, r, nn, _, _ in G.plan_regions(plan["die"])}


def hit(a, b, space=0.0):
    return (a[0] < b[2] + space - U.EPS and b[0] - space + U.EPS < a[2]
            and a[1] < b[3] + space - U.EPS and b[1] - space + U.EPS < a[3])


def die_ties(straps, obs, regions, nets=TIED):
    """-> sorted [(net, layer, x0, y0, x1, y1)]: one tie wherever a stripe of a tied net faces a stripe of the SAME net
    in ANOTHER region across a region edge on the same layer (pdngen joins no two region grids), where every region
    under the tie carries that net and no other net, no earlier tie and no obstruction of that layer lies under it."""
    out = []
    for net in nets:
        foreign = [r for r, nn in regions.values() if net not in nn]
        mine_ties = set()
        for layer, ax in (("M9", 0), ("M8", 1)):        # ax = cross axis, al = along axis
            al = 1 - ax
            mine = Bins(ax, [(r, g) for n, lay, r, g in straps if n == net and lay == layer])
            block = Bins(ax, [(r, None) for n, lay, r, g in straps if n != net and lay == layer]
                         + [(tuple(q[2:]), None) for q in out if q[1] == layer]
                         + [(tuple(r), None) for lay, r in obs if lay == layer])
            for n, lay, p, g in straps:
                if n != net or lay != layer:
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
                if any(hit(q, r, U.OBS_SPACE) for q, _ in block.near(r[ax] - U.OBS_SPACE, r[ax + 2] + U.OBS_SPACE)):
                    continue
                if any(hit(q, r) for q in foreign):
                    continue
                mine_ties.add((net, layer) + tuple(round(v, 3) for v in r))
        out += sorted(mine_ties)
    return out


def bump_sites(plan):
    """the plan's supply sources as [(net, x, y)] in die um: the core C4 lattice the die kit uses
    (die_trial.bump_grid) and the dedicated PHY rows of every domain that declares bumps (phy_bumps.sites)."""
    out = [(n, x, y) for n, x, y in T.bump_grid(Shim(plan), plan["die"].get("io", []))]
    for d in plan["die"].get("pg", {}).get("domains", []):
        if d.get("bumps"):
            out += [(n, round(d["rect_um"][0] + x, 3), round(d["rect_um"][1] + y, 3)) for n, x, y in phy_bumps.sites(d)]
    return out


def tie_shorts(straps, ties, regions):
    """ties overlapping another net's strap or tie on their layer, or lying in a region whose domain lacks their net."""
    by = {}
    for layer, ax in (("M9", 0), ("M8", 1)):
        by[layer] = (ax, Bins(ax, [(r, n) for n, lay, r, _ in straps if lay == layer]
                              + [(tuple(q[2:]), q[0]) for q in ties if q[1] == layer]))
    bad = []
    for q in ties:
        net, layer, r = q[0], q[1], tuple(q[2:])
        ax, bins = by[layer]
        if any(n != net and hit(o, r) for o, n in bins.near(r[ax], r[ax + 2])) or any(
                net not in nn and hit(o, r) for o, nn in regions.values()):
            bad.append(q)
    return bad


def check_pg(plan, lefs, ties, metal=None):
    """die metal with all instances removed, per net -> components, unfed components (no bump site of the net over
    their M9), possible crossings without their tie (tied nets), ties touching another net.  Union-find only."""
    straps, obs = metal or die_metal(plan, lefs)
    regions = regions_of(plan)
    ties = [tuple(q) for q in ties]
    shorts = tie_shorts(straps, ties, regions)
    missing = sorted(set(die_ties(straps, obs, regions)) - set(ties))
    S = straps + [(q[0], q[1], tuple(q[2:]), "tie") for q in ties]
    root = U.run(dict(plan, partitions=[]), {}, list(S))["strap_roots"]
    bumps = plan["die"]["pg"]["bump_sites"]
    nets = {}
    for net in sorted({s[0] for s in S}):
        comp = {}
        for i, s in enumerate(S):
            if s[0] == net:
                comp.setdefault(root[i], []).append(i)
        m9 = Bins(0, [(S[i][2], root[i]) for v in comp.values() for i in v if S[i][1] == "M9"])
        src = {}
        for n, x, y in bumps:
            if n != net:
                continue
            for c in {c for r, c in m9.near(x, x) if r[0] <= x <= r[2] and r[1] <= y <= r[3]}:
                src[c] = src.get(c, 0) + 1
        unfed = []
        for c, v in comp.items():
            if c in src:
                continue
            rs = [S[i][2] for i in v]
            unfed.append(dict(regions=sorted({S[i][3] for i in v} - {"tie"}), shapes=len(v),
                              bbox_um=[round(min(r[0] for r in rs), 2), round(min(r[1] for r in rs), 2),
                                       round(max(r[2] for r in rs), 2), round(max(r[3] for r in rs), 2)],
                              metal_um2=round(sum((r[2] - r[0]) * (r[3] - r[1]) for r in rs), 1)))
        nets[net] = dict(components=len(comp), unfed=sorted(unfed, key=lambda u: -u["metal_um2"]),
                         largest=sorted((len(v) for v in comp.values()), reverse=True)[:8],
                         bump_sites=sum(b[0] == net for b in bumps),
                         ties=sum(q[0] == net for q in ties), missing=[q for q in missing if q[0] == net])
    return dict(nets=nets, shorts=shorts)


def failures(rep):
    """the pass criteria on a check_pg report -> list of strings (empty = pass)."""
    n, out = rep["nets"], []
    if n.get(GROUND, {}).get("components", 0) != 1:
        out.append(f"die {GROUND} is {n.get(GROUND, {}).get('components')} components")
    if n.get("VDD", {}).get("unfed"):
        out.append(f"{len(n['VDD']['unfed'])} VDD components have no bump")
    out += [f"{len(v['missing'])} {k} crossings without a tie" for k, v in n.items() if v["missing"]]
    if rep["shorts"]:
        out.append(f"{len(rep['shorts'])} ties touch another net, e.g. {rep['shorts'][0]}")
    return out


def summary(rep):
    return " ; ".join(f"{k}: components {v['components']} unfed {len(v['unfed'])} ties {v['ties']}"
                      for k, v in rep["nets"].items()) + f" ; ties on other nets {len(rep['shorts'])}"


def tie_tcl(ties):
    return ("set ot_pg_ties {\n" + "".join("  {%s %s %.3f %.3f %.3f %.3f}\n" % q for q in ties) + "}\n" if ties
            else "set ot_pg_ties {}\n")


CHECK_TIES_TCL = r"""
# every tie {net layer x0 y0 x1 y1 (um)} against the special wires of the OTHER supply nets in the database (ties of
# those nets included): an overlap on the same layer is a short -> error.  Usable on any saved pdngen database.
proc ot_pg_check_ties {ties} {
  set block [ord::get_db_block]
  set dbu [[ord::get_db_tech] getDbUnitsPerMicron]
  set bin [expr {50*$dbu}]
  set idx [dict create]
  foreach net [$block getNets] {
    if {[$net getSigType] ni {POWER GROUND}} continue
    set n [$net getName]
    foreach sw [$net getSWires] { foreach s [$sw getWires] {
      if {[$s isVia]} continue
      set ly [[$s getTechLayer] getName]
      if {$ly ni {M8 M9}} continue
      set r [list [$s xMin] [$s yMin] [$s xMax] [$s yMax] $n]
      set a [expr {$ly eq "M9" ? 0 : 1}]
      for {set k [expr {[lindex $r $a]/$bin}]} {$k <= [lindex $r [expr {$a+2}]]/$bin} {incr k} { dict lappend idx $ly,$k $r }
    } }
  }
  set bad 0
  set first ""
  foreach q $ties {
    lassign $q tn ly x0 y0 x1 y1
    set x0 [expr {round($x0*$dbu)}]; set y0 [expr {round($y0*$dbu)}]; set x1 [expr {round($x1*$dbu)}]; set y1 [expr {round($y1*$dbu)}]
    set lo [expr {$ly eq "M9" ? $x0 : $y0}]; set hi [expr {$ly eq "M9" ? $x1 : $y1}]
    set hit 0
    for {set k [expr {$lo/$bin}]} {$k <= $hi/$bin && !$hit} {incr k} {
      if {![dict exists $idx $ly,$k]} continue
      foreach r [dict get $idx $ly,$k] {
        lassign $r a b c d n
        if {$n ne $tn && $a < $x1 && $x0 < $c && $b < $y1 && $y0 < $d} { set hit 1; if {$first eq ""} { set first "$q on $n" }; break }
      }
    }
    incr bad $hit
  }
  puts "OT_PG_TIE_CHECK ties [llength $ties] shorted $bad"
  if {$bad} { error "OT_PG_TIE_SHORT $bad ties touch another supply net, first: $first" }
}
"""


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
  global ot_pg_ties
  set block [ord::get_db_block]
  set tech [ord::get_db_tech]
  set dbu [$tech getDbUnitsPerMicron]
  set sws [dict create]
  foreach q $ot_pg_ties {
    lassign $q net ly x0 y0 x1 y1
    if {![dict exists $sws $net]} { dict set sws $net [odb::dbSWire_create [$block findNet $net] ROUTED] }
    odb::dbSBox_create [dict get $sws $net] [$tech findLayer $ly] [expr {round($x0*$dbu)}] [expr {round($y0*$dbu)}] [expr {round($x1*$dbu)}] [expr {round($y1*$dbu)}] STRIPE
  }
  puts "OT_PG_TIES [llength $ot_pg_ties]"
  ot_pg_check_ties $ot_pg_ties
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
    return indexed_vias(text) + (CHECK_TIES_TCL + PARK_TCL if mixed and loads else "")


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
    out["die"]["pg"]["bump_sites"] = [(n, round(x - x0, 3), round(y - y0, 3)) for n, x, y in
                                      out["die"]["pg"].get("bump_sites") or bump_sites(plan) if x0 <= x <= x1 and y0 <= y <= y1]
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


def build(plan, lefs, mode="park", strict=True):
    """-> (pdn tcl text, description dict, plan with the derived domains).  strict=False records the failures of the
    die PG check in the description instead of raising (a window cut out of a die has no complete bump map)."""
    types = pg_types(plan, lefs)
    unterminated = terminals(plan, lefs) if mode == "park" else []
    if unterminated and strict:
        raise ValueError("die PG: " + "; ".join(unterminated))
    mixed = sorted(p["name"] for p in plan["partitions"] if types.get(p["type"], {}).get("mixed"))
    out = copy.deepcopy(plan)
    out["die"]["pg"].setdefault("bump_sites", bump_sites(plan))      # from the plan's own domains, before re-derivation
    if mode == "kit":              # control: the plan's own domains and the existing generator, nothing added
        domains, loads = out["die"]["pg"].get("domains", []), []
        text = T.psm_pdn_tcl(Shim(out))
    else:
        domains = die_domains(plan, types)
        out["die"]["pg"]["domains"] = domains
        loads = explicit_loads(out, types)
        text = compose(out, loads, mixed)
    ties, pg = [], None
    if mode == "park" and mixed:
        metal = die_metal(out, lefs)
        ties = die_ties(*metal, regions_of(out))
        pg = check_pg(out, lefs, ties, metal)
        bad = failures(pg)
        if bad and strict:
            raise ValueError("die PG: " + "; ".join(bad))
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
    desc = dict(mode=mode, pg=pg, failures=unterminated + (failures(pg) if pg else []), ties={f"{n} {l}": sum(q[:2] == (n, l) for q in ties) for n in TIED for l in ("M8", "M9")}, types={t: dict(nets=v["nets"], mixed=v["mixed"], domains_type_um=v["domains"])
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
    ap.add_argument("--report-only", action="store_true", help="write the outputs even when the die PG check fails")
    ap.add_argument("--check", metavar="PDN_TCL", help="check the ties and supply sources of a generated pdn.tcl (--plan = its plan_pg.json)")
    a = ap.parse_args(argv)
    plan = json.load(open(a.plan))
    if a.window:
        plan = crop(plan, a.window)
    lefs = U.load_lefs(a.lef_dir, a.lef)
    if a.check:
        rep = check_pg(plan, lefs, U.ties_from_tcl(a.check))
        bad = failures(rep)
        print(summary(rep), "PASS" if not bad else "FAIL: " + "; ".join(bad))
        sys.exit(1 if bad else 0)
    if not a.out:
        ap.error("--out is required")
    text, desc, new = build(plan, lefs, a.mode, strict=not a.window and not a.report_only)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "pdn.tcl").write_text(text)
    (out / "pdn.json").write_text(json.dumps(desc, indent=1) + "\n")
    (out / "plan_pg.json").write_text(json.dumps(new) + "\n")
    print("mode", a.mode, "domains", len(desc["domains"]), "mixed", len(desc["mixed_instances"]),
          "explicit pin sets", len(desc["explicit"]), "regions", len(desc["regions"]),
          "no-crossing", len(desc["regions_without_crossing"]),
          "regions-inside-instance", [q["region"] for q in desc["regions_inside_a_placed_instance"]])
    if desc["pg"]:
        print(summary(desc["pg"]), "FAIL: " + "; ".join(desc["failures"]) if desc["failures"] else "PASS")


if __name__ == "__main__":
    main()
