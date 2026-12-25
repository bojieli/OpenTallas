#!/usr/bin/env python3
"""die_stack13_grt: die global route on the adopted stack, ASAP7 + 4 added layers (tools/die_plan/stack13.py; OWNER 12-08).
Every value above M9 is ASSUMED.

  die_stack13_grt.py COMBO.tcl KIT_TRACKS.tcl OUT.tcl [--lef /s13/stack13.lef]
      the combined die script (signal kit + die clock tree) in its 13-layer form: stack13 tech LEF and M10-M13 tracks,
      die signals M4-M11 (M10 / M11 over blocks that do not use them: a block's own obstructions keep the die off),
      die clock AND reset on the thick pair M12-M13, no die obstruction or withheld capacity on M8 / M9.
  die_stack13_grt.py --after-pg OUT.tcl
      the second global route, on the die database that carries the die power grid (die_pg_stack13.py):
      reads /in/die_pg.odb, writes /out/ckpt_grt.odb and /out/route.guide (needs LIBDIR).
Fails closed if any expected line of the input script is absent or repeated."""
import argparse
import re
import sys
from pathlib import Path

import stack13
from die_stack14_grt import RESET_NET_RE

SIGNAL, CLOCK = "M4-M11", "M12-M13"
ADJ = ((10, 0.1), (11, 0.1), (12, 0.2), (13, 0.2))
LAYERS_RE = re.compile(r"set_routing_layers -signal M4-M[789] -clock M8-M9")
LAST_ADJ = "set_global_routing_layer_adjustment M9 0.4\n"
TRACKS = "source /work/grt/tracks.tcl"
GRT_RE = re.compile(r"(?m)^[^#\n]*\bglobal_route\b")
TOP_TCL = r'''# STACK13: die reset on the clock layers; nothing die-level on M8 / M9
set ot_blk [ord::get_db_block]
set ot_n 0
foreach n [$ot_blk getNets] { if {![$n isSpecial] && [regexp {%RE%} [$n getName]]} { $n setSigType CLOCK; incr ot_n } }
set ot_o 0
foreach o [$ot_blk getObstructions] { if {[[[$o getBBox] getTechLayer] getName] in {M8 M9}} { odb::dbObstruction_destroy $o; incr ot_o } }
puts "OT_RESET_ON_TOP reset_nets=$ot_n m8m9_die_obstructions_removed=$ot_o"
'''.replace("%RE%", RESET_NET_RE)
AFTER_PG = r'''set t0 [clock seconds]
foreach f [glob $::env(LIBDIR)/*RVT_TT_nldm*.lib*] { read_liberty $f }
read_db /in/die_pg.odb
set_routing_layers -signal M4-M11 -clock M12-M13
foreach {l a} {M4 0.75 M5 0.75 M6 0.75 M7 0 M8 0 M9 0 M10 0.1 M11 0.1 M12 0.4 M13 0.15} { set_global_routing_layer_adjustment $l $a }
global_route -congestion_iterations 50 -critical_nets_percentage 0 -allow_congestion -verbose -congestion_report_file /out/congestion.rpt
puts "OT_T grt [expr {[clock seconds]-$t0}]"
write_guides /out/route.guide
write_db /out/ckpt_grt.odb
puts OT_CKPT
exit 0
'''


def convert(script, kit_tracks, lef="/s13/stack13.lef"):
    script, n = re.subn(r"read_lef \S*asap7_tech_1x_201209\.lef", "read_lef " + lef, script)
    if n != 1:
        raise ValueError(f"expected one base tech LEF read, found {n}")
    n = len(LAYERS_RE.findall(script))
    if n != 1:
        raise ValueError(f"expected one die routing-layer line, found {n}")
    for key in (TRACKS, LAST_ADJ):
        if script.count(key) != 1:
            raise ValueError(f"expected exactly one {key.strip()!r}, found {script.count(key)}")
    script = script.replace(TRACKS, TRACKS + "\n" + stack13.tracks_lines(kit_tracks).rstrip("\n"))
    script = LAYERS_RE.sub(f"set_routing_layers -signal {SIGNAL} -clock {CLOCK}", script)
    script = script.replace(LAST_ADJ, LAST_ADJ + "".join(f"set_global_routing_layer_adjustment M{i} {a}\n" for i, a in ADJ))
    for layer in ("M8", "M9"):
        script = re.sub(rf"(?m)^set_global_routing_layer_adjustment {layer} \S+$",
                        f"set_global_routing_layer_adjustment {layer} 0", script)
    m = GRT_RE.search(script)
    if not m:
        raise ValueError("expected a global_route line")
    return script[:m.start()] + TOP_TCL + script[m.start():]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*", help="COMBO.tcl KIT_TRACKS.tcl OUT.tcl")
    ap.add_argument("--lef", default="/s13/stack13.lef")
    ap.add_argument("--after-pg", metavar="OUT.tcl")
    a = ap.parse_args(argv)
    if a.after_pg:
        Path(a.after_pg).write_text(AFTER_PG)
        return 0
    if len(a.files) != 3:
        ap.error("COMBO.tcl KIT_TRACKS.tcl OUT.tcl")
    combo, tracks, out = a.files
    Path(out).write_text(convert(Path(combo).read_text(), Path(tracks).read_text(), a.lef))
    return 0


if __name__ == "__main__":
    sys.exit(main())
