#!/usr/bin/env python3
"""clock_island_pg: supply for die clock islands (free die area with die-level clock cells).  Stand-alone, nothing calls it by default.

The die kit makes placement rows over the whole die and die_pg_stack13 draws the die supply on M12 / M13 only: a clock cell in free area has no
M1 / M2 rail and no way up, so it is not supplied.  This tool gives every island its rows, well taps, M1 / M2 rails and a small M5 / M6 / M7 mesh;
die_pg_stack13 then seats its own M7 -> M12 contacts on the M7 straps, which it sees as the supply pins of a stand-in macro per island.

    clock_island_pg.py emit PLAN.json --out DIR     islands = die.channels entries with clock_channel true and reason "clock island" (a reserve has
                                                    another reason) -> DIR/islands.lef, islands_pre.tcl, islands_post.tcl, islands_route.tcl, islands.json
    order in the die flow: read_lef islands.lef with the other LEFs; islands_pre.tcl after the clock cells are placed and before die_pg_stack13.py;
    islands_post.tcl (removes the stand-ins) on the database die_pg_stack13.py wrote; then
    PG_CHECK_IN=die.odb PG_ISLANDS=DIR/islands.json openroad -no_init -python -exit clock_island_pg.py       the check, exit 1 on any finding
    routing: source islands_route.tcl; ot_island_ndr NAME WIDTH {nets}; ot_island_route_begin; global_route; detailed_route; ot_island_route_end
    (clock layers M12 / M13; the global route cell must not be finer than the M12 / M13 track pitch 0.72)

Trial 12-25 (cut-outs with the T28 supply phase): 9.72 x 2.16 um carries 4 BUFx24, 3.24 x 2.16 um carries 1.  Island size is the user's: mesh() stops only
when VSS and VDD do not both fit.  check() is independent of how the metal was drawn; it names island, net and layers.  Everything above check_db() is pure
geometry (importable without odb)."""
import json
import os
import sys
from pathlib import Path

U = 1000
X_LAT, Y_LAT = 54, 540                       # placement site, two rows (rail phase: VSS below, VDD in the middle)
M5 = dict(w=120, sp=72, tr=48, ph=0)         # width, spacing, track pitch, phase of the pair's first centre (gen_phys.PDN at a 0 frame)
M6 = dict(w=288, sp=96, tr=64, ph=16)
M7 = dict(w=288, sp=96, tr=64, ph=32)
M7_PITCH, M5_PITCH, M6_PITCH = 1088, 720, 1088     # denser than a block (8640 / 4320 / 4320): block pitches lost 130 mV on VDD at 4 x 0.5 mW, these 30 mV
EDGE5, EDGE = 60, 100                        # strap metal to the island edge


def first(lo, edge, r):
    """first strap centre >= lo + edge + half width on the layer's phase"""
    c = lo + edge + r["w"] // 2
    return c + (r["ph"] - c) % r["tr"]


def pairs(lo, hi, edge, r, pitch):
    """[(first-net centre, second-net centre)] inside lo..hi"""
    d, c, out = r["w"] + r["sp"], first(lo, edge, r), []
    while c + d + r["w"] // 2 + edge <= hi:
        out.append((c, c + d))
        c += pitch
    return out


def mesh(x0, y0, w, h):
    """island rectangle in dbu -> dict(M5=[(vss, vdd) x], M6=[... y], M7=[... x])"""
    if x0 % X_LAT or y0 % Y_LAT or w % X_LAT or h % (Y_LAT // 2):
        raise ValueError(f"island {x0, y0, w, h}: not on the {X_LAT} x {Y_LAT} dbu row lattice")
    m = dict(M5=pairs(x0, x0 + w, EDGE5, M5, M5_PITCH), M6=pairs(y0, y0 + h, EDGE, M6, M6_PITCH),
             M7=pairs(x0, x0 + w, EDGE, M7, M7_PITCH))
    if not m["M5"] or not m["M7"] or len(m["M6"]) < 2:      # one M6 pair: an M7 strap would hang on one crossing, pdngen drops it
        raise ValueError(f"island {x0, y0, w, h}: too small for a VSS / VDD mesh (needs one M5 pair, two M6 pairs, one M7 pair)")
    return m


def lef(name, r):
    """stand-in macro: the M7 straps as supply pins"""
    x0, y0, w, h = r
    s = f"MACRO {name}\n  CLASS BLOCK ;\n  ORIGIN 0 0 ;\n  SIZE {w/U:.3f} BY {h/U:.3f} ;\n"
    for k, (net, use) in enumerate((("VSS", "GROUND"), ("VDD", "POWER"))):
        ys = [c[k] for c in mesh(*r)["M6"]]
        s += f"  PIN {net}\n    DIRECTION INOUT ;\n    USE {use} ;\n    PORT\n      LAYER M7 ;\n"
        for p in mesh(*r)["M7"]:
            a = p[k] - M7["w"] // 2 - x0
            s += f"        RECT {a/U:.3f} {(ys[0]-144-y0)/U:.3f} {(a+M7['w'])/U:.3f} {(ys[-1]+144-y0)/U:.3f} ;\n"
        s += f"    END\n  END {net}\n"
    return s + f"END {name}\n"


def pdn_tcl(name, r):
    x0, y0, w, h = r
    m = mesh(*r)
    t = [f"set r [odb::dbRegion_create [ord::get_db_block] r_{name}]", f"odb::dbBox_create $r {x0} {y0} {x0+w} {y0+h}",
         f"set_voltage_domain -name d_{name} -region r_{name} -power VDD -ground VSS", f"define_pdn_grid -name g_{name} -voltage_domains d_{name}"]
    t += [f"add_pdn_stripe -grid g_{name} -layer {L} -width 0.018 -pitch 0.54 -offset 0 -followpins" for L in ("M1", "M2")]
    for L, R, o, p in (("M5", M5, x0, M5_PITCH), ("M6", M6, y0, m["M6"][1][0] - m["M6"][0][0]), ("M7", M7, x0, M7_PITCH)):
        t.append(f"add_pdn_stripe -grid g_{name} -layer {L} -width {R['w']/U:.3f} -spacing {R['sp']/U:.3f} -pitch {p/U:.3f} -offset {(m[L][0][0]-o)/U:.3f} -number_of_straps {len(m[L])}")
    t += [f"add_pdn_connect -grid g_{name} -layers {{{c}}}" + (" -cut_pitch 0.08" if c == "M6 M7" else "") + (" -ongrid {M4}" if c == "M2 M5" else "") for c in ("M1 M2", "M2 M5", "M5 M6", "M6 M7")]     # V6 cuts 45 nm apart (V6.S.1)
    return "\n".join(t) + "\n"


def _near(islands, b=100000, m=20000):
    """lookup (box) -> names of islands within m dbu of it"""
    d = {}
    for n, (x0, y0, w, h) in islands.items():
        for i in range((x0 - m) // b, (x0 + w + m) // b + 1):
            for j in range((y0 - m) // b, (y0 + h + m) // b + 1):
                d.setdefault((i, j), []).append(n)

    def get(a, c, e, f):
        return {n for i in range(a // b, e // b + 1) for j in range(c // b, f // b + 1) for n in d.get((i, j), ())}
    return get


def _on(m, p):
    return m[2] - 20 <= p[0] <= m[4] + 20 and m[3] - 20 <= p[1] <= m[5] + 20


def check_cells(islands, cells):
    """cells [(name, x0, y0, x1, y1, orientation, core cell, well tap)] -> [finding]: every core cell inside one island, on its row lattice, right way
    up (a wrong orientation swaps VDD and VSS), no two on one place, one well tap per row"""
    out, near, rows = [], _near(islands), {}
    for c in cells:
        name, x0, y0, x1, y1, o, core, tap = c
        n = next((n for n in near(x0, y0, x0, y0) if islands[n][0] <= x0 and x1 <= islands[n][0] + islands[n][2]
                  and islands[n][1] <= y0 and y1 <= islands[n][1] + islands[n][3]), None)
        if n is None:
            if core:
                out.append(f"cell {name} at {x0/U:.3f}, {y0/U:.3f} lies in no island")
            continue
        if (x0 - islands[n][0]) % X_LAT or y0 % 270 or y1 - y0 != 270:
            out.append(f"{n}: {name} at {x0/U:.3f}, {y0/U:.3f} is off the row lattice")
        elif o not in (("R0", "MY") if y0 // 270 % 2 == 0 else ("MX", "R180")):
            out.append(f"{n}: {name} at {x0/U:.3f}, {y0/U:.3f} has orientation {o}: rails swapped")
        rows.setdefault(n, []).append(c)
    for n, r in islands.items():
        v = sorted(rows.get(n, []), key=lambda c: c[1])
        for i, a in enumerate(v):
            for b in v[i + 1:]:
                if b[1] >= a[3]:
                    break
                if b[2] < a[4] and a[2] < b[4]:
                    out.append(f"{n}: {a[0]} and {b[0]} overlap at {b[1]/U:.3f}, {b[2]/U:.3f}")
        for k in range(r[3] // 270):
            if not any(c[7] and c[2] == r[1] + 270 * k for c in v):
                out.append(f"{n}: no well tap in the row at y {(r[1] + 270 * k)/U:.3f}")
    return out


def check(islands, shapes, vias):
    """islands {name: (x0, y0, w, h)}; shapes [(net, layer, x0, y0, x1, y1)]; vias [(net, lower layer, upper layer, x, y)] -> [finding].
    Independent of how the metal was drawn: every place row has both rails, every same-net crossing of neighbouring supply layers has a via at the
    crossing (M2-M5: all three), every M7 strap has a way to M12 traced via by via."""
    out, near = [], _near(islands)
    S, V, UP, W = ({n: [] for n in islands} for _ in range(4))
    for q in shapes:
        if q[1] in ("M8", "M9", "M10", "M11"):
            for n in near(q[2], q[3], q[4], q[5]):
                W[n].append(q)
        if q[1] in ("M1", "M2", "M5", "M6", "M7"):             # the island's own metal
            for n in near(q[2], q[3], q[4], q[5]):
                x0, y0, w, h = islands[n]
                if q[2] < x0 + w and q[4] > x0 and q[3] < y0 + h and q[5] > y0:
                    S[n].append(q)
    for q in vias:
        for n in near(q[3], q[4], q[3], q[4]):
            (UP if q[1] in ("M7", "M8", "M9", "M10", "M11") else V)[n].append(q)
    for name, (x0, y0, w, h) in sorted(islands.items()):
        s = S[name]
        v = [q for q in V[name] if x0 <= q[3] <= x0 + w and y0 - 20 <= q[4] <= y0 + h + 20]
        for k in range(0, h // 270 + 1):                  # rows start with VSS at y = 0
            net = "VSS" if (k + y0 // 270) % 2 == 0 else "VDD"
            for L in ("M1", "M2"):
                if not any(q[0] == net and q[1] == L and q[3] <= y0 + 270 * k <= q[5] and q[2] <= x0 + 60 and q[4] >= x0 + w - 60 for q in s):
                    out.append(f"{name}: no {net} {L} rail over the island at y {(y0 + 270 * k)/U:.3f}")
        for a, b, hit in (("M1", "M2", None), ("M2", "M5", ("M2", "M3", "M4")), ("M5", "M6", ("M5",)), ("M6", "M7", ("M6",))):
            up = [q for q in s if q[1] == b]
            if not up:
                out.append(f"{name}: no {b} supply metal"); continue
            for p in (q for q in s if q[1] == a):
                got = 0
                for q in up:
                    if q[0] != p[0]:
                        continue
                    c = max(p[2], q[2]) - 40, max(p[3], q[3]) - 40, min(p[4], q[4]) + 40, min(p[5], q[5]) + 40
                    if c[0] + 40 > c[2] - 40 or c[1] + 40 > c[3] - 40:
                        continue
                    lack = [m for m in hit or (a,) if not any(z[0] == p[0] and z[1] == m and c[0] <= z[3] <= c[2] and c[1] <= z[4] <= c[3] for z in v)]
                    got += not lack
                    if lack and a != "M1":
                        out.append(f"{name}: {p[0]} {a}-{b} crossing at {(c[0]+c[2])/2/U:.3f}, {(c[1]+c[3])/2/U:.3f} has no {' / '.join(lack)} via")
                if not got:
                    out.append(f"{name}: {p[0]} {a} shape at y {p[3]/U:.3f} x {p[2]/U:.3f} is not connected up to {b}")
        for q in (q for q in s if q[1] == "M7"):
            here = [z[3:5] for z in UP[name] if z[0] == q[0] and z[1] == "M7" and q[2] <= z[3] <= q[4] and q[3] <= z[4] <= q[5]]
            for lo in ("M7", "M8", "M9", "M10", "M11"):            # traced: every via hangs on the one below, directly or through metal of its layer
                if lo != "M7":
                    wires = [m for m in W[name] if m[0] == q[0] and m[1] == lo and any(_on(m, p) for p in here)]
                    here = [z[3:5] for z in UP[name] if z[0] == q[0] and z[1] == lo and
                            (any(abs(z[3] - p[0]) <= 100 and abs(z[4] - p[1]) <= 100 for p in here) or any(_on(m, z[3:5]) for m in wires))]
                if not here:
                    out.append(f"{name}: {q[0]} M7 strap at x {(q[2]+q[4])/2/U:.3f} has no {lo} via on the way to M12")
                    break
        for net in ("VDD", "VSS"):
            if not any(q[0] == net and q[1] == "M7" for q in s):
                out.append(f"{name}: no {net} M7 strap")
    return out


def check_db(odb, block, islands):
    shapes, vias = [], []
    for net in ("VDD", "VSS"):
        n = block.findNet(net)
        for w in n.getSWires() if n else ():
            for s in w.getWires():
                if s.isVia():
                    v = s.getTechVia() or s.getBlockVia()
                    if v.getBottomLayer().getName() == "M12":          # die mesh, 30 million on S81
                        continue
                    c = s.getViaXY()
                    vias.append((net, v.getBottomLayer().getName(), v.getTopLayer().getName(), *c))
                else:
                    shapes.append((net, s.getTechLayer().getName(), s.xMin(), s.yMin(), s.xMax(), s.yMax()))
    f = check(islands, shapes, vias)
    cells = []
    for i in block.getInsts():
        b, m = i.getBBox(), i.getMaster()
        cells.append((i.getName(), b.xMin(), b.yMin(), b.xMax(), b.yMax(), i.getOrient(), m.isCore(), m.getName().startswith("TAPCELL")))
        if m.isCore():
            f += [f"{i.getName()}/{p} not on net {p}" for p in ("VDD", "VSS")
                  if i.findITerm(p) and (i.findITerm(p).getNet() is None or i.findITerm(p).getNet().getName() != p)]
    f += check_cells(islands, cells)
    return f


def islands_of(plan):
    """{name: (x0, y0, w, h) dbu} of the plan's islands; stops on overlap, a double name, or a place off the row lattice"""
    out = {}
    for i, c in enumerate(plan["die"].get("channels") or []):
        if c.get("clock_channel") is True and c.get("reason") == "clock island":
            a = [round(v * U) for v in c["rect_um"]]
            n = c.get("name") or f"isl{i}"
            if n in out:
                raise ValueError(f"island name {n} used twice")
            out[n] = (a[0], a[1], a[2] - a[0], a[3] - a[1])
    o = sorted((r[0], r[1], r[0] + r[2], r[1] + r[3], n) for n, r in out.items())
    for i, a in enumerate(o):
        for b in o[i + 1:]:
            if b[0] >= a[2]:
                break
            if b[1] < a[3] and b[3] > a[1]:
                raise ValueError(f"islands {a[4]} and {b[4]} overlap")
    return out


def rows_tcl(name, r):
    x0, y0, w, h = r
    t = []
    for k in range(h // 270):
        o = "R0" if (k + y0 // 270) % 2 == 0 else "MX"
        t += [f"odb::dbRow_create $b r_{name}_{k} $site {x0} {y0 + 270 * k} {o} HORIZONTAL {w // X_LAT} {X_LAT}",
              f"ot_island_tap tap_{name}_{k} {o} {x0} {x0 + w} {y0 + 270 * k}"]
    return "\n".join(t) + "\n"


PRE = """# clock_island_pg: rows, well taps, rails and mesh of the die clock islands (every other die row is removed: no die cell stands outside an island)
set b [ord::get_db_block]; set tap [[ord::get_db] findMaster TAPCELL_ASAP7_75t_R]; set site [[lindex [$b getRows] 0] getSite]
foreach r [$b getRows] { odb::dbRow_destroy $r }
# the clock cells are placed already: the well tap of a row stands at its left end, at its right end when a cell is there, and stops when both are taken
foreach i [$b getInsts] { if {[[$i getMaster] isCore]} { set q [$i getBBox]; lappend ot_isl_occ([$q yMin]) [$q xMin] [$q xMax] } }
proc ot_island_tap {name o x0 x1 y} { global ot_isl_occ b tap
  set w [$tap getWidth]
  foreach x [list $x0 [expr {$x1 - $w}]] {
    set free 1
    if {[info exists ot_isl_occ($y)]} { foreach {a c} $ot_isl_occ($y) { if {$a < $x + $w && $c > $x} { set free 0 } } }
    if {$free} { set i [odb::dbInst_create $b $tap $name]; $i setOrient $o; $i setLocation $x $y; $i setPlacementStatus FIRM; return }
  }
  error "clock island: no place for well tap $name, both row ends are taken"
}
"""
# pdngen needs hours for thousands of grids (827 of 3,706 after 10 min): it draws ONE island of each shape and lattice phase, the others get a moved copy
COPY = """proc ot_island_copy {b src moves} {
  lassign $src x0 y0 x1 y1
  foreach nn {VDD VSS} {
    foreach sw [[$b findNet $nn] getSWires] {
      set L {}
      foreach s [$sw getWires] {
        if {[$s xMin] < $x0 - 200 || [$s xMax] > $x1 + 200 || [$s yMin] < $y0 - 200 || [$s yMax] > $y1 + 200} { continue }
        if {[$s isVia]} {
          set v [$s getTechVia]; if {$v == "NULL"} { set v [$s getBlockVia] }
          lappend L [list 1 $v [$s getViaXY] [$s getWireShapeType]]
        } else { lappend L [list 0 [$s getTechLayer] [list [$s xMin] [$s yMin] [$s xMax] [$s yMax]] [$s getWireShapeType]] }
      }
      if {![llength $L]} { continue }
      foreach m $moves { lassign $m dx dy; foreach q $L { lassign $q via o p t
        if {$via} { odb::dbSBox_create $sw $o [expr [lindex $p 0] + $dx] [expr [lindex $p 1] + $dy] $t
        } else { odb::dbSBox_create $sw $o [expr [lindex $p 0] + $dx] [expr [lindex $p 1] + $dy] [expr [lindex $p 2] + $dx] [expr [lindex $p 3] + $dy] $t } } }
    }
  }
}
"""


def groups(isl):
    """{first island: [others with the same outline and mesh offsets (the row parity is the same everywhere: mesh() takes y on a VSS rail only)]}"""
    d = {}
    for n, r in isl.items():
        m = mesh(*r)
        k = (r[2], r[3], tuple((L, tuple(tuple(c - r[L == "M6"] for c in p) for p in m[L])) for L in ("M5", "M6", "M7")))
        d.setdefault(k, []).append(n)
    return {v[0]: v[1:] for v in d.values()}


MID = """add_global_connection -net VDD -inst_pattern .* -pin_pattern {^VDD$} -power
add_global_connection -net VSS -inst_pattern .* -pin_pattern {^VSS$} -ground
global_connect
set_voltage_domain -name Core -power VDD -ground VSS
"""


# Routing rule of the island nets.  M8 / M9 as the common flow's clock rule (region_drt.ndr_tcl: 0.12 wide, via copies with 0.12 um pads); M11 as wide as the
# V11 pad (a 0.062 wire into the 0.18 pad leaves 0.059 um steps, MINSTEP is 0.062); M12 / M13 as the caller says.  The router patches M10 / M11 to exactly
# the minimum area and rounds down, so it gets 1.08 x the area; ot_island_route_end puts the technology back.
AREA_X = 1.08
ROUTE = r'''proc ot_island_ndr {name wide nets} {   ;# wide: M12 / M13 width in um (0.36 single driver, 1.08 several drivers)
  set tc [ord::get_db_tech]; set nv {}
  foreach base {VIA78 VIA89 VIAM9_M10} {
    set c CK_$base; lappend nv $c
    if {[$tc findVia $c] ne "NULL"} { continue }
    set v [odb::dbTechVia_create $tc $c]
    foreach q [[$tc findVia $base] getBoxes] {
      set l [$q getTechLayer]; set x0 [$q xMin]; set y0 [$q yMin]; set x1 [$q xMax]; set y1 [$q yMax]
      if {[$l getName] in {M8 M9}} { set x0 [expr {min($x0,-60)}]; set y0 [expr {min($y0,-60)}]; set x1 [expr {max($x1,60)}]; set y1 [expr {max($y1,60)}] }
      odb::dbBox_create $v $l $x0 $y0 $x1 $y1
    }
  }
  create_ndr -name $name -via $nv -width [list M8 0.12 M9 0.12 M11 0.18 M12 $wide M13 $wide] -spacing {M8 0.12 M9 0.12 M11 0.062 M12 0.36 M13 0.36}
  foreach n $nets { [[ord::get_db_block] findNet $n] setSigType CLOCK; assign_ndr -ndr $name -net $n }
}
proc ot_island_route_begin {} { global ot_isl_area
  foreach q {M10 M11} { set l [[ord::get_db_tech] findLayer $q]; if {![info exists ot_isl_area($q)]} { set ot_isl_area($q) [$l getArea] }; $l setArea [expr {int($ot_isl_area($q)*@AREA@)}] } }
proc ot_island_route_end {} { global ot_isl_area
  foreach q [array names ot_isl_area] { [[ord::get_db_tech] findLayer $q] setArea [expr {int($ot_isl_area($q))}] }; array unset ot_isl_area }
'''.replace("@AREA@", str(AREA_X))


def emit(plan, out):
    isl = islands_of(plan)
    if not isl:
        raise ValueError('no island in the plan (die.channels with clock_channel true and reason "clock island")')
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "islands.lef").write_text("VERSION 5.8 ;\n" + "".join(lef("ISL_" + n, r) for n, r in isl.items()) + "END LIBRARY\n")
    g = groups(isl)
    t = PRE + "".join(rows_tcl(n, r) for n, r in isl.items()) + MID + COPY + "".join(pdn_tcl(n, isl[n]) for n in g) + "pdngen\n"
    for a, o in g.items():
        x, y, w, h = isl[a]
        if o:
            t += f"ot_island_copy $b {{{x} {y} {x + w} {y + h}}} {{" + " ".join(f"{{{isl[n][0] - x} {isl[n][1] - y}}}" for n in o) + "}\n"
    t += "".join(f"set i [odb::dbInst_create $b [[ord::get_db] findMaster ISL_{n}] islfk_{n}]; $i setOrigin {r[0]} {r[1]}; $i setPlacementStatus FIRM\n" for n, r in isl.items())
    (out / "islands_pre.tcl").write_text(t)
    (out / "islands_post.tcl").write_text("foreach i [[ord::get_db_block] getInsts] { if {[string match islfk_* [$i getName]]} { odb::dbInst_destroy $i } }\n" + MID.rsplit("set_voltage", 1)[0])
    (out / "islands_route.tcl").write_text(ROUTE)
    (out / "islands.json").write_text(json.dumps({n: list(r) for n, r in isl.items()}, indent=1) + "\n")
    return isl


def main(argv):
    if os.environ.get("PG_CHECK_IN"):                          # openroad -python has no usable argv
        import odb
        isl = {n: tuple(r) for n, r in json.loads(Path(os.environ["PG_ISLANDS"]).read_text()).items()}
        if not isl:
            print("CLOCK-ISLAND-PG ERROR no islands in", os.environ["PG_ISLANDS"], flush=True)
            return 2
        db = odb.dbDatabase.create()
        odb.read_db(db, os.environ["PG_CHECK_IN"])
        f = check_db(odb, db.getChip().getBlock(), isl)
        print("CLOCK-ISLAND-PG", "FAIL" if f else "PASS", len(isl), "islands", len(f), "findings", flush=True)
        for x in f[:200]:
            print("  ", x)
        return 1 if f else 0
    if len(argv) != 4 or argv[0] != "emit" or argv[2] != "--out":
        print(__doc__)
        return 2
    print("islands", len(emit(json.loads(Path(argv[1]).read_text()), argv[3])))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
