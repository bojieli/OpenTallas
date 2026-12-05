#!/usr/bin/env python3
"""Re-time a signed hard core with the parent's wires present over it (CORRIDOR-GATE 12-05, Fable review R3 Q7, the HARD part).

A core is signed alone: its extraction never saw the wires a parent later routes over it (M6/M7 through the exact view, M4/M5
through an access corridor).  Those wires add capacitance to core nets and couple to them.  This tool measures what that does
to the signed core's own register-to-register timing; it changes nothing and gates nothing (REPORT ONLY).

  1 segments   openroad -python corridor_retime.py segments --parent P/6_final.odb --master M --out seg.tsv
               every routed wire shape of the parent (all nets, no vias) cut to each instance of M and moved into core
               coordinates (instance transform inverted) -> TSV inst, net, sigtype, layer, x0 y0 x1 y1 (core dbu)
  2 tcl        corridor_retime.py tcl --out DIR      writes rcx.tcl and sta.tcl (ORFS image, ASAP7 rcx rules):
               rcx.tcl  VARIANT=base: the signed core ODB as is;  VARIANT=cross: + one net per parent shape (centre line at
                        layer default width, two block terminals), then extract_parasitics -coupling_threshold 0, write_spef
               sta.tcl  one clock on CLOCK_PORTS, 60 ps setup / 25 ps hold uncertainty, propagated, SPEF; TT max / FF min;
                        worst slack, violator counts and per-endpoint slack TSV.  Same frame for every variant.
  3 miller     corridor_retime.py miller --spef cross.spef --out cross_m2.spef --factor 2 [--prefix CG_AGG_]
               couplings between a core net and a parent wire are multiplied (2 = parent wire switching against the victim,
               0 = switching with it); OpenSTA then grounds every coupling at factor 1, so base / cross / cross_m2 /
               cross_m0 bound the quiet, opposing and aiding aggressor cases.  Core-internal couplings are untouched.
  4 report     corridor_retime.py report --dir DIR --out retime.json   per corner and variant: worst slack, endpoints below
               the gate (TT -42 ps, FF 0 ps), worst per-endpoint loss against base, parent shapes by layer.
Limits (stated in the report): static bound, not a noise analysis (no aggressor timing windows, no glitch check); parent vias
and parent wires outside the core outline are not modelled; wire width = layer default; the frame is internal reg-to-reg with
one ideal-source clock, not the kit SDC (IO paths of the core are judged by the parent's own STA through the Liberty view).
"""
import argparse
import collections
import json
import re
import sys
from pathlib import Path

PREFIX = "CG_AGG_"

RCX_TCL = r'''# corridor_retime.py rcx.tcl : VARIANT=base|cross  CORE_ODB  SEG_TSV  OUT_DIR  [AGG_LAYERS "M4 M5 M6 M7"]
read_db $::env(CORE_ODB)
set block [ord::get_db_block]
set tech [ord::get_db_tech]
if {$::env(VARIANT) ne "base"} {
  set want [expr {[info exists ::env(AGG_LAYERS)] ? $::env(AGG_LAYERS) : ""}]
  set fh [open $::env(SEG_TSV)]
  set n 0; set skipped 0
  while {[gets $fh row] >= 0} {
    lassign [split $row "\t"] inst pnet sig lname x0 y0 x1 y1
    if {$inst ne $::env(INSTANCE)} continue
    if {$want ne "" && [lsearch -exact $want $lname] < 0} continue
    set layer [$tech findLayer $lname]
    set w [expr {$x1 - $x0}]; set h [expr {$y1 - $y0}]
    if {$w >= $h} { set hw [expr {$h / 2}]; set ax [expr {$x0 + $hw}]; set bx [expr {$x1 - $hw}]; set ay [expr {$y0 + $hw}]; set by $ay
    } else        { set hw [expr {$w / 2}]; set ay [expr {$y0 + $hw}]; set by [expr {$y1 - $hw}]; set ax [expr {$x0 + $hw}]; set bx $ax }
    if {$ax == $bx && $ay == $by} { incr skipped; continue }
    set name CG_AGG_[incr n]
    set net [odb::dbNet_create $block $name]
    set wire [odb::dbWire_create $net]
    set enc [odb::dbWireEncoder]
    $enc begin $wire
    $enc newPath $layer ROUTED
    foreach x [list $ax $bx] y [list $ay $by] sfx {A B} io {INPUT OUTPUT} {
      set t [odb::dbBTerm_create $net ${name}_$sfx]
      $t setIoType $io
      set bp [odb::dbBPin_create $t]
      $bp setPlacementStatus FIRM
      odb::dbBox_create $bp $layer [expr {$x-1}] [expr {$y-1}] [expr {$x+1}] [expr {$y+1}]
      $enc addPoint $x $y
      $enc addBTerm $t
    }
    $enc end
  }
  close $fh
  puts "CG_RETIME added $n parent conductors, skipped $skipped zero-length"
  write_db $::env(OUT_DIR)/$::env(VARIANT).odb
}
define_process_corner -ext_model_index 0 X
extract_parasitics -ext_model_file /OpenROAD-flow-scripts/flow/platforms/asap7/rcx_patterns.rules -coupling_threshold 0
write_spef $::env(OUT_DIR)/$::env(VARIANT).spef
puts "CG_RETIME rcx $::env(VARIANT) done"
'''

STA_TCL = r'''# corridor_retime.py sta.tcl : DB SPEF CORNER=tt|ff TAG OUT_DIR CLOCK_PORTS LIBS
foreach lib $::env(LIBS) {read_liberty $lib}
read_db $::env(DB)
set ports {}
foreach p $::env(CLOCK_PORTS) { foreach q [get_ports $p] { lappend ports $q } }
if {![llength $ports]} {error "no clock port"}
create_clock -name clk -period 833 $ports
set_clock_uncertainty 60 -setup [get_clocks clk]
set_clock_uncertainty 25 -hold [get_clocks clk]
set_propagated_clock [get_clocks clk]
read_spef $::env(SPEF)
set mode [expr {$::env(CORNER) eq "tt" ? "max" : "min"}]
set gate [expr {$::env(CORNER) eq "tt" ? -42.0 : 0.0}]
set regs [llength [all_registers]]; set cregs [llength [all_registers -clock clk]]
set f [open $::env(OUT_DIR)/$::env(TAG).$::env(CORNER).tsv w]
set n 0; set below 0
foreach e [find_timing_paths -path_delay $mode -group_path_count 400000 -endpoint_path_count 1 -slack_max 150] {
  set s [sta::time_sta_ui [$e slack]]
  puts $f "$s\t[get_full_name [$e pin]]"
  incr n; if {$s < $gate} {incr below}
}
close $f
report_checks -path_delay $mode -group_path_count 3 -format full_clock_expanded -fields {capacitance slew} > $::env(OUT_DIR)/$::env(TAG).$::env(CORNER).rpt
puts "CG_RETIME_STA tag $::env(TAG) corner $::env(CORNER) mode $mode worst [sta::time_sta_ui [sta::worst_slack_cmd $mode]] tns [sta::time_sta_ui [sta::total_negative_slack_cmd $mode]] below_gate $below listed $n registers $regs clocked $cregs clock_ports [llength $ports]"
'''


def segments(a):
    import odb                                   # inside openroad -python
    db = odb.dbDatabase.create()
    odb.read_db(db, a.parent)
    block = db.getChip().getBlock()
    insts = [i for i in block.getInsts() if i.getMaster().getName() == a.master]
    if not insts:
        raise SystemExit("no instance of %s in %s" % (a.master, a.parent))
    frames = []
    flip = {"R0": (1, 1), "R180": (-1, -1), "MY": (-1, 1), "MX": (1, -1)}     # each its own inverse
    for i in insts:
        t = i.getTransform()
        o, off, b = str(t.getOrient()), t.getOffset(), i.getBBox()
        if o not in flip:
            raise SystemExit("instance %s orientation %s not supported" % (i.getName(), o))
        sx, sy = flip[o]
        ox, oy = (off[0], off[1]) if isinstance(off, (list, tuple)) else (off.getX(), off.getY())
        m = i.getMaster()
        xs, ys = sorted((ox, ox + sx * m.getWidth())), sorted((oy, oy + sy * m.getHeight()))
        if (xs[0], ys[0], xs[1], ys[1]) != (b.xMin(), b.yMin(), b.xMax(), b.yMax()):       # the transform model must give the placed box
            raise SystemExit("instance %s: transform model does not reproduce its bbox" % i.getName())
        frames.append((i.getName(), odb.Rect(b.xMin(), b.yMin(), b.xMax(), b.yMax()), (sx, sy, ox, oy), o))
    count = collections.Counter()
    with open(a.out, "w") as out:
        for net in block.getNets():
            wire = net.getWire()
            if wire is None:
                continue
            sig = str(net.getSigType())
            itr, path, ps = odb.dbWirePathItr(), odb.dbWirePath(), odb.dbWirePathShape()
            itr.begin(wire)
            while itr.getNextPath(path):
                while itr.getNextShape(ps):
                    shape = ps.shape
                    if shape.isVia() or shape.getTechLayer() is None:
                        continue
                    layer = shape.getTechLayer().getName()
                    r = odb.Rect(shape.xMin(), shape.yMin(), shape.xMax(), shape.yMax())
                    for name, bb, tinv, _ in frames:
                        if r.xMax() <= bb.xMin() or r.xMin() >= bb.xMax() or r.yMax() <= bb.yMin() or r.yMin() >= bb.yMax():
                            continue
                        sx, sy, ox, oy = tinv
                        xs = sorted((sx * (max(r.xMin(), bb.xMin()) - ox), sx * (min(r.xMax(), bb.xMax()) - ox)))
                        ys = sorted((sy * (max(r.yMin(), bb.yMin()) - oy), sy * (min(r.yMax(), bb.yMax()) - oy)))
                        out.write("%s\t%s\t%s\t%s\t%d\t%d\t%d\t%d\n" % (name, net.getName(), sig, layer, xs[0], ys[0], xs[1], ys[1]))
                        count[(name, layer)] += 1
    meta = dict(parent=a.parent, master=a.master, dbu_per_um=block.getDbUnitsPerMicron(),
                instances={n: dict(orient=o, bbox=[bb.xMin(), bb.yMin(), bb.xMax(), bb.yMax()]) for n, bb, _, o in frames},
                shapes={"%s %s" % k: v for k, v in sorted(count.items())})
    Path(a.out + ".json").write_text(json.dumps(meta, indent=1) + "\n")
    print("CG_RETIME segments", json.dumps(meta["shapes"]))
    return 0


def tcl(a):
    d = Path(a.out)
    d.mkdir(parents=True, exist_ok=True)
    (d / "rcx.tcl").write_text(RCX_TCL)
    (d / "sta.tcl").write_text(STA_TCL)
    return 0


def miller_stream(src, dst, factor, prefix=PREFIX):
    """copy a SPEF, multiplying every coupling cap that has exactly one side on a net / port whose name starts with prefix
    -> (couplings scaled, their capacitance sum before scaling)"""
    agg, n, tot = set(), 0, 0.0
    section = None
    for ln in src:
        s = ln.split()
        if s and s[0].startswith("*") and s[0][1:2].isalpha():
            section = s[0]
            if section == "*D_NET":
                section = "*D_NET"
        if section == "*NAME_MAP" and len(s) == 2 and s[0][1:].isdigit():
            if s[1].startswith(prefix):
                agg.add(s[0])
        elif section == "*CAP" and len(s) == 4 and s[0].isdigit():
            a_, b_ = s[1].split(":")[0], s[2].split(":")[0]       # a mapped id, or a literal port name (OpenRCX writes ports unmapped)
            if (a_ in agg or a_.startswith(prefix)) != (b_ in agg or b_.startswith(prefix)):
                v = float(s[3])
                n += 1
                tot += v
                ln = "%s %s %s %.6g\n" % (s[0], s[1], s[2], v * factor)
        dst.write(ln)
    return n, tot


def miller(a):
    with open(a.spef) as src, open(a.out, "w") as dst:
        n, tot = miller_stream(src, dst, a.factor, a.prefix)
    print("CG_RETIME miller factor %g: %d couplings to parent wires, %.6g (SPEF cap units) before scaling" % (a.factor, n, tot))
    return 0 if n else 1


def read_tsv(p):
    out = {}
    for ln in Path(p).read_text().splitlines():
        s, pin = ln.split("\t")
        out[pin] = float(s)
    return out


def report(a):
    d = Path(a.dir)
    res = dict(tool="corridor_retime.py", frame="internal reg-to-reg, one clock 833 ps, 60/25 ps uncertainty, propagated; TT max, FF min; "
               "couplings grounded at factor 1 after scaling parent-wire couplings by the variant's Miller factor", corners={})
    for corner, gate in (("tt", -42.0), ("ff", 0.0)):
        base = d / ("base.%s.tsv" % corner)
        if not base.is_file():
            continue
        b = read_tsv(base)
        row = {}
        for f in sorted(d.glob("*.%s.tsv" % corner)):
            tag = f.name.split(".")[0]
            v = read_tsv(f)
            loss = sorted(((b[p] - s, p) for p, s in v.items() if p in b), reverse=True)
            row[tag] = dict(worst_ps=min(v.values()) if v else None, endpoints_listed=len(v), below_gate=sum(1 for s in v.values() if s < gate),
                            worst_loss_vs_base_ps=round(loss[0][0], 3) if loss else None, worst_loss_endpoint=loss[0][1] if loss else None,
                            endpoints_losing_over_5ps=sum(1 for x, _ in loss if x > 5.0), endpoints_losing_over_1ps=sum(1 for x, _ in loss if x > 1.0))
        res["corners"][corner] = dict(gate_ps=gate, variants=row)
    for j in d.glob("*.tsv.json"):
        res["parent_shapes"] = json.loads(j.read_text())
    Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res, indent=1))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("segments")
    s.add_argument("--parent", required=True)
    s.add_argument("--master", required=True)
    s.add_argument("--out", required=True)
    t = sub.add_parser("tcl")
    t.add_argument("--out", required=True)
    m = sub.add_parser("miller")
    m.add_argument("--spef", required=True)
    m.add_argument("--out", required=True)
    m.add_argument("--factor", type=float, default=2.0)
    m.add_argument("--prefix", default=PREFIX)
    r = sub.add_parser("report")
    r.add_argument("--dir", required=True)
    r.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    return dict(segments=segments, tcl=tcl, miller=miller, report=report)[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
