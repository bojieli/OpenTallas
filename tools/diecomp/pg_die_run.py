#!/usr/bin/env python3
"""Whole-die supply extraction kit from a die PG pass: top.v + run.tcl (real pdngen on the abstracts named by --lef,
every plan partition placed) beside pdn.tcl / plan_pg.json written by pdn.py --out.

  pg_die_run.py --plan OUT/plan_pg.json --out OUT --lef MODULE=/path.lef ... [--tracks tracks.tcl]
then (container with openroad)  openroad -no_init -exit OUT/run.tcl ; PGX_ODB=OUT/pdn_grid.odb PGX_PLAN=OUT/plan_pg.json
PGX_OUT=OUT openroad -no_init -python -exit pg_dump.py ; pg_cc OUT [--trace INST PIN]
"""
import argparse
import json
from pathlib import Path

PLATFORM = "/OpenROAD-flow-scripts/flow/platforms/asap7"
PLACE = ("proc ot_place {n x y o} { set b [ord::get_db_block]; set i [$b findInst $n]; if {$i eq \"NULL\"} {error \"no inst $n\"}; "
         "$i setOrient $o; set d [[$b getTech] getDbUnitsPerMicron]; set X [expr {round($x*$d)}]; set Y [expr {round($y*$d)}]; "
         "$i setLocation $X $Y; set bb [$i getBBox]; $i setLocation [expr {2*$X - [$bb xMin]}] [expr {2*$Y - [$bb yMin]}]; "
         "set bb [$i getBBox]; if {[$bb xMin] != $X || [$bb yMin] != $Y} {error \"OT_PLACE_MISMATCH $n\"}; "
         "$i setPlacementStatus FIRM }")


def build(plan, lefs, tracks, work):
    """-> (top.v, run.tcl) text.  Every instantiated module needs an abstract."""
    types = plan["partition_types"]
    need = sorted({types[p["type"]]["module"] for p in plan["partitions"]})
    missing = [m for m in need if m not in lefs]
    if missing:
        raise SystemExit(f"no abstract for {missing}")
    top = "module die_pg_top ();\n" + "".join(f"  {types[p['type']]['module']} {p['name']} ();\n" for p in plan["partitions"]) + "endmodule\n"
    w, h = plan["die"]["outline_um"]
    t = ["set t0 [clock seconds]", f"read_lef {PLATFORM}/lef/asap7_tech_1x_201209.lef",
         f"read_lef {PLATFORM}/lef/asap7sc7p5t_28_R_1x_220121a.lef"]
    t += [f"read_lef {lefs[m]}" for m in need]
    t += [f"read_verilog {work}/top.v", "link_design die_pg_top",
          f"initialize_floorplan -die_area {{0 0 {w} {h}}} -core_area {{0 0 {w} {h}}} -site asap7sc7p5t",
          f"source {tracks}", PLACE]
    t += [f"ot_place {p['name']} {p['origin_um'][0]} {p['origin_um'][1]} {p.get('orient', 'R0')}" for p in plan["partitions"]]
    t += ["puts \"OT_T placed [expr {[clock seconds]-$t0}]\"", f"source {work}/pdn.tcl", "pdngen",
          "if {[llength [info procs ot_pg_connect_pins]]} { ot_pg_connect_pins }",
          "puts \"OT_T pdngen [expr {[clock seconds]-$t0}]\"", f"write_db {work}/pdn_grid.odb", "puts OT_DONE"]
    return top, "\n".join(t) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--plan", required=True)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--lef", action="append", default=[])
    ap.add_argument("--tracks", required=True)
    ap.add_argument("--work", help="path of --out as the container sees it (default: --out)")
    a = ap.parse_args(argv)
    top, run = build(json.load(open(a.plan)), dict(x.split("=", 1) for x in a.lef), a.tracks, a.work or a.out.resolve())
    (a.out / "top.v").write_text(top)
    (a.out / "run.tcl").write_text(run)


if __name__ == "__main__":
    main()
