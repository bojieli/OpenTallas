#!/usr/bin/env python3
"""guide_homes.py (QC-R3-GLUE 11-29; classes C-LEG405 / C-RELAY-SEAT on a sparse merged type): plan placement_guides from pin homes.

  guide_homes.py PLAN TYPE GEOM OUT_PLAN REPORT [--fill 0.15] [--min-dist 200] [--macro-frac 0.35] [--insts RE] [--halo 4.32]

Why: a merged type (QC glue: u_d2d_rom + u_sys_face + u_embed_prov + ...) has 14k um2 of logic cells in a 1.14M um2 outline (fill 0.03).  GPL spreads
every module over the whole empty die: u_d2d_rom 13.4k cells sat at y 13-693 although its S pins, its SRAM macros and its reach home are at y < 330; u_sys_face
28.7k cells at y 608-1312 with its pins at the N face (y 1456); 4724 captures over 405 um (REVIEW-NOW-QC 77f2 place probe, r2r 1145 um).  The existing
region_guide class D only guides failing bit slices and skips broadcast registers (reset leaves), 2035 of the 2848 remaining pairs.

Method (all from the plan and the placed dump, no hand boxes): for every content instance I of the type (plan contents[].inst):
  anchors = the face / window position of every plan bus whose leaf is I.*  (a bus that is a member of a reach_home goes to that home's rect centre),
            weight = bus width; plus every hard core under u_bound.I.*  (centre, total weight macro_frac x the bus weight).
  The anchor is the weighted mean.  An instance whose placed cell median is within --min-dist (Manhattan) of its anchor is left alone.
  The guide box is centred on the anchor, area = movable std-cell area / --fill plus the part of the box covered by hard cores (grown by --halo), clamped
  inside the outline, moved on a 20 um spiral to the nearest spot, preferring (1) a box fully inside the instance's majority reach home and off every hard core, (2) off every hard core, (3) any; never overlapping another guide; kept --edge um inside the outline (core area).
Output: partition_types[TYPE].placement_guides = [{inst, bbox_um, kind: soft_region, note}] (schema key of QC-PADLEG-1119, consumed by
region_guide.py from-plan in the kit hook: INCLUSIVE odb region + group over u_bound.<inst>.*, released before DPL; zero cycles, no RTL change).
Existing guides on other instances are kept; a guide on the same inst is replaced.  Idempotent.
"""
import argparse
import json
import math
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_geom(path):
    sys.path.insert(0, os.environ.get("OT_AUTOPILOT_DIR") or str(HERE.parent / "autopilot"))
    import geom_rules as G
    return G.Design(path)


def face_xy(b, w, h):
    lo, hi = b["window_um"]
    m = (lo + hi) / 2.0
    return {"N": (m, h), "S": (m, 0.0), "E": (w, m), "W": (0.0, m)}[b["face"]]


def rect_overlap(a, b):
    return max(0.0, min(a[2], b[2]) - max(a[0], b[0])) * max(0.0, min(a[3], b[3]) - max(a[1], b[1]))


def build(plan, tn, D, fill=0.15, min_dist=200.0, macro_frac=0.35, insts_re=None, halo=4.32, min_side=40.0, edge=6.0, prefer_home=True):
    t = plan["partition_types"][tn]
    w, h = (float(v) for v in t["outline_um"])
    homes = {}
    for rh in t.get("reach_homes") or []:
        r = rh["rect_um"]
        for bn in rh.get("buses") or []:
            homes[bn] = ((r[0] + r[2]) / 2, (r[1] + r[3]) / 2)
    cores = [(c["inst"], c["origin_um"], c["outline_um"]) for c in t.get("hard_cores") or []]
    crect = [[o[0] - halo, o[1] - halo, o[0] + s[0] + halo, o[1] + s[1] + halo] for _, o, s in cores]
    cells = {}
    for c, v in D.cells.items():
        if v[0] == "M":
            continue
        m = re.match(r"u_bound\.(u_[A-Za-z0-9_]+?)\.", v[6].replace("\\", ""))
        if m:
            cells.setdefault(m.group(1), []).append(((v[2] + v[4]) / 2, (v[3] + v[5]) / 2, (v[4] - v[2]) * (v[5] - v[3])))
    rx = re.compile(insts_re) if insts_re else None
    rep = dict(type=tn, fill=fill, min_dist=min_dist, guides=[], kept=[], skipped=[])
    todo = []
    for c in t.get("contents") or []:
        inst = c["inst"]
        if inst not in cells or (rx and not rx.search(inst)):
            continue
        pts, wt = [], 0.0
        hw = {}
        for b in t["buses"]:
            if b.get("leaf", "").startswith(inst + "."):
                pts.append((homes.get(b["name"]) or face_xy(b, w, h), float(b["width"])))
                wt += float(b["width"])
                for rh in t.get("reach_homes") or []:
                    if b["name"] in (rh.get("buses") or []):
                        hw[rh["name"]] = hw.get(rh["name"], 0.0) + float(b["width"])
        mac = [((o[0] + s[0] / 2, o[1] + s[1] / 2)) for i, o, s in cores if i.startswith("u_bound." + inst + ".")]
        for xy in mac:
            pts.append((xy, macro_frac * wt / len(mac)))
        if not pts:
            rep["skipped"].append(dict(inst=inst, why="no anchors"))
            continue
        tw = sum(p[1] for p in pts)
        ax = sum(p[0][0] * p[1] for p in pts) / tw
        ay = sum(p[0][1] * p[1] for p in pts) / tw
        xs = sorted(c_[0] for c_ in cells[inst])
        ys = sorted(c_[1] for c_ in cells[inst])
        mx, my = xs[len(xs) // 2], ys[len(ys) // 2]
        dist = abs(mx - ax) + abs(my - ay)
        area = sum(c_[2] for c_ in cells[inst])
        if dist <= min_dist:
            rep["skipped"].append(dict(inst=inst, why="home", dist_um=round(dist, 1)))
            continue
        home = None
        if prefer_home and hw:
            hn = max(hw, key=hw.get)
            if hw[hn] >= 0.05 * wt:
                home = next(rh["rect_um"] for rh in t["reach_homes"] if rh["name"] == hn)
        todo.append((area, inst, ax, ay, mx, my, dist, home))
    taken = []
    for area, inst, ax, ay, mx, my, dist, home in sorted(todo, key=lambda r: -r[0]):
        need = area / fill
        s0 = max(math.sqrt(need), min_side)    # GPL diverged on 9-18 um boxes (region_guide BOX_MIN_SIDE note)
        best = None
        for level in (0, 1, 2):                       # 0: inside the reach home and off the hard cores; 1: off the hard cores; 2: any
            for step in range(0, 60):                 # spiral rings of 20 um
                for dx in range(-step, step + 1):
                    for dy in range(-step, step + 1):
                        if max(abs(dx), abs(dy)) != step:
                            continue
                        cx, cy = ax + dx * 20.0, ay + dy * 20.0
                        s = s0
                        for _ in range(40):
                            lo = [edge, edge]
                            b = [min(max(cx - s / 2, lo[0]), w - edge - s), min(max(cy - s / 2, lo[1]), h - edge - s)]
                            b = [b[0], b[1], b[0] + s, b[1] + s]
                            if b[0] < edge or b[1] < edge or b[2] > w - edge or b[3] > h - edge:
                                s = None
                                break
                            ov = sum(rect_overlap(b, r) for r in crect)
                            if s * s - ov >= need and (level == 2 or (level == 1 and ov == 0) or (level == 0 and ov == 0)):
                                break
                            s *= 1.08
                        if s is None or any(rect_overlap(b, o) > 0 for o in taken):
                            continue
                        ovf = sum(rect_overlap(b, r) for r in crect)
                        if s * s - ovf < need or (level < 2 and ovf > 0):
                            continue
                        if level == 0 and (home is None or not (b[0] >= home[0] and b[1] >= home[1] and b[2] <= home[2] and b[3] <= home[3])):
                            continue
                        d_ = abs(cx - ax) + abs(cy - ay)
                        if best is None or d_ < best[0]:
                            best = (d_, b)
                if best:
                    break
            if best:
                break
        if not best:
            rep["skipped"].append(dict(inst=inst, why="no legal box"))
            continue
        b = [round(v, 3) for v in best[1]]
        taken.append(b)
        rep["guides"].append(dict(inst=inst, bbox_um=b, anchor_um=[round(ax, 1), round(ay, 1)], placed_median_um=[round(mx, 1), round(my, 1)],
                                  dist_um=round(dist, 1), cell_area_um2=round(area), side_um=round(b[2] - b[0], 1)))
    old = [g for g in t.get("placement_guides") or [] if g.get("inst") not in {g_["inst"] for g_ in rep["guides"]}]
    new = [dict(inst=g["inst"], bbox_um=g["bbox_um"], kind="soft_region",
                note=f"C-LEG405 guide_homes: anchor {g['anchor_um']}, placed median {g['placed_median_um']} ({g['dist_um']} um away), fill {fill}")
           for g in rep["guides"]]
    for o in old:
        if any(rect_overlap(o["bbox_um"], n["bbox_um"]) > 0 for n in new):
            sys.exit(f"existing guide {o['inst']} overlaps a new guide")
    if old or new:
        t["placement_guides"] = old + new
    return plan, rep


def main(argv=None):
    ap = argparse.ArgumentParser()
    for a in ("plan", "type", "geom", "out", "report"):
        ap.add_argument(a)
    ap.add_argument("--fill", type=float, default=0.15)
    ap.add_argument("--min-dist", type=float, default=200.0)
    ap.add_argument("--macro-frac", type=float, default=0.35)
    ap.add_argument("--insts")
    ap.add_argument("--halo", type=float, default=4.32)
    ap.add_argument("--min-side", type=float, default=40.0)
    ap.add_argument("--edge", type=float, default=6.0, help="keep boxes this far inside the outline (core area)")
    ap.add_argument("--no-home", action="store_true")
    A = ap.parse_args(argv)
    plan = json.loads(Path(A.plan).read_bytes())
    plan, rep = build(plan, A.type, load_geom(A.geom), A.fill, A.min_dist, A.macro_frac, A.insts, A.halo, A.min_side, A.edge, not A.no_home)
    Path(A.out).write_text(json.dumps(plan, separators=(",", ":")) + "\n")
    Path(A.report).write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps({k: (len(v) if isinstance(v, list) else v) for k, v in rep.items()}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
