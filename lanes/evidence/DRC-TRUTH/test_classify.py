#!/usr/bin/env python3
"""python3 -I test_classify.py : every case is a real marker site (wing, flat h9r1 pv387d6579, repaired pv11dcdcd2) or a planted twin of one"""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
def S(box, kind, owner): return dict(box=box, kind=kind, owner=owner)
def M(rule, layer, box, srcs, near): return dict(rule=rule, layer=layer, box=box, srcs=srcs, near=near)
CASES = [
 # A: gap between two via pads of one net, filled by its own wire (wing net455 M5)
 ("ARTIFACT-A", M("Lef58EolKeepOut", "M5", [496764, 95355, 496788, 95377], ["net:n455"], [S([496764, 95301, 496788, 95355], "via", "n455"), S([496764, 95316, 496788, 95412], "wire", "n455"), S([496764, 95377, 496788, 95423], "via", "n455")])),
 # A twin: wire removed -> the gap is real
 ("REAL-CANDIDATE", M("Lef58EolKeepOut", "M5", [496764, 95355, 496788, 95377], ["net:n455"], [S([496764, 95301, 496788, 95355], "via", "n455"), S([496764, 95377, 496788, 95423], "via", "n455")])),
 # B: 40 nm VIA34 pad on its own long wire, neighbour track at 24 nm (wing net105/net186)
 ("ARTIFACT-B", M("Metal Spacing", "M4", [496717, 86004, 496757, 86028], ["net:a", "net:b"], [S([494328, 85980, 498420, 86004], "wire", "a"), S([496284, 86028, 496749, 86052], "wire", "b"), S([496717, 86028, 496757, 86052], "via", "b")])),
 # B twin: the pad has no wire -> real 40 nm run at 24 nm
 ("REAL-CANDIDATE", M("Metal Spacing", "M4", [496717, 86004, 496757, 86028], ["net:a", "net:b"], [S([494328, 85980, 498420, 86004], "wire", "a"), S([496717, 86028, 496757, 86052], "via", "b")])),
 # B diagonal: pad corner against a neighbour whose merged column runs alongside (flat387 clock nets M5)
 ("ARTIFACT-B", M("Metal Spacing", "M5", [1354596, 434879, 1354620, 434885], ["net:c4", "net:c5"], [S([1354572, 434885, 1354596, 434939], "via", "c4"), S([1354572, 434900, 1354596, 434964], "wire", "c4"), S([1354572, 434929, 1354596, 434975], "via", "c4"), S([1354620, 434833, 1354644, 434879], "via", "c5"), S([1354620, 434844, 1354644, 435052], "wire", "c5")])),
 # C: pad corner that is on the long edge of its own wire (flat387 M2)
 ("ARTIFACT-C", M("Corner Spacing", "M2", [117023, 17946, 117031, 17964], ["net:p", "net:q"], [S([97452, 17964, 117054, 17982], "wire", "p"), S([117031, 17964, 117059, 17982], "via", "p"), S([115092, 17928, 117018, 17946], "wire", "q"), S([116995, 17928, 117023, 17946], "via", "q")])),
 # C twin: two true tips on adjacent M4 tracks 32 nm apart = deck M4.S.3 (pv11 net117234 / net117272)
 ("REAL-CANDIDATE", M("Corner Spacing", "M4", [302321, 173556, 302353, 173580], ["net:p", "net:q"], [S([301353, 173580, 302313, 173604], "wire", "p"), S([302281, 173580, 302321, 173604], "via", "p"), S([302353, 173532, 302393, 173556], "via", "q"), S([302361, 173532, 308388, 173556], "wire", "q")])),
 # corner marker naming an instance: never waved (pv11 DFF RESETN pin against the cell's own obstruction)
 ("REAL-CANDIDATE", M("Corner Spacing", "M2", [599064, 53856, 599071, 53874], ["net:n", "inst:ff"], [S([598844, 53838, 599279, 53856], "ipin", "ff/RESETN(DFF) net=n"), S([599071, 53838, 599099, 53856], "via", "n"), S([598387, 53874, 599064, 53892], "obs", "OBS:ff(DFF)")])),
 # D: 9 nm extension patch on a via pad (flat387 net105419 M3); the marker box is the patch
 ("ARTIFACT-D", M("Min Width", "M3", [656136, 109715, 656154, 109724], ["net:n"], [S([656136, 109647, 656154, 109710], "wire", "n"), S([656136, 109687, 656154, 109715], "via", "n")])),
 # D twin: narrow shape with no own metal joined
 ("REAL-CANDIDATE", M("Min Width", "M3", [656136, 109720, 656154, 109729], ["net:n"], [S([656136, 109647, 656154, 109710], "wire", "n"), S([656136, 109687, 656154, 109715], "via", "n")])),
 # short on the net's own macro pin under a blanket obstruction: never waved (pv387 u_e8)
 ("REAL-CANDIDATE", M("Short", "M5", [588492, 1157637, 588516, 1157691], ["inst:u_e8", "net:n"], [S([518508, 959052, 635148, 1157772], "obs", "OBS:u_e8(m)"), S([588492, 1157580, 588516, 1157772], "ipin", "u_e8/xb(m) net=n"), S([588492, 1157637, 588516, 1157691], "via", "n")])),
]
# E needs its class-D patch in the same report (flat387: Min Width patch + keep-out drawn from the patch side); M4 twin stays real
E_SET = [M("Min Width", "M3", [524412, 21929, 524430, 21944], ["net:b"], [S([524412, 21402, 524430, 21924], "wire", "b"), S([524412, 21901, 524430, 21929], "via", "b")]),
         M("Lef58EolKeepOut", "M3", [524394, 21943, 524412, 21943], ["net:a", "net:b"], [S([524376, 21943, 524394, 21977], "via", "a"), S([524376, 21951, 524394, 23004], "wire", "a"), S([524412, 21402, 524430, 21924], "wire", "b"), S([524412, 21901, 524430, 21929], "via", "b")]),
         M("Min Width", "M4", [1187028, 579084, 1187041, 579108], ["net:d"], [S([1187041, 579084, 1187087, 579108], "via", "d"), S([1187052, 579084, 1199865, 579108], "wire", "d")]),
         M("Lef58EolKeepOut", "M4", [1187029, 579108, 1187029, 579132], ["net:c", "net:d"], [S([1186945, 579132, 1186991, 579156], "via", "c"), S([1187041, 579084, 1187087, 579108], "via", "d"), S([1187052, 579084, 1199865, 579108], "wire", "d")])]
E_WANT = ["ARTIFACT-D", "ARTIFACT-E", "ARTIFACT-D", "REAL-CANDIDATE"]
def run(marks):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f: json.dump(marks, f)
    try: out = subprocess.run([sys.executable, "-I", os.path.join(HERE, "classify.py"), f.name, "24"], capture_output=True, text=True, check=True).stdout
    finally: os.unlink(f.name)
    return [l.split()[0] for l in out.split("\n\n")[0].splitlines()]
bad = 0
for i, (want, m) in enumerate(CASES):
    got = run([m])[0]; bad += got != want
    print("%s case %d %s %s: %s (want %s)" % ("ok  " if got == want else "FAIL", i, m["rule"], m["layer"], got, want))
got = run(E_SET); bad += got != E_WANT
print("%s E set: %s (want %s)" % ("ok  " if got == E_WANT else "FAIL", got, E_WANT))
print("TESTS %d, FAILED %d" % (len(CASES) + 1, bad)); sys.exit(1 if bad else 0)
