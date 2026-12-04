#!/usr/bin/env python3
"""C4: a filler layer whose compiled L-calendar window overlaps no user-0 L run in frame 0, and the force edges that put
an L-calendar start / a sequencer start there (offsets of l_go and cs_start measured on user 0 in the nominal log).
prints: INJ_L=<edge> INJ_CS=<edge> user stage"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_pair as C
r, ops, ev = C.analyse(sys.argv[1], json.loads(Path(sys.argv[2]).read_text())['calib'], 1)
F0 = r['F0_abs']
o2 = next(o for o in ops if o['u'] == 0 and o['stage'] == 2)
lg = min((c for c, s in ev['LGO']), key=lambda c: abs(c - o2['abs_S']))
off_l = lg - o2['abs_S']
cs = min((c for c, l in ev['SCS'] if l == '1'), key=lambda c: abs(c - o2['abs_S']))
off_cs = cs - o2['abs_S']
u0 = [o['abs_S'] for o in ops if o['u'] == 0]
for o in ops:
    if o['u'] and o['stage'] >= 3 and all(abs(o['abs_S'] - s) > 3000 for s in u0):
        # the logs label an edge by the cycle seen at negedge; the force is applied at that negedge
        print(f"INJ_L={o['abs_S'] + off_l} INJ_CS={o['abs_S'] + off_cs} user {o['u']} stage {o['stage']} run {o['stage'] - 1}")
        break
else:
    raise SystemExit('no isolated filler layer')
