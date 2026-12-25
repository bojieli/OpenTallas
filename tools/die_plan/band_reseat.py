#!/usr/bin/env python3
"""band_reseat.py PLAN_IN PLAN_OUT [--base BASE] [--all] [--types RE] [--maxs UM]
Re-seat each landing band that overlaps a core (landing_band_core findings: new/larger vs --base, every one with --all) by the smallest
1.08 um grid shift that clears every non-own core, stays inside the type outline and overlaps no other band of the type; the rect is
shifted wherever it appears in the type's clock section (core_margin_fix.shift_rects).  Report on stdout; rc 1 if findings remain."""
import sys, json, copy, argparse, re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import landing_band_core as B
from placement_obstacles import placement_boxes
from core_margin_fix import shift_rects
G = 1.08
def ovl(a, b): return min(a[2], b[2]) - max(a[0], b[0]) > 1e-6 and min(a[3], b[3]) - max(a[1], b[1]) > 1e-6
def repl(o, old, new):
    n = 0
    if isinstance(o, dict):
        for k, v in list(o.items()):
            if isinstance(v, list) and len(v) == 4 and all(isinstance(q, (int, float)) for q in v) and all(abs(x-y) < 2e-3 for x, y in zip(v, old)): o[k] = list(new); n += 1
            else: n += repl(v, old, new)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            if isinstance(v, list) and len(v) == 4 and all(isinstance(q, (int, float)) for q in v) and all(abs(x-y) < 2e-3 for x, y in zip(v, old)): o[i] = list(new); n += 1
            else: n += repl(v, old, new)
    return n
def ok(t, name, r, boxes, W, H):
    if r[0] < 0 or r[1] < 0 or r[2] > W or r[3] > H: return False
    for c, cb in boxes.items():
        if B.own_core(name, c) or B.same_rect(r, cb): continue
        if ovl(r, cb): return False
    for k, n, o in B.band_rects(t):
        if n != name and ovl(r, o) and not B.same_rect(r, o): return False
    return True
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("pin"); ap.add_argument("pout"); ap.add_argument("--base")
    ap.add_argument("--all", action="store_true"); ap.add_argument("--types"); ap.add_argument("--maxs", type=float, default=150)
    a = ap.parse_args(); Q = json.load(open(a.pin)); R = json.load(open(a.base)) if a.base else None
    idx = B.base_index(R) if R else None; moves = []; left = 0
    for tn in sorted(Q["partition_types"]):
        if a.types and not re.search(a.types, tn): continue
        t = Q["partition_types"][tn]; W, H = t.get("outline_um") or (1e9, 1e9)
        for _ in range(4):
            fl = B.findings_type(tn, t)
            if not a.all and idx is not None:
                fl = [f for s, f, b in B.classify(fl, idx) if s in ("new", "larger", "nobase")]
            if not fl: break
            f = fl[0]; boxes = placement_boxes(t); old = list(f["rect"]); done = False
            for k in range(1, int(a.maxs / G) + 1):
                for dx, dy in ((0, -k * G), (0, k * G), (-k * G, 0), (k * G, 0)):
                    r = [old[0] + dx, old[1] + dy, old[2] + dx, old[3] + dy]
                    if ok(t, f["band"], r, boxes, W, H):
                        n = shift_rects(t["clock"], old, round(dx, 4), round(dy, 4)); moves.append((tn, f["band"], round(dx, 2), round(dy, 2), n)); done = True; break
                if done: break
            if not done:
                A0 = (old[2]-old[0])*(old[3]-old[1])
                for k in range(0, int(a.maxs / G) + 1):
                    for dx, dy in ((0, k*G), (0, -k*G), (k*G, 0), (-k*G, 0)):
                        r = [old[0]+dx, old[1]+dy, old[2]+dx, old[3]+dy]
                        for _ in range(4):
                            hit = [(c, cb) for c, cb in boxes.items() if not (B.own_core(f["band"], c) or B.same_rect(r, cb)) and ovl(r, cb)]
                            if not hit: break
                            c, cb = hit[0]; cands = []
                            for e, v in ((0, cb[2]), (2, cb[0]), (1, cb[3]), (3, cb[1])):
                                q = list(r); q[e] = v
                                if q[2] > q[0] and q[3] > q[1]: cands.append(((q[2]-q[0])*(q[3]-q[1]), q))
                            r = max(cands)[1] if cands else r; 
                        r = [round(v, 3) for v in r]
                        if (A0-(r[2]-r[0])*(r[3]-r[1]))/A0 <= 0.03 and ok(t, f["band"], r, boxes, W, H):
                            n = repl(t["clock"], old, r); moves.append((tn, f["band"], "SHIFT+CLIP", [round(v, 2) for v in r], n)); done = True; break
                    if done: break
            if not done: print("NO SEAT", tn, f["band"], f["core"]); left += 1; break
    for m in moves: print("MOVE", *m)
    json.dump(Q, open(a.pout, "w"), separators=(",", ":"))
    fin = [(tn, f) for tn in Q["partition_types"] for f in B.findings_type(tn, Q["partition_types"][tn])]
    cls = B.classify([f for _, f in fin], idx) if idx is not None else [("nobase", f, None) for _, f in fin]
    c = {}
    for s, f, b in cls: c[s] = c.get(s, 0) + 1
    print("AFTER", c); sys.exit(1 if (left or c.get("new") or c.get("larger") or (a.all and fin)) else 0)
main()
