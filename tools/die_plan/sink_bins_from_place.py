#!/usr/bin/env python3
"""Rebuild a type's clock sink bins from a PLACED kit (QC-PLAN-R3, COORD 11-20 / FABLE-CLOSURE lever 4).

Density taps are solved from clock.sink_bins_file.  When the bins were taken from an older build (other RTL, other macro
sites), the taps are planned for the wrong load: PRECHECK STALE-BINS on QC N46R3, e.g. sle_st_a_v1 kits see 25,855 clock
sinks where the plan bins hold 97,712 (0.26x), sle_ctl 1.69x.  This tool reads the newest placed DB of the type
(3_place.odb), takes every standard-cell sink on the die clock nets (clk, clk_t<i>; macro clock pins and edge-clock
fclk_in* ring flops are not on those nets), and writes the bins file in the existing form
{bin_um, n, bins: [[x_centre, y_centre, count]], type, placed_kit, source}.

  dump  ODB OUT.tsv [--image openroad/orfs:latest]   (docker OpenROAD; one line per sink: net inst master x y, um)
        [--follow OUT.follow.tsv [--follow-re RE]]: also the follower edges clock_taps.tcl ct_follow votes on (relay, register reached
        through its output buf/inv tree), in instance order, for tap_cohort_assign.py --as-built --followers (P-TAP-MODEL-UNDERREAD)
  bins  TSV --type T --out FILE [--bin-um 10.8] [--placed-kit K] [--source S] [--native-only]
        --native-only: drop the plan-row instances (sink_bins_compose.ROW_INST_RE: stations, lane pads, hop lockups, landing
        rings), so the file holds native logic only and sink_bins_compose.py adds the rows at their sites (FABLE-CBC-QK-0130 s7)
  apply PLAN OUT --bins TYPE=FILE [...] [--report R.json]   set clock.sink_bins_file AND re-point the tap-named rows the
        re-derived taps invalidate (retap.py: forwarded clock outputs, reset consumer taps) in the same step.  Run from
        the tree root the bins paths are relative to.
"""
import argparse
import json
import math
import os
import subprocess
import sys
import tempfile
from pathlib import Path

NET_RE = r"^clk(_t[0-9]+)?$"
FOLLOW_RE = r"(?:^|[/.])(u_rrl_[0-9]+)[/.]"      # clock_taps.tcl default OT_TAP_FOLLOW_RE

TCL = r"""read_db /in/db.odb
set blk [ord::get_db_block]
set dbu [$blk getDbUnitsPerMicron]
set f [open /out/sinks.tsv w]
foreach net [$blk getNets] {
  set n [$net getName]
  if {![regexp {%s} $n]} continue
  foreach it [$net getITerms] {
    if {![$it isInputSignal]} continue
    set i [$it getInst]; set m [$i getMaster]
    if {[$m isBlock]} continue
    set b [$i getBBox]
    puts $f [format "%%s\t%%s\t%%s\t%%.3f\t%%.3f" $n [$i getName] [$m getName] [expr {([$b xMin] + [$b xMax]) / 2.0 / $dbu}] [expr {([$b yMin] + [$b yMax]) / 2.0 / $dbu}]]
  }
}
close $f
""" % NET_RE


# clock_taps.tcl ct_follow, as a read-only dump: for every instance matching the follow regex that has a die-clock input pin, walk its
# output nets through BUF / INV / HB cells and write one line per die-clock-clocked instance input reached (one vote each).
FOLLOW_TCL = r"""proc clk_pin {inst} {
  foreach it [$inst getITerms] {
    set n [$it getNet]
    if {$n ne "NULL" && $n ne "" && [regexp {%s} [$n getName]] && [[$it getMTerm] getIoType] eq "INPUT"} { return $it }
  }
  return ""
}
set fre {@FOLLOW_RE@}
set f [open /out/follow.tsv w]
foreach inst [$blk getInsts] {
  if {![regexp -- $fre [$inst getName]] || [clk_pin $inst] eq ""} continue
  set seen {}; set todo {}
  foreach it [$inst getITerms] { if {[[$it getMTerm] getIoType] eq "OUTPUT" && [$it getNet] ne "NULL"} { lappend todo [$it getNet] } }
  while {[llength $todo]} {
    set n [lindex $todo 0]; set todo [lrange $todo 1 end]
    if {[dict exists $seen [$n getName]]} continue
    dict set seen [$n getName] 1
    foreach it [$n getITerms] {
      if {[[$it getMTerm] getIoType] ne "INPUT"} continue
      set li [$it getInst]
      if {[regexp {^(BUF|INV|HB)} [[$li getMaster] getName]]} {
        foreach o [$li getITerms] { if {[[$o getMTerm] getIoType] eq "OUTPUT" && [$o getNet] ne "NULL"} { lappend todo [$o getNet] } }
        continue
      }
      if {[clk_pin $li] ne ""} { puts $f "[$inst getName]\t[$li getName]" }
    }
  }
}
close $f
""" % NET_RE


def dump_tcl(follow_re=None):
    """the dump script; follow_re (None / "" = off) appends the follower-edge dump"""
    if not follow_re:
        return TCL
    if follow_re.count("{") != follow_re.count("}"):
        raise SystemExit("follow regex has unbalanced braces: " + follow_re)
    return TCL + FOLLOW_TCL.replace("@FOLLOW_RE@", follow_re)


def dump(odb, out, image="openroad/orfs:latest", follow=None, follow_re=FOLLOW_RE):
    odb = Path(odb).resolve(); out = Path(out).resolve()
    with tempfile.TemporaryDirectory(dir=os.environ.get("TMPDIR")) as td:
        Path(td, "dump.tcl").write_text(dump_tcl(follow_re if follow else None))
        cmd = ["docker", "run", "--rm", "-v", f"{odb}:/in/db.odb:ro", "-v", f"{td}:/out", image, "bash", "-lc",
               "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -no_init -exit /out/dump.tcl > /out/log 2>&1; "
               "rc=$?; chown -R %d:%d /out; exit $rc" % (os.getuid(), os.getgid())]
        rc = subprocess.call(cmd)
        if rc:
            sys.stderr.write(Path(td, "log").read_text()[-2000:] if Path(td, "log").exists() else "")
            raise SystemExit(f"openroad dump rc {rc}")
        out.write_text(Path(td, "sinks.tsv").read_text())
        if follow and follow_re:
            Path(follow).write_text(Path(td, "follow.tsv").read_text())
        elif follow:
            Path(follow).write_text("")              # follow_re "": the follower pass is off in this form
    return out


def bins(rows, bin_um=10.8):
    """rows [(x, y)] -> [[x_centre, y_centre, count]] sorted by (x, y), the binsrep form"""
    acc = {}
    for x, y in rows:
        k = (round((math.floor(x / bin_um) + .5) * bin_um, 3), round((math.floor(y / bin_um) + .5) * bin_um, 3))
        acc[k] = acc.get(k, 0) + 1
    return [[x, y, n] for (x, y), n in sorted(acc.items())]


def read_tsv(path, native_only=False):
    out = []
    row_re = None
    if native_only:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from sink_bins_compose import ROW_INST_RE as row_re
    for line in Path(path).read_text().splitlines():
        p = line.split("\t")
        if len(p) == 5 and not (row_re is not None and row_re.search(p[1])):
            out.append((float(p[3]), float(p[4])))
    return out


def apply_bins(raw, bins_map, plan_path=None, taps_fn=None, tree_fn=None):
    """Set clock.sink_bins_file of each TYPE in bins_map {type: path} on plan dict raw (in place) and, in the SAME step,
    re-point the tap-named references the re-derived taps invalidate (retap.repoint: forwarded clock outputs and
    reset consumer taps) and re-solve + republish the collector_tree (reset tree) of every type whose taps moved.  -> {type: [[where, key, was, now, um]]}"""
    import copy
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import retap
    old = copy.deepcopy(raw)
    for tn, f in bins_map.items():
        if tn not in raw["partition_types"]:
            raise SystemExit(f"apply: type {tn} not in plan")
        raw["partition_types"][tn].setdefault("clock", {})["sink_bins_file"] = f
    return retap.repoint(old, raw, plan_path, plan_path, types=set(bins_map), taps_fn=taps_fn, tree_fn=tree_fn)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("dump"); d.add_argument("odb"); d.add_argument("out"); d.add_argument("--image", default="openroad/orfs:latest")
    d.add_argument("--follow", metavar="OUT.follow.tsv"); d.add_argument("--follow-re", default=FOLLOW_RE, help="OT_TAP_FOLLOW_RE of the form")
    b = sub.add_parser("bins"); b.add_argument("tsv"); b.add_argument("--type", required=True); b.add_argument("--out", required=True)
    b.add_argument("--bin-um", type=float, default=10.8); b.add_argument("--placed-kit", default=""); b.add_argument("--source", default="")
    b.add_argument("--native-only", action="store_true")
    p = sub.add_parser("apply"); p.add_argument("plan"); p.add_argument("out")
    p.add_argument("--bins", action="append", required=True, metavar="TYPE=FILE"); p.add_argument("--report")
    a = ap.parse_args(argv)
    if a.cmd == "apply":
        raw = json.loads(Path(a.plan).read_text())
        rep = apply_bins(raw, dict(x.split("=", 1) for x in a.bins), a.plan)
        Path(a.out).write_text(json.dumps(raw, indent=1) + "\n")
        if a.report:
            Path(a.report).write_text(json.dumps(rep, indent=1) + "\n")
        print("APPLY bins", len(a.bins), "retap types", len(rep), "refs", sum(len(c) for c in rep.values()))
        return 0
    if a.cmd == "dump":
        dump(a.odb, a.out, a.image, a.follow, a.follow_re); print("DUMP", a.out, len(read_tsv(a.out)))
        return 0
    rows = read_tsv(a.tsv, a.native_only)
    if not rows:
        raise SystemExit("no clock sinks in " + a.tsv)
    doc = dict(bin_um=a.bin_um, n=len(rows), bins=bins(rows, a.bin_um), type=a.type, placed_kit=a.placed_kit or a.type,
               source=a.source or f"sink_bins_from_place.py {a.tsv}")
    if a.native_only:
        doc["native_only"] = True
    Path(a.out).write_text(json.dumps(doc) + "\n")
    print("BINS", a.type, doc["n"], len(doc["bins"]), a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
