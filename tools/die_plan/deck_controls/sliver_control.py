# Planted control for the corner-sliver rules of stack13.lydrc / stack14.lydrc and the BEOL cut of them.
#   klayout -b -r sliver_control.py -rd core=<real core .gds> -rd deck=<deck.lydrc> -rd work=<dir> [-rd beol=1]
# Shapes are planted 100 um left of a REAL core layout: without real geometry the old decks report them and the control proves
# nothing.  Exit 0 only if each planted violation is reported at its own place and each legal neighbour is not.
import json, os, re, subprocess, sys, xml.etree.ElementTree as E
import pya

ly = pya.Layout(); ly.read(core); top = ly.top_cell(); box = top.dbbox()
PLACES = []
def place(rule, red, layer, boxes):
    y = box.bottom + 2.0 * len(PLACES)
    li = ly.layer(layer, 0)
    for x0, y0, x1, y1 in boxes:
        top.shapes(li).insert(pya.DBox(box.left - 100 + x0 / 1000, y + y0 / 1000, box.left - 100 + x1 / 1000, y + y1 / 1000))
    PLACES.append((rule, red, y))
def lines(d): return [(0, 0, 18, 100), (18 + d, 100 + d, 36 + d, 220)]
def vias(d): return [(0, 0, 18, 18), (18 + d, 18 + d, 36 + d, 36 + d)]

beol_only = "beol" in globals()
for name, layer in (("M1", 19), ("M2", 20), ("M3", 30)):
    if beol_only and name != "M3": continue
    place(name + ".S.6", True, layer, lines(14))        # 19.80 nm, limit 20
    place(name + ".S.6", False, layer, lines(15))       # 21.21 nm
for name, layer, d in (("V0", 18, 19), ("V1", 21, 18), ("V2", 25, 18), ("V3", 35, 18)):
    if beol_only and name != "V3": continue
    place(name + ".S.1", True, layer, vias(d))          # under 27 nm
    place(name + ".S.1", False, layer, vias(20))        # 28.28 nm

os.makedirs(work, exist_ok=True)
gds, rep = os.path.join(work, "ctl.gds"), os.path.join(work, "ctl.lyrdb")
ly.write(gds)
p = subprocess.run(["klayout", "-b", "-r", os.path.abspath(deck), "-rd", "in_gds=" + gds, "-rd", "report_file=" + rep],
                   capture_output=True, text=True)
if p.returncode:
    print("CONTROL FAIL: deck did not run:", p.stderr[-300:]); sys.exit(2)
got = [False] * len(PLACES)
for it in E.parse(rep).getroot().iter("item"):
    rule = it.findtext("category").strip("'").split(" :")[0].strip()
    xy = [float(z) for z in re.findall(r"-?\d+(?:\.\d+)?", it.findtext("values/value").split(":", 1)[1])]
    if not box.left - 101 < xy[0] < box.left - 50: continue
    for i, (want, _red, y) in enumerate(PLACES):
        if rule.startswith(want) and y - 0.2 < xy[1] < y + 1.0: got[i] = True
bad = 0
for (rule, red, _y), seen in zip(PLACES, got):
    bad += seen != red
    print("%-8s %-6s %s%s" % (rule, "red" if red else "legal", "reported" if seen else "silent", "" if seen == red else "   <-- WRONG"))
open(gds, "w").close()
print("CONTROL", "FAIL" if bad else "PASS", bad)
sys.exit(1 if bad else 0)
