#!/usr/bin/env python3
"""view13.py KIT S13DIR OUT.lef : 13-layer die view of a block built on stack14 files with NO wire above M9.
Drops the abstract's whole-block OBS on M10..M12 (no block metal there), cuts the die via-stack / clock pads out of the
M8 / M9 OBS (stack13.fix_abstract_lef), and checks that no OBS or pin remains above M9."""
import sys, re, glob
from pathlib import Path
kit, s13, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
sys.path.insert(0, str(s13))
import stack13 as S
lef = Path(glob.glob(str(kit / "run/results/asap7/*/base/*.lef"))[0])
text = lef.read_text()
head, sep, tail = text.partition("\n  OBS")
assert sep, "no OBS"
body, end, rest = tail.partition("\n  END")
keep, lay, dropped = [], None, {}
for line in body.split("\n"):
    t = line.split()
    if t and t[0] == "LAYER":
        lay = t[1]
    if lay and re.fullmatch(r"M1[0-9]", lay):
        dropped[lay] = dropped.get(lay, 0) + (1 if t and t[0] in ("RECT", "POLYGON") else 0)
        continue
    keep.append(line)
text = head + sep + "\n".join(keep) + end + rest
cfg = (kit / "config.mk").read_text()
die = [float(v) for v in re.findall(r"(?m)^export DIE_AREA\s*=\s*(.*)$", cfg)[-1].split()]
core = [float(v) for v in re.findall(r"(?m)^export CORE_AREA\s*=\s*(.*)$", cfg)[-1].split()]
straps = S.m7_straps((kit / "pdn.tcl").read_text())
taps = [(float(a), float(b)) for a, b in re.findall(r"(?m)^place_pin -pin_name clk\w* .*?-location \{([\d.]+) ([\d.]+)\}", (kit / "io.tcl").read_text())]
assert taps, "no clock taps"
pads = S.pad_rects((die[2], die[3]), straps, core[0], taps)
text, touched = S.fix_abstract_lef(text, pads, layers=("M8", "M9"))
assert not re.search(r"LAYER M1[0-9] ;", text), "layer above M9 left in the view"
out.write_text(text)
print("VIEW13", out, "from", lef.name, "dropped_OBS", dropped, "pads", len(pads), "taps", len(taps), "cut", touched)
