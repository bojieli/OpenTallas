#!/usr/bin/env python3
"""KV row PV-RELAY-D2 (KVT-PVRELAY 12-01): seat the delay bank BETWEEN two seated relay stages of every kv3_pv type.

Chain, per bit: qkd_rlyi_258s u_pv_u_<TQ>_<a>_r0.b -> ot_dp_dly #(258, 2) u_d2_pv_u_<TQ>_<a>_r0_b -> 2:1 mux (select
u_pv_u_<TQ>_<a+3>_r0.s_r) -> u_pv_u_<TQ>_<a+3>_r0.b.  The plan seats the b flops (and s_r) of both stages FIRM but gave the
two ranks of the bank between them no seat.  Measured on the C2 kv3_pv_v4n kit (3_5, TT, -938 ps): GPL put the ranks of the
low bits 400-700 um OUTSIDE the leg (bit 54: b24 (541,344), bank (475,149), b27 (883,783)), and the mux gates followed the
bank, so the select path ran s_r -> AND2 (443,203) -> AO21 (1008,635) -> b27: about 1,850 um through the gates for a
select flop 220 um from its data bit.
Row: relay_sites for every bank bit whose two ends are both seated, at 1/3 and 2/3 of the Manhattan leg between the two
b seats (straight, y first or x first: whichever crosses the least hard core; a point still inside a core is moved to its
nearest edge; the kit places each key on the nearest legal free site).
Placement keys only: netlist, function, latency and constraints unchanged.  A bit with an unseated end is left to GPL.

usage: rows_kv_pvrelay_d2.py IN.json OUT.json REPORT.json [--only T1,T2]"""
import hashlib
import json
import re
import sys

B_KEY = re.compile(r"^u_pv_u_(T\dQ\d)_(\d+)_r0\.b\[(\d+)\]$")
RANKS = 2            # D of the bank between the stages (ot_dp_dly #(.W(258), .D(2)))
STEP = 3             # the next relay stage of the same lane: <a> -> <a+3>
CLEAR = 2.0


class RowError(ValueError):
    pass


def cores(t):
    out = []
    for h in t.get("hard_cores") or []:
        if "origin_um" in h and "outline_um" in h:
            dx, dy = h.get("track_offset_um", [0.0, 0.0])
            x, y = h["origin_um"][0] + dx, h["origin_um"][1] + dy
            out.append((x - CLEAR, y - CLEAR, x + h["outline_um"][0] + CLEAR, y + h["outline_um"][1] + CLEAR))
    return out


def outside(p, boxes, w, h):
    """p, or the nearest point on the edge of the core box that holds it (kept inside the type outline)"""
    x, y = p
    for x0, y0, x1, y1 in boxes:
        if x0 < x < x1 and y0 < y < y1:
            cands = [(d, q) for d, q in ((x - x0, (x0, y)), (x1 - x, (x1, y)), (y - y0, (x, y0)), (y1 - y, (x, y1)))
                     if 0 <= q[0] <= w and 0 <= q[1] <= h]
            if cands:
                x, y = min(cands)[1]
    return [round(x, 3), round(y, 3)]


def inside_um(pts, boxes, step=2.0):
    """length of a Manhattan / straight polyline that lies inside a core box"""
    s = 0.0
    for a, b in zip(pts, pts[1:]):
        n = max(1, int((abs(b[0] - a[0]) + abs(b[1] - a[1])) / step))
        seg = (abs(b[0] - a[0]) + abs(b[1] - a[1])) / n
        for k in range(n):
            x = a[0] + (k + 0.5) / n * (b[0] - a[0])
            y = a[1] + (k + 0.5) / n * (b[1] - a[1])
            s += seg * any(x0 < x < x1 and y0 < y < y1 for x0, y0, x1, y1 in boxes)
    return s


def route(s, d, boxes):
    """the leg s -> d of equal Manhattan length that crosses the least hard core: straight, y first or x first"""
    cands = [[s, d], [s, [s[0], d[1]], d], [s, [d[0], s[1]], d]]
    return min(cands, key=lambda p: (round(inside_um(p, boxes)), len(p)))


def along(pts, f):
    """the point at fraction f of the polyline's Manhattan length"""
    lens = [abs(b[0] - a[0]) + abs(b[1] - a[1]) for a, b in zip(pts, pts[1:])]
    left = f * sum(lens)
    for (a, b), n in zip(zip(pts, pts[1:]), lens):
        if left <= n and n > 0:
            g = left / n
            return (a[0] + g * (b[0] - a[0]), a[1] + g * (b[1] - a[1]))
        left -= n
    return tuple(pts[-1])


def type_rows(t):
    """-> ({key: [x, y]}, {chain: bits}, points moved off a core) for one type"""
    rs = t.get("relay_sites") or {}
    stages = {}
    for k, v in rs.items():
        m = B_KEY.match(k)
        if m:
            stages.setdefault((m[1], int(m[2])), {})[int(m[3])] = v
    boxes = cores(t)
    w, h = t["outline_um"]
    new, chains, moved = {}, {}, 0
    for (tq, a), src in sorted(stages.items()):
        dst = stages.get((tq, a + STEP))
        if not dst:
            continue
        bits = sorted(set(src) & set(dst))
        for i in bits:
            s, d = src[i][:2], dst[i][:2]
            line = route(s, d, boxes)
            for r in range(RANKS):
                key = f"u_d{RANKS}_pv_u_{tq}_{a}_r0_b.r[{r}][{i}]"
                if key in rs:
                    raise RowError(f"{key} already has a seat: the row is already applied")
                raw = along(line, (r + 1) / (RANKS + 1))
                at = outside(raw, boxes, w, h)
                moved += at != [round(raw[0], 3), round(raw[1], 3)]
                new[key] = at
        if bits:
            leg = max(abs(dst[i][0] - src[i][0]) + abs(dst[i][1] - src[i][1]) for i in bits)
            chains[f"{tq}_{a}"] = {"bits": len(bits), "max_leg_um": round(leg, 1), "max_hop_um": round(leg / (RANKS + 1), 1)}
    return new, chains, moved


def apply(plan, only=None):
    done = {}
    for tn, t in sorted(plan["partition_types"].items()):
        if not tn.startswith("kv3_pv") or (only and tn not in only):
            continue
        new, chains, moved = type_rows(t)
        if new:
            t["relay_sites"].update(new)
            done[tn] = {"seats": len(new), "moved_off_core": moved, "chains": chains}
    if not done:
        raise RowError("no kv3_pv type with two seated relay stages around a bank")
    return done


def main(argv):
    src, dst, rep = argv[:3]
    only = set(argv[argv.index("--only") + 1].split(",")) if "--only" in argv else None
    raw = open(src, "rb").read()
    plan = json.loads(raw)
    done = apply(plan, only)
    with open(dst, "w") as f:
        json.dump(plan, f, separators=(",", ":"), ensure_ascii=False)
        f.write("\n")
    json.dump({"row": "PV-RELAY-D2", "base_sha256": hashlib.sha256(raw).hexdigest(), "types": done, "intended_drops": []},
              open(rep, "w"), indent=1)
    print(f"PV-RELAY-D2: {len(done)} types, {sum(v['seats'] for v in done.values())} bank seats")


if __name__ == "__main__":
    main(sys.argv[1:])
