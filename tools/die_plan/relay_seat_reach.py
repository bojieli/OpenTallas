#!/usr/bin/env python3
"""relay_seat_reach.py PLAN RTLDIR PINSBASE OUT_OPS REPORT [type-prefix ...]   (S81-R0HOP 11-30, FABLE-RC-S81 problem 4)

Plan relay seats (relay_sites) whose one-cycle leg to a fixed point exceeds the 405-um reach (ring_hop_census.py 'fixed_legs')
are moved, by the smallest displacement that brings every leg of that relay (fixed neighbours, and the movable chains behind it
per stage) to <= 385 um, clear of hard cores and other seats.  No stage is added (0 cycles); the netlist is unchanged.
OUT_OPS = guarded plan ops (apply_ops.py); relays with no legal seat are listed in REPORT as unsolved."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import adv_hop_gap as H
import ring_hop_census as C

REACH, GOAL, STEP = 405.0, 385.0, 4.32

def constraints(G, R, *, require_complete=False):
    pos, movable, preds, succ = G["pos"], G["movable"], G["preds"], G["succ"]
    cons = []                                   # (point, hops, label)
    unresolved = set()
    def down(n, port, k, seen):
        if not movable(n):
            p = pos(n, port)
            if p: cons.append((p, k, n + "." + port))
            else: unresolved.add(n)
            return
        if n in seen or not succ.get(n):
            unresolved.add(n)
            return
        for x in succ[n]:
            down(x[0], x[1], k + 1, seen | {n})
    def up(n, port, k, seen):
        if not movable(n):
            p = pos(n, port)
            if p: cons.append((p, k, n + "." + port))
            else: unresolved.add(n)
            return
        if n in seen or not preds.get(n):
            unresolved.add(n)
            return
        for x in preds[n]:
            up(x[0], x[1], k + 1, seen | {n})
    for x in succ.get(R, set()):
        down(x[0], x[1], 1, {R})
    for x in preds.get(R, set()):
        up(x[0], x[1], 1, {R})
    if require_complete and (unresolved or not succ.get(R) or not preds.get(R)):
        return None
    return cons

def worst(p, cons):
    return max((C.man(p, q) / k for q, k, _ in cons), default=0.0)

def core_boxes(t):
    return [(x - 2.16, y - 2.16, x + w + 2.16, y + h + 2.16)
            for (x, y), (w, h) in ((c["origin_um"], c["outline_um"]) for c in t["hard_cores"])]


def station_sites(t):
    for station in t.get("internal_stations") or []:
        yield from station.get("regs_um") or []
    for slot in t.get("ft_slots") or []:
        for stage in slot.get("bit_sites_um") or []:
            yield from stage


def find_reseat(outline, pts, cons, boxes, other, *, extra_check=None):
    """Search for the smallest legal translation of the existing bank footprint."""
    W, Hh = outline
    cx, cy = C.cent(pts)
    x0 = min(p[0] for p in pts) - cx; x1 = max(p[0] for p in pts) - cx + 1.404
    y0 = min(p[1] for p in pts) - cy; y1 = max(p[1] for p in pts) - cy + 0.27
    cur = worst((cx, cy), cons)
    if cur <= REACH:
        return cur, None
    found = None
    for ring in range(1, 200):
        best = None
        for i in range(-ring, ring + 1):
            for j in sorted({ring - abs(i), -(ring - abs(i))}):
                dx, dy = i * STEP, j * STEP
                p = (cx + dx, cy + dy)
                w = worst(p, cons)
                if w > GOAL:
                    continue
                bx = (p[0] + x0, p[1] + y0, p[0] + x1, p[1] + y1)
                if bx[0] < 4.32 or bx[1] < 4.32 or bx[2] > W - 4.32 or bx[3] > Hh - 4.32:
                    continue
                if any(bx[2] > m[0] and bx[0] < m[2] and bx[3] > m[1] and bx[1] < m[3] for m in boxes):
                    continue
                if any(bx[0] - 1.5 <= ox <= bx[2] + 0.1 and bx[1] - 0.3 <= oy <= bx[3] + 0.1 for ox, oy in other):
                    continue
                if extra_check and not extra_check(dx, dy):
                    continue
                if best is None or w < best[0]:
                    best = (w, dx, dy)
        if best:
            found = best
            break
    return cur, found


def main():
    plan, rtl, base, opsf, repf = sys.argv[1:6]
    pref = tuple(sys.argv[6:]) or ("col_h9_r0", "col_h10_r0")
    P = json.load(open(plan)); pt = P["partition_types"]
    pins = H.Pins(None, None, None); pins.bases = [os.path.join(base, "physical/die_plan/s81"), base]
    ops, rep = [], {}
    for tn in sorted(k for k in pt if k.startswith(pref)):
        t = pt[tn]; G = {}
        r = C.census(tn, t, os.path.join(rtl, tn + ".sv"), pins, G)
        if not r["fixed_legs"]:
            continue
        rs = t.get("relay_sites") or {}
        keys = {}
        for k in rs:
            keys.setdefault(k.split(".", 1)[0].split("/", 1)[0], []).append(k)
        bad = {}
        for a, b, d in r["fixed_legs"]:
            na, nb = a.rsplit(".", 1)[0], b.rsplit(".", 1)[0]
            cand = [n for n in (nb, na) if n in G["seats"] and n not in G["hard"]]
            bad.setdefault((a, b, d), cand)
        boxes = core_boxes(t)
        other = []
        for k, v in rs.items():
            other.append((k.split(".", 1)[0].split("/", 1)[0], v[0], v[1]))
        other.extend(("station", x, y) for x, y in station_sites(t))
        moved, notes = {}, []
        for (a, b, d), cand in bad.items():
            if any(c in moved for c in cand):
                continue
            done = False
            for R in cand:
                cons = constraints(G, R)
                cur, found = find_reseat(t["outline_um"], [rs[k] for k in keys[R]], cons, boxes,
                                         [(ox, oy) for n, ox, oy in other if n != R])
                if cur <= REACH:
                    continue
                if found:
                    w, dx, dy = found
                    dx, dy = round(dx, 3), round(dy, 3)
                    moved[R] = (dx, dy, round(cur, 1), round(w, 1))
                    other = [o for o in other if o[0] != R] + [(R, rs[k][0] + dx, rs[k][1] + dy) for k in keys[R]]
                    done = True
                    break
                cx, cy = C.cent([rs[k] for k in keys[R]])
                notes.append([R, "no seat", round(cur, 1), [(l, k, round(C.man((cx, cy), q), 1)) for q, k, l in cons]])
            if not done and not any(c in moved for c in cand):
                notes.append([a, b, d, "unsolved", cand])
        for R, (dx, dy, was, now) in moved.items():
            for k in keys[R]:
                old = rs[k]
                new = [round(old[0] + dx, 3), round(old[1] + dy, 3)]
                ops.append({"op": "replace", "path": "/".join(["", "partition_types", tn, "relay_sites", k.replace("~", "~0").replace("/", "~1")]), "old": old, "value": new})
                rs[k] = new
        rep[tn] = {"moved": moved, "unsolved": notes}
    json.dump({"ops": ops}, open(opsf, "w"), separators=(",", ":"))
    json.dump(rep, open(repf, "w"), indent=1)
    import collections
    mv = collections.Counter(); un = collections.Counter()
    for tn, v in rep.items():
        for R, m in v["moved"].items(): mv[(tn.split("__")[0], R, m[2], m[3], m[0], m[1])] += 1
        for n in v["unsolved"]: un[(tn.split("__")[0], str(n[:3]))] += 1
    for k, c in sorted(mv.items()): print("moved", c, k)
    for k, c in sorted(un.items()): print("UNSOLVED", c, k)
    print("ops", len(ops), "types", len(rep))

if __name__ == "__main__":
    main()
