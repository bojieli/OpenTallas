#!/usr/bin/env python3
"""core_m6_clear.py: PG-generator rule "no parent M6 PG stripe ends closer than 48 nm to hard-core M6 metal"
(BFTILE col3_c: two M6.S.3 markers, S2 -> build5 hard-coded ECO; this is the generic form).

Why: the parent's M6 VDD/VSS stripes (pdngen) are laid against the core ABSTRACT, whose M6 OBS says nothing about the real
core M6 metal inside the open windows of the abstract.  A stripe that stops 1..47 nm short of real core M6 metal is an
M6.S.3 spacing marker in the merged-GDS DRC.  The stripe must end >= GAP_NM from every core M6 shape it does not touch.

Two parts, one file:
  klayout -b -r core_m6_clear.py -rd gds=core.gds -rd lef=view.lef -rd out=core.m6reach.json [-rd tools=DIR]
        table of the REAL core M6 metal (macro-local nm) that a parent stripe can come close to: the core's M6 metal grown by
        REACH_NM that meets the open area of the abstract (macro minus its M6 OBS) or one of its M6 pin shapes.
  render_tcl(tables, gap_nm) -> POST_PDN_TCL text (pg_core_m6_clear.tcl): after pdngen, for every placed block instance of a
        tabled master (orientation applied from the ODB), every M6 VDD/VSS special wire that comes within GAP_NM (euclid) of a
        table rect without overlapping it is cut back at the end that faces it; M5-M6 / M6-M7 special vias whose M6 enclosure
        crosses the new end are replaced by the existing block via of the same layer trio that fits (most cuts first), else
        removed (counted).  A strap that would vanish whole raises an error.  Rects beside a strap (no end faces them) are counted
        side_skipped and left to the router's spacing rules.
        Output line: PG_CORE_M6_CLEAR trims=N vias_swapped=N vias_removed=N side_skipped=N overlap_skipped=N.
Opt-in: plan partition_types.<t>.core_m6_clear = true (tools/die_plan/gen_phys.py); default off = kit bytes unchanged."""
import json
import math
import sys
from pathlib import Path

GAP_NM = 48
REACH_NM = 96
M6_GDS = 60


def table_from_gds(gds_path, lef_path, reach_nm=REACH_NM):
    """-> {master, w_nm, h_nm, reach_nm, m6: [[x0,y0,x1,y1]]} (run under klayout)"""
    try:
        import pya
    except ImportError:
        import klayout.db as pya
    here = str(Path(tools).resolve()) if "tools" in globals() else str(Path(__file__).resolve().parent)  # noqa: F821
    if here not in sys.path:
        sys.path.insert(0, here)
    import corridor_view as CV
    view = CV.Lef(lef_path)
    core = CV.Core(gds_path, view.master)
    macro = pya.Region(core.box((0, 0, view.w, view.h)))
    reach = (macro - core.region(view.obs_rects("M6")))
    reach += core.region([r for rs in view.pin_rects("M6").values() for r in rs])
    reach = reach.merged().sized(reach_nm * core.nm)
    metal = core.metal(M6_GDS).interacting(reach)
    rects = CV.nm_rects(core, metal)
    return dict(master=view.master, w_nm=round(view.w * 1000), h_nm=round(view.h * 1000), reach_nm=reach_nm,
                m6=[list(r) for r in rects])


# ------------------------------------------------------------------------------------------------ pure geometry (tested)
def gap(a, b):
    """-> (dx, dy, overlap) between two rects (x0, y0, x1, y1): dx, dy >= 0 separations, overlap = positive-area overlap"""
    dx = max(0, b[0] - a[2], a[0] - b[2])
    dy = max(0, b[1] - a[3], a[1] - b[3])
    return dx, dy, (dx == 0 and dy == 0 and a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3])


def _need(across, gap_nm):
    """smallest end separation along the strap that makes the euclid distance >= gap_nm when the sides are `across` apart"""
    if across <= 0:
        return gap_nm
    return math.ceil(math.sqrt(max(gap_nm * gap_nm - across * across, 0)))


def plan_stripe(stripe, rects, gap_nm=GAP_NM):
    """stripe = (x0, y0, x1, y1) of a horizontal or vertical strap -> (new_stripe, report).  The strap is cut back at the end
    facing every rect closer than gap_nm that it does not overlap; a rect beside the strap (overlapping its span) is an
    along-the-run spacing, not an end: listed as `side`, never trimmed.  Mirrors the Tcl of render_tcl."""
    x0, y0, x1, y1 = stripe
    horiz = (x1 - x0) >= (y1 - y0)
    rep = dict(trim_lo=0, trim_hi=0, side=[], overlap=0)
    for r in rects:
        dx, dy, ov = gap(stripe, r)
        if dx == 0 and dy == 0:           # overlapping or abutting: connectivity checks decide, not this rule
            rep["overlap"] += 1
            continue
        if dx * dx + dy * dy >= gap_nm * gap_nm:
            continue
        along, across = (dx, dy) if horiz else (dy, dx)
        if along == 0:                    # beside the strap: a side-spacing question, not an end rule
            rep["side"].append(tuple(r))
            continue
        need = _need(across, gap_nm)
        lo, hi = (0, 2) if horiz else (1, 3)
        if r[lo] >= stripe[hi]:           # rect beyond the high end
            rep["trim_hi"] = max(rep["trim_hi"], stripe[hi] - (r[lo] - need))
        else:
            rep["trim_lo"] = max(rep["trim_lo"], (r[hi] + need) - stripe[lo])
    if horiz:
        new = (x0 + rep["trim_lo"], y0, x1 - rep["trim_hi"], y1)
    else:
        new = (x0, y0 + rep["trim_lo"], x1, y1 - rep["trim_hi"])
    return new, rep


# ------------------------------------------------------------------------------------------------ Tcl
TCL_BODY = r'''
# GENERATED by tools/die_plan/core_m6_clear.py (opt-in plan core_m6_clear): parent M6 PG stripes end >= PGM_GAP nm from the
# REAL M6 metal of the hard cores.  Runs after pdngen (POST_PDN_TCL, global scope).  Idempotent: a second run finds no trim.
uplevel #0 {
set pgm_b [ord::get_db_block]
set pgm_u [expr {[$pgm_b getDbUnitsPerMicron] / 1000.0}]
set pgm_gap [expr {int(ceil($PGM_GAP * $pgm_u))}]
set pgm_bin [expr {int(4000 * $pgm_u)}]
array set pgm_grid {}
set pgm_nrect 0
proc pgm_tf {o w h x y} {
  switch $o {
    R0 {return [list $x $y]} MY {return [list [expr {$w - $x}] $y]} MX {return [list $x [expr {$h - $y}]]}
    R180 {return [list [expr {$w - $x}] [expr {$h - $y}]]}
    default {error "PG_CORE_M6_CLEAR: unsupported orientation $o"}
  }
}
foreach inst [$pgm_b getInsts] {
  set mn [[$inst getMaster] getName]
  if {![info exists ::pgm_tab($mn)]} continue
  set bb [$inst getBBox]
  set o [$inst getOrient]
  set w [[$inst getMaster] getWidth]; set h [[$inst getMaster] getHeight]
  foreach r $::pgm_tab($mn) {
    lassign $r a b c d
    set a [expr {int(round($a * $pgm_u))}]; set b [expr {int(round($b * $pgm_u))}]
    set c [expr {int(round($c * $pgm_u))}]; set d [expr {int(round($d * $pgm_u))}]
    lassign [pgm_tf $o $w $h $a $b] x0 y0
    lassign [pgm_tf $o $w $h $c $d] x1 y1
    set X0 [expr {[$bb xMin] + min($x0, $x1)}]; set X1 [expr {[$bb xMin] + max($x0, $x1)}]
    set Y0 [expr {[$bb yMin] + min($y0, $y1)}]; set Y1 [expr {[$bb yMin] + max($y0, $y1)}]
    for {set i [expr {($X0 - $pgm_gap) / $pgm_bin}]} {$i <= ($X1 + $pgm_gap) / $pgm_bin} {incr i} {
      for {set j [expr {($Y0 - $pgm_gap) / $pgm_bin}]} {$j <= ($Y1 + $pgm_gap) / $pgm_bin} {incr j} {
        lappend pgm_grid($i,$j) [list $X0 $Y0 $X1 $Y1]
      }
    }
    incr pgm_nrect
  }
}
proc pgm_near {x0 y0 x1 y1} {
  global pgm_grid pgm_bin pgm_gap
  set out {}
  for {set i [expr {($x0 - $pgm_gap) / $pgm_bin}]} {$i <= ($x1 + $pgm_gap) / $pgm_bin} {incr i} {
    for {set j [expr {($y0 - $pgm_gap) / $pgm_bin}]} {$j <= ($y1 + $pgm_gap) / $pgm_bin} {incr j} {
      if {[info exists pgm_grid($i,$j)]} { foreach r $pgm_grid($i,$j) { lappend out $r } }
    }
  }
  return [lsort -unique $out]
}
proc pgm_via_m6 {sb} {
  # -> M6 enclosure rect of a special via sbox in die coordinates, or {} when the via has no M6 shape
  set v [$sb getBlockVia]
  if {$v eq "NULL" || $v eq ""} { set v [$sb getTechVia] }
  if {$v eq "NULL" || $v eq ""} { return {} }
  lassign [$sb getViaXY] vx vy
  foreach bx [$v getBoxes] {
    set l [$bx getTechLayer]
    if {$l ne "NULL" && [$l getName] eq "M6"} { return [list [expr {$vx + [$bx xMin]}] [expr {$vy + [$bx yMin]}] [expr {$vx + [$bx xMax]}] [expr {$vy + [$bx yMax]}]] }
  }
  return {}
}
proc pgm_via_trio {v} {
  set s {}
  foreach bx [$v getBoxes] { set l [$bx getTechLayer]; if {$l ne "NULL"} { lappend s [$l getName] } }
  return [lsort -unique $s]
}
proc pgm_cuts {v} {
  set n 0
  foreach bx [$v getBoxes] { set l [$bx getTechLayer]; if {$l ne "NULL" && [string match V* [$l getName]]} { incr n } }
  return $n
}
set pgm_trims 0; set pgm_swapped 0; set pgm_removed 0; set pgm_side 0; set pgm_ovl 0
set pgm_work {}
foreach n {VDD VSS} {
  set net [$pgm_b findNet $n]
  if {$net eq "NULL"} continue
  foreach sw [$net getSWires] {
    foreach b [$sw getWires] {
      if {[$b isVia]} continue
      if {[[$b getTechLayer] getName] ne "M6"} continue
      set x0 [$b xMin]; set y0 [$b yMin]; set x1 [$b xMax]; set y1 [$b yMax]
      set horiz [expr {($x1 - $x0) >= ($y1 - $y0)}]
      set tlo 0; set thi 0
      foreach r [pgm_near $x0 $y0 $x1 $y1] {
        lassign $r a b2 c d
        set dx [expr {max(0, $a - $x1, $x0 - $c)}]; set dy [expr {max(0, $b2 - $y1, $y0 - $d)}]
        if {$dx == 0 && $dy == 0} { incr pgm_ovl; continue }
        if {$dx * $dx + $dy * $dy >= $pgm_gap * $pgm_gap} continue
        if {$horiz} { set along $dx; set across $dy } else { set along $dy; set across $dx }
        if {$along == 0} { incr pgm_side; continue }
        set need [expr {$across == 0 ? $pgm_gap : int(ceil(sqrt($pgm_gap * $pgm_gap - $across * $across)))}]
        if {$horiz} {
          if {$a >= $x1} { set t [expr {$x1 - ($a - $need)}]; if {$t > $thi} { set thi $t } } else { set t [expr {($c + $need) - $x0}]; if {$t > $tlo} { set tlo $t } }
        } else {
          if {$b2 >= $y1} { set t [expr {$y1 - ($b2 - $need)}]; if {$t > $thi} { set thi $t } } else { set t [expr {($d + $need) - $y0}]; if {$t > $tlo} { set tlo $t } }
        }
      }
      if {$tlo > 0 || $thi > 0} {
        if {$horiz} { set nx0 [expr {$x0 + $tlo}]; set nx1 [expr {$x1 - $thi}]; set ny0 $y0; set ny1 $y1 } else { set nx0 $x0; set nx1 $x1; set ny0 [expr {$y0 + $tlo}]; set ny1 [expr {$y1 - $thi}] }
        if {$nx1 - $nx0 <= 0 || $ny1 - $ny0 <= 0} { error "PG_CORE_M6_CLEAR: strap $n $x0 $y0 $x1 $y1 would be removed whole" }
        lappend pgm_work [list $sw $b $n $x0 $y0 $x1 $y1 $nx0 $ny0 $nx1 $ny1]
      }
    }
  }
}
foreach w $pgm_work {
  lassign $w sw b n x0 y0 x1 y1 nx0 ny0 nx1 ny1
  set lay [$b getTechLayer]; set st [$b getWireShapeType]
  # vias of this net on the strap whose M6 enclosure crosses the new boundary
  foreach sw2 [[$pgm_b findNet $n] getSWires] {
    foreach vb [$sw2 getWires] {
      if {![$vb isVia]} continue
      set e [pgm_via_m6 $vb]
      if {$e eq {}} continue
      lassign $e ea eb ec ed
      if {!($ea < $x1 && $ec > $x0 && $eb < $y1 && $ed > $y0)} continue          ;# not on this strap
      if {$ea >= $nx0 && $ec <= $nx1 && $eb >= $ny0 && $ed <= $ny1} continue    ;# still inside
      set old [$vb getBlockVia]
      set trio {}; if {$old ne "NULL" && $old ne ""} { set trio [pgm_via_trio $old] }
      lassign [$vb getViaXY] vx vy
      set best ""; set bestc -1
      if {$trio ne {}} {
        foreach cand [$pgm_b getVias] {
          if {[pgm_via_trio $cand] ne $trio} continue
          set m6 {}
          foreach bx [$cand getBoxes] { set l [$bx getTechLayer]; if {$l ne "NULL" && [$l getName] eq "M6"} { set m6 [list [expr {$vx + [$bx xMin]}] [expr {$vy + [$bx yMin]}] [expr {$vx + [$bx xMax]}] [expr {$vy + [$bx yMax]}]] } }
          if {$m6 eq {}} continue
          lassign $m6 ca cb cc cd
          if {$ca < $nx0 || $cc > $nx1 || $cb < $ny0 || $cd > $ny1} continue
          # the via must not grow any other layer past the old one on the stripe's span (cut array 1 .. old+)
          set k [pgm_cuts $cand]
          if {$k > $bestc} { set bestc $k; set best $cand }
        }
      }
      set vst [$vb getWireShapeType]
      if {$best ne ""} {
        odb::dbSBox_create $sw2 $best $vx $vy $vst
        odb::dbSBox_destroy $vb
        incr pgm_swapped
      } else {
        odb::dbSBox_destroy $vb
        incr pgm_removed
      }
    }
  }
  odb::dbSBox_create $sw $lay $nx0 $ny0 $nx1 $ny1 $st
  odb::dbSBox_destroy $b
  incr pgm_trims
}
puts "PG_CORE_M6_CLEAR trims=$pgm_trims vias_swapped=$pgm_swapped vias_removed=$pgm_removed side_skipped=$pgm_side overlap_skipped=$pgm_ovl rects=$pgm_nrect gap_nm=$PGM_GAP"
}
'''


def render_tcl(tables, gap_nm=GAP_NM):
    """tables = [table_from_gds dict] -> the post-pdn Tcl text"""
    head = ["# tables: master -> M6 rects of the real core, macro-local nm (core_m6_clear.table_from_gds)", "uplevel #0 {"]
    for t in sorted(tables, key=lambda t: t["master"]):
        rows = " ".join("{%d %d %d %d}" % tuple(r) for r in t["m6"])
        head.append("set ::pgm_tab(%s) [list %s]" % (t["master"], rows))
    head.append("}")
    return "\n".join(head) + "\n" + TCL_BODY.replace("$PGM_GAP", str(int(gap_nm)))


def stage_kit(kd, masters=None, gap_nm=GAP_NM, tools_dir=None, image=None):
    """kit step (gen_phys, opt-in plan type key core_m6_clear): a table of the real M6 metal of every kit macros/<m>.lef that has a
    macros/<m>.gds beside it and some M6 within reach of its open area / pins, and the post-pdn Tcl kd/pg_core_m6_clear.tcl.
    Masters with no such metal are listed and not tabled.  -> receipt rows; the receipt is kd/core_m6_clear.json"""
    import hashlib
    from core_cut_keepout import _link_or_copy, pack_gds, run_klayout
    macros = Path(kd) / "macros"
    tabdir = Path(kd) / "core_m6"
    tabdir.mkdir(exist_ok=True)
    for l in sorted(macros.glob("*.lef")):           # a view without its GDS beside it: the pack entry of exactly these bytes (as merged_gds_drc)
        if not l.with_suffix(".gds").is_file() and (masters is None or l.stem in masters):
            g = pack_gds(l, hashlib.sha256(l.read_bytes()).hexdigest())
            if g is not None:
                _link_or_copy(g, l.with_suffix(".gds"))
    todo = [l for l in sorted(macros.glob("*.lef")) if l.with_suffix(".gds").is_file() and (masters is None or l.stem in masters)]
    jobs = [dict(gds="macros/" + l.with_suffix(".gds").name, lef="macros/" + l.name, out="core_m6/" + l.stem + ".m6.json") for l in todo]
    run_klayout("core_m6_clear.py", jobs, kd, tools_dir, image)
    tables, rows = [], []
    for l in todo:
        p = tabdir / (l.stem + ".m6.json")
        t = json.loads(p.read_text())
        rows.append(dict(master=l.stem, m6_rects=len(t["m6"]), lef_sha256=hashlib.sha256(l.read_bytes()).hexdigest(),
                         gds_sha256=hashlib.sha256(l.with_suffix(".gds").read_bytes()).hexdigest(), table_sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
        if t["m6"]:
            tables.append(t)
    if tables:
        (Path(kd) / "pg_core_m6_clear.tcl").write_text(render_tcl(tables, gap_nm))
    (Path(kd) / "core_m6_clear.json").write_text(json.dumps(dict(schema="opentallas.core_m6_clear.v1", gap_nm=gap_nm, reach_nm=REACH_NM,
                                                               tcl=bool(tables), rows=rows), indent=1) + "\n")
    return rows


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("render")
    r.add_argument("tables", nargs="+")
    r.add_argument("--out", required=True)
    r.add_argument("--gap-nm", type=int, default=GAP_NM)
    a = ap.parse_args(argv)
    tabs = [json.load(open(p)) for p in a.tables]
    Path(a.out).write_text(render_tcl(tabs, a.gap_nm))
    print("CORE-M6-CLEAR", {t["master"]: len(t["m6"]) for t in tabs})
    return 0


if __name__ == "__main__":
    if "gds" in globals() and "out" in globals():     # klayout -r with -rd gds= lef= out=
        json.dump(table_from_gds(gds, lef), open(out, "w"), separators=(",", ":"))  # noqa: F821
        print("CORE-M6-TABLE", out)
    else:
        sys.exit(main())
