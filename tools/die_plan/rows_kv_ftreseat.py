#!/usr/bin/env python3
"""rows_kv_ftreseat.py PLAN_IN PLAN_OUT REPORT [--types REGEX] [--limit UM] [--min-width BITS] [--narrow-limit UM] [--tools DIE_PLAN_TOOLS]
                                              [--plan-dir PLAN_OF_RECORD] [--root SOURCE_TREE] [--no-die]

Re-seats the station banks of the WIDE feed-through slots (width >= --min-width, default 1000 bits: the PV response / request
return lanes) of the hg / hgi types at the wide-bus reach (--limit, default 340 um) instead of the street-grid density they carry
today (about 2x denser).  Per slot: the first and the last station stay (their seam hops are the neighbours' business); the
stations in between are spread along the slot's own path, in flow order, the fewest that keep every hop <= limit, each seated on
the nearest legal site: a bank rectangle clear of every placement box (cores, SRAMs, halo), inside the outline, clear of the other
stations of the type and of every reserved clock / reset site.  A slot with no legal seat keeps its old stations and is listed with
the reason (report key `kept`).  With --tools the die follow-up runs: latency.lanes re-derived (fewer stations = fewer lane cycles, the
changed lanes are listed) and every die hop over the 405 um signal reach re-fitted (rows_kv_hgstrip.refit_insert).
--min-width 1 takes every slot: slots under 1000 bits are held to --narrow-limit (default 405, the signal reach) and
never get an added station.
Self-check: max hop in every re-seated slot <= limit, stations = ceil(path / limit) + 1 or listed, strictly forward along the flow.
"""
import copy
import json
import math
import os
import re
import sys
from pathlib import Path

LIMIT = 340.0
NARROW_LIMIT = 405.0         # slots narrower than WIDE_BITS: the signal reach itself (never add stations)
WIDE_BITS = 1000
MIN_WIDTH = 1000
CLEAR = 8.64                 # type_tap_clear: bank to any placement box / other station / reserved site
BANK_W, BANK_H = 1.08, 14.31  # one 20 x 53 site bank
STEP = 2.16
RADIUS = 120.0


def man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def path_len(pts):
    return sum(man(a, b) for a, b in zip(pts, pts[1:]))


def point_at(pts, s):
    """the point at arc length s along the polyline (Manhattan legs)"""
    for a, b in zip(pts, pts[1:]):
        d = man(a, b)
        if s <= d + 1e-9:
            f = 0.0 if d == 0 else s / d
            return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f]
        s -= d
    return list(pts[-1])


def reserved_points(t):
    pts = []
    rs = t.get("reset") or {}
    pts += [tuple(map(float, p[1:3])) for p in rs.get("consumer_sites_um") or []]
    pts += [tuple(map(float, p[:2])) for p in rs.get("local_taps_um") or []]
    ck = t.get("clock") or {}
    pts += [tuple(map(float, e["xy"])) for e in ck.get("added_taps") or [] if isinstance(e, dict) and e.get("xy")]
    rl = t.get("relay_sites") or {}
    pts += [tuple(map(float, v[:2])) for v in (rl.values() if isinstance(rl, dict) else rl) if isinstance(v, (list, tuple))]
    return pts


SITE_X, ROW_Y = 0.054, 0.27


def bank_size(slot):
    """(w, h) um of one station bank: the bounding box of its exact bit sites (plus one cell) when the slot carries them, else the
    3-column estimate of the plan's wide banks"""
    st = (slot.get("bit_sites_um") or [None])[0]
    if st:
        cw, ch = slot.get("bit_site_cell_um") or (1.404, 0.27)
        xs, ys = [p[0] for p in st], [p[1] for p in st]
        return max(xs) - min(xs) + cw, max(ys) - min(ys) + ch
    return (7.0, math.ceil(int(slot["width"]) / 3) * ROW_Y) if int(slot["width"]) >= 48 else (BANK_W, BANK_H)


def rebuild_bit_sites(slot, new):
    """exact bit sites for the new stations: stage j (the station regs[j + 1]) = the old first stage translated so that its box is
    centred on the station, on the site grid (x 0.054, y two rows to keep the row orientation)"""
    tpl = slot["bit_sites_um"][0]
    x0, x1 = min(p[0] for p in tpl), max(p[0] for p in tpl)
    y0, y1 = min(p[1] for p in tpl), max(p[1] for p in tpl)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    stages = []
    for j in range(len(new) - 1):
        px, py = new[j + 1]
        dx = round((px - cx) / SITE_X) * SITE_X
        dy = round((py - cy) / (2 * ROW_Y)) * 2 * ROW_Y
        stages.append([[round(p[0] + dx, 4), round(p[1] + dy, 4)] for p in tpl])
    slot["bit_sites_um"] = stages


def free_seat(c, w, h, boxes, taken, reserved, clear=CLEAR, size=(BANK_W, BANK_H)):
    x, y = c
    hx, hy = size[0] / 2, size[1] / 2
    if not (clear + hx <= x <= w - clear - hx and clear + hy <= y <= h - clear - hy):
        return False
    if any(a - hx < x < cc + hx and b - hy < y < d + hy for a, b, cc, d in boxes):
        return False
    if any(abs(x - a) < clear and abs(y - b) < clear for a, b in taken):
        return False
    return not any(abs(x - a) < clear and abs(y - b) < clear for a, b in reserved)


def candidates(q, step=STEP, radius=RADIUS):
    """seats around q, nearest first (Manhattan rings on the site grid)"""
    yield (round(q[0], 3), round(q[1], 3))
    n = int(radius / step)
    for k in range(1, n + 1):
        ring = []
        for i in range(-k, k + 1):
            ring += [(q[0] + i * step, q[1] + k * step), (q[0] + i * step, q[1] - k * step)]
            if abs(i) != k:
                ring += [(q[0] + k * step, q[1] + i * step), (q[0] - k * step, q[1] + i * step)]
        for p in sorted(ring, key=lambda p: man(p, q)):
            yield (round(p[0], 3), round(p[1], 3))


def reseat_slot(regs, w, h, boxes, taken, reserved, limit=LIMIT, extra=0, size=(BANK_W, BANK_H)):
    """-> (new regs, None) or (None, reason).  regs[0] and regs[-1] stay."""
    pts = [list(map(float, r)) for r in regs]
    L = path_len(pts)
    n = max(2, math.ceil(L / limit - 1e-9) + 1 + extra)
    old_max = max(man(p, q) for p, q in zip(pts, pts[1:]))
    if n > len(pts) or (n == len(pts) and old_max <= limit + 1e-6):
        return None, f"already {len(pts)} stations (needs {n}), max hop {old_max:.1f}"
    out = [pts[0]]
    for i in range(1, n - 1):
        q = point_at(pts, L * i / (n - 1))
        last = out[-1]
        left = n - 1 - i                              # hops still to make after this station
        seat = None
        for c in candidates(q):
            if man(c, last) > limit or man(c, pts[-1]) > limit * left:
                continue
            if man(c, pts[0]) <= man(last, pts[0]) + 1e-9:        # not back against the flow
                continue
            if free_seat(c, w, h, boxes, taken + out, reserved, size=size):
                seat = list(c)
                break
        if seat is None:
            return None, f"no legal seat within {RADIUS:g} um of ({q[0]:.1f}, {q[1]:.1f}) for station {i + 1} of {n}"
        out.append(seat)
    out.append(pts[-1])
    hops = [man(a, b) for a, b in zip(out, out[1:])]
    if max(hops) > limit + 1e-6:
        return None, f"hop {max(hops):.1f} um over {limit:g} after seating {n} stations"
    return [[round(v, 4) for v in p] for p in out], None


def slot_report(tn, s, old, new, limit=LIMIT):
    h0 = [man(a, b) for a, b in zip(old, old[1:])]
    h1 = [man(a, b) for a, b in zip(new, new[1:])]
    return dict(type=tn, slot=s["name"], width=s["width"], path_um=round(path_len(old), 1), stations_before=len(old),
                stations_after=len(new), flops_saved=(len(old) - len(new)) * int(s["width"]),
                max_hop_before=round(max(h0), 1), max_hop_after=round(max(h1), 1),
                mean_hop_after=round(sum(h1) / len(h1), 1), need=math.ceil(path_len(old) / limit - 1e-9) + 1, limit=limit)


def reseat_types(plan, types, tools, plan_path, limit, min_width, narrow_limit=NARROW_LIMIT):
    """-> (rows, violations); mutates plan"""
    sys.path.insert(0, str(tools))
    import schema as SC
    from placement_obstacles import placement_boxes
    P = SC.Plan(plan, plan_path)
    rows, viol, kept = [], [], []
    for tn in types:
        t = plan["partition_types"][tn]
        typ = P.types[tn]
        w, h = typ["outline_um"]
        clear = SC.type_tap_clear(typ)
        boxes = list(placement_boxes(typ, halo=clear).values())
        reserved = reserved_points(t)
        slots = [s for s in t.get("ft_slots") or [] if int(s["width"]) >= min_width and len(s.get("regs_um") or []) > 2]
        mine = {id(s) for s in slots}
        taken = [tuple(map(float, r)) for s in t.get("ft_slots") or [] if id(s) not in mine for r in s.get("regs_um") or []]
        for s in slots:
            lim = limit if int(s["width"]) >= WIDE_BITS else narrow_limit
            old = [list(map(float, r)) for r in s["regs_um"]]
            new, why = None, None
            for extra in range(0, 3):                 # one more station when the legal seats cannot hold the minimum
                new, why = reseat_slot(old, w, h, boxes, taken, reserved, lim, extra, bank_size(s))
                if new or why.startswith("already"):
                    break
            if new is None:
                h0 = [man(a, b) for a, b in zip(old, old[1:])]
                kept.append(dict(type=tn, slot=s["name"], width=s["width"], stations=len(old), path_um=round(path_len(old), 1),
                                 max_hop=round(max(h0), 1), limit=lim, reason=why))
                continue                                   # kept as it is; the reason is listed in `kept` (never a failure)
            s["regs_um"] = new
            s["stations"] = len(new)
            if s.get("bit_sites_um"):
                rebuild_bit_sites(s, new)
            note = f"KV-AREA-HGTILE ftreseat: {len(old)} -> {len(new)} stations at <= {lim:g} um hops (was max {slot_report(tn, s, old, new, lim)['max_hop_before']})"
            s["note"] = (s.get("note", "") + " | " if s.get("note") else "") + note
            taken += [tuple(p) for p in new]
            rows.append(slot_report(tn, s, old, new, lim))
    return rows, viol, kept


def main(argv):
    pin, pout, report = (str(Path(x).resolve()) for x in argv[:3])
    a = argv[3:]
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    rx = opt("--types", r"^kv3_hgi?(_|$)")
    limit, min_width = float(opt("--limit", LIMIT)), int(opt("--min-width", MIN_WIDTH))
    narrow = float(opt("--narrow-limit", NARROW_LIMIT))
    root = Path(opt("--root", ".")).resolve()
    plan_dir = Path(opt("--plan-dir", Path(pin).parent)).resolve()
    plan_path = plan_dir / Path(pin).name
    tools = opt("--tools")
    if not tools:
        raise SystemExit("rows_kv_ftreseat: --tools DIE_PLAN_TOOLS is needed (placement boxes, tap clearance)")
    tools = str(Path(tools).resolve())
    os.chdir(root)
    plan = json.loads(Path(pin).read_text())
    base = copy.deepcopy(plan)
    types = sorted(k for k in plan["partition_types"] if re.search(rx, k))
    if not types:
        raise SystemExit("rows_kv_ftreseat: no type matches " + rx)
    rows, viol, kept = reseat_types(plan, types, tools, plan_path, limit, min_width, narrow)
    for r in rows:
        print("KV_FTRESEAT", json.dumps(r), flush=True)
    die = {}
    if "--no-die" not in a and rows:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import rows_kv_hgtile8 as H8
        H8.die_refit(plan, base, {r["type"] for r in rows}, tools, die)
        print("KV_FTRESEAT die follow-up", json.dumps({k: die.get(k) for k in ("hops_over_final", "lane_cycles_by_row")})[:1500], flush=True)
        if die.get("hops_over_final"):
            viol.append(f"{die['hops_over_final']} die hops over 405 um after the re-seat")
    Path(pout).write_text(json.dumps(plan, separators=(",", ":")) + "\n")
    Path(report).write_text(json.dumps(dict(slots=rows, kept=kept, violations=viol, die=die, limit=limit, narrow_limit=narrow, min_width=min_width,
                                            flops_saved=sum(r["flops_saved"] for r in rows)), indent=1) + "\n")
    for k in kept:
        print("KV_FTRESEAT KEPT", json.dumps(k))
    print("KV_FTRESEAT slots", len(rows), "stations removed", sum(r["stations_before"] - r["stations_after"] for r in rows),
          "flops saved", sum(r["flops_saved"] for r in rows), "violations", len(viol), flush=True)
    for v in viol:
        print("KV_FTRESEAT VIOLATION", v)
    return 1 if viol else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
