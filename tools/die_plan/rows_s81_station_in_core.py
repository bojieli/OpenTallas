#!/usr/bin/env python3
"""rows_s81_station_in_core.py PLAN_IN PLAN_OUT [--types T1,T2]: move registered sites out of the type's own hard cores (plan_gate_pre GEOM-STATION-IN-CORE).

COORD 26 Dec (S81 leaf t1 gate). Per site the gate finds, in the selected types:
  feed-through slot: the whole chain moves to one new y (all points in one x band: one new x), outside every core, inside the in_window when the slot has one;
  station with per-bit sites (bit_sites_um): the group point becomes the bit site of that stage nearest to it (bit sites are not moved);
  other station: the point moves to the nearest place outside every core;
  a station whose own note carries a coordinator ruling "inside cores" stays, and gets a named station_in_core_exceptions entry.
A point that cannot be moved is an error: nothing is written.  Checks: no unexcepted site left inside a core."""
import argparse
import json
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_gate_pre as G

GAP = 2.0                                    # um between a moved point and a core edge
RULED = re.compile(r"R3 inside cores \(coordinator ruling ([^)]*\)?)\)")
SITE = re.compile(r"(ft_slots|internal_stations)\[(\d+):.*\]\.regs_um\[(\d+)\]$")


def inside(p, boxes):
    return [b for b in boxes if b[1] < p[0] < b[3] and b[2] < p[1] < b[4]]


def free_value(old, spans, lo, hi):
    """the value nearest to old that lies GAP outside every span and inside [lo, hi]"""
    cand = [old] + [s[0] - GAP for s in spans] + [s[1] + GAP for s in spans]
    ok = [v for v in cand if lo <= v <= hi and not any(a - GAP < v < b + GAP for a, b in spans)]
    if not ok:
        raise ValueError(f"no free value near {old} in [{lo}, {hi}]")
    return round(min(ok, key=lambda v: (abs(v - old), v)), 3)


def move_slot(slot, boxes, outline):
    pts = slot["regs_um"]
    hit = [(p, b) for p in pts for b in inside(p, boxes)]
    axis = 1 if len({p[1] for p in pts}) == 1 and len(hit) > 1 else 0
    if axis == 1:                            # a straight row under a row of cores: one new y for the whole chain
        xs = [p[0] for p in pts]
        spans = [(b[2], b[4]) for b in boxes if any(b[1] < x < b[3] for x in xs)]
        lo, hi = slot.get("in_window_um") or (GAP, outline[1] - GAP)
        y = free_value(pts[0][1], spans, lo, hi)
        return [[p[0], y] for p in pts]
    out = [list(p) for p in pts]
    for k, p in enumerate(out):
        if inside(p, boxes):
            p[0] = free_value(p[0], [(b[1], b[3]) for b in boxes if b[2] < p[1] < b[4]], GAP, outline[0] - GAP)
    return out


def move_point(p, boxes, outline):
    """the nearest place outside every core: along x only or along y only"""
    out = []
    for axis in (0, 1):
        other = 1 - axis
        spans = [(b[1 + axis], b[3 + axis]) for b in boxes if b[1 + other] - GAP < p[other] < b[3 + other] + GAP]
        try:
            v = free_value(p[axis], spans, GAP, outline[axis] - GAP)
        except ValueError:
            continue
        q = list(p)
        q[axis] = v
        out.append(q)
    if not out:
        raise ValueError(f"no free place near {p}")
    return min(out, key=lambda q: math.dist(p, q))


def stage_sites(station, k):
    """the per-bit sites of stage k: bit_sites_um is [stage][bit][x, y]"""
    s = station["bit_sites_um"]
    if len(s) != len(station["regs_um"]):
        raise ValueError(f"bit_sites_um has {len(s)} stages, regs_um {len(station['regs_um'])}")
    return s[k]


def fix(raw, types=None):
    """edit raw in place -> report lines"""
    log, hits = [], {}
    for tn, name, p, inst, _box in G.geom_overlaps(raw):
        if types is None or tn in types:
            hits.setdefault(tn, []).append((name, p, inst))
    for tn, rows in sorted(hits.items()):
        t = raw["partition_types"][tn]
        boxes, outline, done = G.core_boxes(t), t["outline_um"], set()
        for name, p, inst in rows:
            m = SITE.match(name)
            if not m:
                raise ValueError(f"{tn}: {name}: not a station or feed-through site")
            kind, i, k = m.group(1), int(m.group(2)), int(m.group(3))
            s = t[kind][i]
            if kind == "ft_slots":
                if i in done:
                    continue
                done.add(i)
                new = move_slot(s, boxes, outline)
                for j, (a, b) in enumerate(zip(s["regs_um"], new)):
                    if list(a) != b:
                        log.append(f"{tn} ft_slots[{i}] regs_um[{j}] {list(a)} -> {b}")
                s["regs_um"] = new
                continue
            ruled = RULED.search(s.get("note", ""))
            if ruled and "bit_sites_um" not in s:
                t.setdefault(G.GEOM_EXC_KEY, []).append(dict(site=name, core=inst, xy=[float(p[0]), float(p[1])], reason=f"coordinator ruling {ruled.group(1)}, recorded in the station note"))
                log.append(f"{tn} {name} stays in {inst}: excepted by the earlier ruling")
                continue
            old = list(s["regs_um"][k])
            if "bit_sites_um" in s:
                free = [q for q in stage_sites(s, k) if not inside(q, boxes)]
                if not free:
                    raise ValueError(f"{tn}: {name}: every bit site of the stage is inside a core")
                new = list(min(free, key=lambda q: math.dist(old, q)))
            else:
                new = move_point(old, boxes, outline)
            s["regs_um"][k] = new
            log.append(f"{tn} {name} {old} -> {new} ({math.dist(old, new):.1f} um)")
    left = [f"{tn} {name} in {inst}" for tn, name, _p, inst, _b in G.geom_overlaps(raw)
            if (types is None or tn in types) and (name, inst) not in G.geom_exceptions(raw["partition_types"][tn])[0]]
    if left:
        raise ValueError(f"{len(left)} site(s) still inside a core: {left[:6]}")
    return log


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan_in")
    ap.add_argument("plan_out")
    ap.add_argument("--types", help="comma list (default: every type)")
    a = ap.parse_args(argv)
    raw = json.loads(Path(a.plan_in).read_text())
    for line in fix(raw, set(a.types.split(",")) if a.types else None):
        print(line)
    Path(a.plan_out).write_text(json.dumps(raw, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
