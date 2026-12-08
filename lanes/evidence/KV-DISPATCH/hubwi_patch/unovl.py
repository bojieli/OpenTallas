#!/usr/bin/env python3
"""unovl.py KIT : move M7 pins that overlap another M7 pin (two nets = a short) along the pin axis to the nearest free seat.
Edits io.tcl (mtime kept) and writes pin_unoverlap.tcl, sourced by the pre-GRT hook for databases whose pins are placed already."""
import re, os, sys
K = sys.argv[1]; p = K + "/io.tcl"
L = open(p).read().split("\n")
rx = re.compile(r"(\s*place_pin -pin_name (\S+) -layer M7 -location \{)([\d.]+) ([\d.]+)(\}.*?-pin_size \{([\d.]+) ([\d.]+)\}.*)")
pins = []
for i, l in enumerate(L):
    m = rx.match(l)
    if m:
        pins.append(dict(i=i, n=m.group(2).strip("{}"), x=float(m.group(3)), y=float(m.group(4)), w=float(m.group(6)), h=float(m.group(7)), m=m))
GAP = 0.064
def hit(a, ya, gap):
    return [b for b in col(a) if b is not a and abs(b["x"] - a["x"]) < (a["w"] + b["w"]) / 2 + gap - 1e-6 and abs(b["y"] - ya) < (a["h"] + b["h"]) / 2 + gap - 1e-6]
def col(a):
    return [b for b in pins if abs(b["x"] - a["x"]) < (a["w"] + b["w"]) / 2 + GAP]
rank = lambda a: 0 if a["n"].startswith("cland_fstart") else 1 if a["n"].startswith("fclk_out") else 2
moved = {}
for a in sorted(pins, key=lambda q: (rank(q), -q["i"])):
    if not hit(a, a["y"], 0.0):
        continue
    for k in range(1, 400):
        c = [a["y"] + s * 0.048 * k for s in (1, -1)]
        ok = [y for y in c if y > 1.0 and not hit(a, y, GAP)]
        if ok:
            moved[a["n"]] = (a["y"], ok[0]); a["y"] = ok[0]; break
    else:
        sys.exit("no free seat for " + a["n"])
left = sum(1 for a in pins if hit(a, a["y"], 0.0))
for a in pins:
    if a["n"] in moved:
        m = a["m"]; L[a["i"]] = "%s%.4f %.4f%s" % (m.group(1), a["x"], a["y"], m.group(5))
st = os.stat(p); os.unlink(p); open(p, "w").write("\n".join(L)); os.utime(p, (st.st_atime, st.st_mtime))
tcl = ["# KV-DISPATCH 12-08: M7 pin-to-pin overlaps removed (placed databases): %d pins" % len(moved),
       "proc ot_setpin {name yc} {",
       "  set b [ord::get_db_block]; set bt [$b findBTerm $name]; if {$bt eq \"NULL\"} { set bt [$b findBTerm ${name}\\[0\\]] }",
       "  if {$bt eq \"NULL\"} { error \"OT_UNOVL no bterm $name\" }",
       "  set dbu [$b getDbUnitsPerMicron]",
       "  foreach bp [$bt getBPins] {",
       "    set st [$bp getPlacementStatus]; set boxes {}",
       "    foreach bx [$bp getBoxes] { lappend boxes [list [$bx getTechLayer] [$bx xMin] [$bx yMin] [$bx xMax] [$bx yMax]] }",
       "    lassign [lindex $boxes 0] l x0 y0 x1 y1",
       "    set dy [expr {int(round($yc*$dbu - ($y0+$y1)/2.0))}]",
       "    if {abs($dy) < 2} continue",
       "    odb::dbBPin_destroy $bp; set n [odb::dbBPin_create $bt]",
       "    foreach r $boxes { lassign $r l x0 y0 x1 y1; odb::dbBox_create $n $l $x0 [expr {$y0+$dy}] $x1 [expr {$y1+$dy}] }",
       "    $n setPlacementStatus $st",
       "    puts \"OT_UNOVL moved $name by [expr {$dy/double($dbu)}] um\"",
       "  }",
       "}"]
tcl += ["ot_setpin {%s} %.4f" % (n, v[1]) for n, v in moved.items()]
open(K + "/pin_unoverlap.tcl", "w").write("\n".join(tcl) + "\n")
h = K + "/hold_repair_pre.tcl"
s = open(h).read()
if "pin_unoverlap" not in s:
    st = os.stat(h); os.unlink(h); open(h, "w").write("source /work/pin_unoverlap.tcl\n" + s); os.utime(h, (st.st_atime, st.st_mtime))
print(os.path.basename(K), "moved", len(moved), "remaining overlaps", left, "max shift um", round(max(abs(b - a) for a, b in moved.values()), 3) if moved else 0)
