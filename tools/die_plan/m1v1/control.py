# Planted control for the M1 and V1 short rules.  klayout -b -r control.py -rd deck=<deck.lydrc> -rd work=<empty dir>
# Exit 0 only if every planted violation is reported at its own place and no legal shape is.  The long pair ("bg") matters:
# the pre-1226 deck drops corner slivers only once the long-line marker set is not empty, so a control without it passes.
import json, os, re, subprocess, sys, xml.etree.ElementTree as E
import pya

ly = pya.Layout(); ly.dbu = 0.00025; top = ly.create_cell("C")
M1, V1, M2 = ly.layer(19, 0), ly.layer(21, 0), ly.layer(20, 0)
PLACES = []
def place(name, expect, shapes):
    y = 2.0 * len(PLACES)
    for layer, x0, y0, x1, y1 in shapes:
        top.shapes(layer).insert(pya.DBox(x0 / 1000, y + y0 / 1000, x1 / 1000, y + y1 / 1000))
    PLACES.append((name, expect))
def corner(dx, dy): return [(M1, 0, 0, 18, 100), (M1, 18 + dx, 100 + dy, 36 + dx, 220)]
def mirrored(d): return [(M1, 18 + d, 0, 36 + d, 100), (M1, 0, 100 + d, 18, 220)]
def stack(h, g): return [(M1, 0, 0, 18, h), (M1, 0, h + g, 18, 2 * h + g)]
def vias(d, a=(8, 8), b=(0, 0), dy=None):
    """two V1 cuts d by dy nm apart (corner); a / b = M2 beyond each cut on its (left, right) end in nm"""
    out = []
    for x, y, (l, r) in ((0, 0, a), (18 + d, 18 + (d if dy is None else dy), b)):
        out += [(V1, x, y, x + 18, y + 18), (M2, x - l, y, x + 18 + r, y + 18)]
    return out

place("bg long pair, gap 18", None, [(M1, 0, 0, 18, 100), (M1, 36, 0, 54, 100)])
place("S.6 corner 19.80", "M1.S.6", corner(14, 14))
place("S.6 corner 19.80 mirrored", "M1.S.6", mirrored(14))
place("S.6 corner 14.14", "M1.S.6", corner(10, 10))
place("legal corner 21.21", None, corner(15, 15))
place("S.6 corner 19.98", "M1.S.6", corner(14, 14.25))
place("legal corner 20.00", None, corner(12, 16))
# SF-HEAD 12-27 (he_epc): a pad step 19.3 nm diagonal from a line end, the two polygons also running side by side at 18 nm
place("S.6 corner beside long run", "M1.S.6", [(M1, 0, 0, 104, 18), (M1, 68, 18, 104, 29), (M1, -40, 36, 50, 54)])
place("legal run, ends offset 1", None, [(M1, 0, 0, 18, 100), (M1, 36, 1, 54, 101)])
place("S.2 gap 20", "M1.S.2", stack(24, 20))
place("S.4-5 gap 28", "M1.S.4-5", stack(18, 28))
place("legal gap 32", None, stack(24, 32))
place("V1.S.4 vias 18", "V1.S.4", vias(18))
place("legal vias 20", None, vias(20))
# end-cap classes (dy 18 = adjacent M2 tracks): dx 17 -> 24.8 nm, dx 10 -> 20.6, dx 21 -> 27.7. Exactly 5 nm is an end-cap.
MIN, LONG, NONE = (5, 5), (40, 5), (0, 0)
place("legal capped pair 24.8", None, vias(17, MIN, MIN, 18))
place("legal capped min/long 24.8", None, vias(17, MIN, LONG, 18))
place("S.2 capped pair 20.6", "V1.S.2", vias(10, MIN, MIN, 18))
place("S.4 min cap/flush 24.8", "V1.S.4", vias(17, MIN, (0, 5), 18))
place("S.4 long/flush 24.8", "V1.S.4", vias(17, LONG, (0, 40), 18))
place("S.3 both flush 27.7", "V1.S.3", vias(21, (5, 0), (0, 5), 18))
place("legal capped/flush 27.7", None, vias(21, MIN, NONE, 18))
# a cap longer than 0 and shorter than 5 nm is no end-cap (PR-REVIEW #1913)
place("S.3 both 3 nm 27.7", "V1.S.3", vias(21, (3, 3), (3, 3), 18))
place("S.4 capped/3 nm 24.8", "V1.S.4", vias(17, MIN, (3, 3), 18))
place("S.4 long/4.75 nm 24.8", "V1.S.4", vias(17, LONG, (4.75, 4.75), 18))
# a 72 nm long cut: its neighbour's origin is 89 nm away, two grid cells if the grid assumed 18 nm cuts
place("legal long cut 24.8", None, [(V1, 47, 0, 119, 18), (M2, 42, 0, 124, 18), (V1, 136, 36, 154, 54), (M2, 131, 36, 159, 54)])
place("S.4 long cut/flush 24.8", "V1.S.4", [(V1, 47, 0, 119, 18), (M2, 42, 0, 124, 18), (V1, 136, 36, 154, 54), (M2, 136, 36, 154, 54)])

os.makedirs(work, exist_ok=True)
gds, rep = os.path.join(work, "ctl.gds"), os.path.join(work, "ctl.lyrdb")
ly.write(gds)
p = subprocess.run(["klayout", "-b", "-r", os.path.abspath(deck), "-rd", "in_gds=" + gds, "-rd", "report_file=" + rep],
                   capture_output=True, text=True)
if p.returncode:
    print("CONTROL FAIL: deck did not run:", p.stderr[-300:]); sys.exit(2)
got = [set() for _ in PLACES]
for it in E.parse(rep).getroot().iter("item"):
    rule = it.findtext("category").strip("'").strip() or "M1.S.2"
    xy = [float(z) for z in re.findall(r"-?\d+(?:\.\d+)?", it.findtext("values/value").split(":", 1)[1])]
    got[int((xy[1] + 0.5) // 2)].add(rule)
bad = 0
for (name, expect), rules in zip(PLACES, got):
    ok = True if name.startswith("bg") else (rules == ({expect} if expect else set()))
    bad += not ok
    print("%-28s expect %-9s got %s %s" % (name, expect, sorted(rules), "" if ok else "<-- WRONG"))
print("CONTROL", "FAIL" if bad else "PASS", bad)
sys.exit(1 if bad else 0)
