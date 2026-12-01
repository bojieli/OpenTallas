#!/usr/bin/env python3
"""S81-OWN-BKSEL 11-30: re-seat the bk_sel__t2 internal-station flops out of the macro corners (GRT-0116).

The plan wrote the s / l / o / c station chains of quarters 2 and 3 along the macro pin faces: y 375-465 across the
bottom-right corner of quarter 2 (1641.7, 388.8) and over the control core, part of them inside a hard core outline, so
the legaliser piled them on the corner and global route overflowed there (3,600 bits through one corner) while the area
below quarter 2 (x 950-1665, y 150-370) stays empty.  Rules, all in type coordinates:
  1. west of the corner (x < 1665) the upper station band moves down into the free area, weighted in from x 1380;
  2. the bottom row (y 125-155, between the load bands and quarter 0) is split into one y band per bus;
  3. over the control / collector cores the band is spread over the whole free height up to the transmitter;
  4. any relay site inside a hard core (inflated MARGIN um) is pushed out of its nearest side, order kept;
  5. the three 276-bit registers seated on ONE point (vo_n, u_rn.u.o, u_vm.o) are spread over a window.
Input: the plan type (relay_sites, hard_cores) and the core moves (OT_MACRO_MOVES text, the kit form).
Output: a plan copy with new relay_sites (and, with --move-cores, the new hard_cores origins) for that one type.
"""
import argparse, json, re, sys

TYPE = "bk_sel__t2"
MARGIN = 12.0


def lerp(v, a, b, c, d):
    return c + (min(max(v, a), b) - a) * (d - c) / (b - a)


def clip01(v):
    return min(max(v, 0.0), 1.0)


def spread(y, top):
    """The upper bit lanes (y 384-425) opened up over the height between a core top and the transmitter."""
    return min(max(top + 14.0 + 1.7 * (y - 384.0), top + 14.0), 466.0)


def core_boxes(t, moves=""):
    """-> {inst: [x0, y0, x1, y1]} with the OT_MACRO_MOVES entries (inst:x:y) applied."""
    to = {}
    for e in filter(None, moves.split(",")):
        f = e.split(":")
        to[f[0]] = (float(f[1]), float(f[2]))
    unknown = set(to) - {c["inst"] for c in t["hard_cores"]}
    if unknown:
        raise ValueError(f"moves name no hard core: {sorted(unknown)}")
    out = {}
    for c in t["hard_cores"]:
        x, y = to.get(c["inst"], c["origin_um"])
        ox, oy = c.get("track_offset_um") or (0.0, 0.0)
        w, h = c["outline_um"]
        out[c["inst"]] = [x + ox, y + oy, x + ox + w, y + oy + h]
    return out


def legal(x, y, boxes, outline):
    """Push a site that is inside a core (inflated MARGIN) out of the nearest side; a little of the depth is kept so a row of
    sites does not collapse onto one line."""
    for _ in range(2):
        for x0, y0, x1, y1 in boxes.values():
            if not (x0 - MARGIN < x < x1 + MARGIN and y0 - MARGIN < y < y1 + MARGIN):
                continue
            c = []
            if y0 - MARGIN > 5: c.append((y - (y0 - MARGIN), "B"))
            if y1 + MARGIN < outline[1] - 5: c.append(((y1 + MARGIN) - y, "T"))
            if x0 - MARGIN > 5: c.append((x - (x0 - MARGIN), "L"))
            if x1 + MARGIN < outline[0] - 5: c.append(((x1 + MARGIN) - x, "R"))
            d, s = min(c)
            off = MARGIN + 0.06 * max(0.0, d - MARGIN)
            if s == "B": y = y0 - off
            elif s == "T": y = y1 + off
            elif s == "L": x = x0 - off
            else: x = x1 + off
    return x, y


def reseat(name, x, y, boxes, outline):
    m = re.match(r"u_core\.u_sel\.u_stn_([clos])\.(?:g_r\.r\[\d+\]|q)\[(\d+)\]$", name)
    if m:
        bus = m[1]
        c, g = boxes["u_bk_sel.u_sel.u_c"], boxes["u_bk_sel.u_sel.u_g"]
        q2 = boxes["u_bk_sel.u_sel.g_q[2].u_q"]
        corner, back = q2[2], q2[2] + 138.0
        if 950 <= x < back and 330 <= y <= 470:                              # rules 1, 3: one continuous blend in x
            low = y + clip01((x - 1380.0) / 200.0) * (lerp(y, 330, 470, 262, q2[1] - 21.0) - y)
            high = spread(y, c[3])
            w = clip01((x - corner) / (back - corner))
            y = (1.0 - w) * low + w * high
        elif back <= x < g[2] + 78.0 and 360 <= y <= 465:                    # rule 3
            y = spread(y, c[3] if x < g[0] - 18.0 else g[3])
        elif 125 <= y <= 155 and 560 <= x <= 2000 and bus != "s":            # rule 2
            w = clip01((x - 700.0) / 200.0) * clip01((1900.0 - x) / 200.0)
            y -= w * {"l": 45.0, "o": 22.0, "c": 33.0}[bus]
    m = re.match(r"u_core\.(vo_n|u_sel\.u_rn\.u\.o|u_vm\.o)\[(\d+)\]$", name)
    if m:                                                                    # rule 5
        b = int(m[2]); f = b / 275.0
        if m[1] == "vo_n":
            x, y = 2414.0 + 76.0 * f, 345.0 + 9.0 * (b % 13)
        elif m[1] == "u_sel.u_rn.u.o":
            x, y = 2300.0 + 100.0 * f, 400.0 + 5.0 * (b % 10)
        else:
            x, y = 1935.0 + 75.0 * f, 440.0 - 4.0 * (b % 8)
    x, y = legal(x, y, boxes, outline)                                       # rule 4
    return round(x, 3), round(y, 3)


def apply(plan, moves="", move_cores=False):
    t = plan["partition_types"][TYPE]
    boxes = core_boxes(t, moves)
    out = t["outline_um"]
    old = t["relay_sites"]
    new = {k: list(reseat(k, v[0], v[1], boxes, out)) for k, v in old.items()}
    t["relay_sites"] = new
    if move_cores:
        to = {e.split(":")[0]: [float(e.split(":")[1]), float(e.split(":")[2])] for e in filter(None, moves.split(","))}
        for c in t["hard_cores"]:
            if c["inst"] in to:
                c["origin_um"] = to[c["inst"]]
    return old, new, boxes


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan"); ap.add_argument("--out", help="plan copy to write")
    ap.add_argument("--overlay", help="type-overlay-1 file (relay_sites of this type against this plan) to write")
    ap.add_argument("--moves", default="", help="OT_MACRO_MOVES text, inst:x:y,...")
    ap.add_argument("--move-cores", action="store_true", help="write the moves into hard_cores (die plan delta form)")
    a = ap.parse_args()
    if not (a.out or a.overlay):
        ap.error("give --out or --overlay")
    plan = json.load(open(a.plan))
    base = None
    if a.overlay:
        import type_overlay as TO
        base = TO.plan_sha(plan)
    old, new, boxes = apply(plan, a.moves, a.move_cores)
    n = sum(1 for k in old if abs(old[k][0] - new[k][0]) + abs(old[k][1] - new[k][1]) > 0.5)
    inside = sum(1 for x, y in new.values() for b in boxes.values() if b[0] < x < b[2] and b[1] < y < b[3])
    if a.out:
        json.dump(plan, open(a.out, "w"))
    if a.overlay:
        json.dump({"format": TO.FORMAT, "type": TYPE, "base_plan_sha256": base,
                   "note": "S81-OWN-BKSEL station reseat, moves " + a.moves,
                   "relay_sites": {k: v for k, v in new.items() if v != old[k]}}, open(a.overlay, "w"))
    print(f"S81_BKSEL_RESEAT moved {n} of {len(old)} relay sites; sites inside a core after: {inside}")
    return 1 if inside else 0


if __name__ == "__main__":
    sys.exit(main())
