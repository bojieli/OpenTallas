"""DIEPAD 12-24: R8 landing pads of COUNTED (routed) sink units are built as DIE-LEVEL pad stations, never inside the unit.

A table member (asbuilt.land_r8_extra, r8 member schema) may carry ``die_pad`` = k: of its ``pad`` stages, the last k are
extra stages owed on top of what the counted unit was built with.  Without this feature the bind puts all ``pad`` stages
into the sink partition's module (reset-less ot_dp_dly after the in-boundary flop), which edits a counted block.  With
asbuilt.land_pad_at_die (a list of regexes on "<sink leaf path>.<port>", "*" = every member with die_pad) the unit keeps
its built stages (pad - die_pad) and the k stages become ot_dp_dly stations in the die top, on the link wire in front of
the sink unit's input pin, in the street next to the unit's face, at most MAX_HOP_UM between neighbouring stations and
between the first station and the face.

Pure functions only (tests run the real lines):
    die_adds(member_pad, die_pad, selected)   -> (in_module_pad, die_add)
    rect(plan, part)                          -> (x0, y0, x1, y1) of a partition
    plan_stations(plan, src, dst, add, ...)   -> station list [{D, x, y, hop_um}] and the hop plan
    top_chain(nm, ...)                        -> (wires, instances, out_net) for one link wire
"""
import math
import re

MAX_HOP_UM = 405.0
STREET_UM = 4.0          # a station centre sits this far outside the sink face


class DiePadError(ValueError):
    pass


def selected(patterns, path_port):
    """asbuilt.land_pad_at_die: absent/false = feature off; true or ["*"] = all; else regexes on '<sink leaf path>.<port>'"""
    if not patterns:
        return False
    if patterns is True:
        return True
    return any(p == "*" or re.fullmatch(p, path_port) for p in patterns)


def die_adds(member_pad, die_pad, is_selected):
    """-> (stages left in the sink module, stages moved to the die top).  die_pad without the key is an error: a table that
    asks for die stations must not silently fall back to padding the counted unit."""
    die_pad = int(die_pad or 0)
    if die_pad < 0 or die_pad > member_pad:
        raise DiePadError(f"die_pad {die_pad} outside 0..pad {member_pad}")
    if die_pad and not is_selected:
        raise DiePadError(f"member asks die_pad {die_pad} but asbuilt.land_pad_at_die does not select it "
                          "(refusing to pad the counted unit instead)")
    return member_pad - die_pad, die_pad


def rect(plan, part):
    """partition rectangle from origin_um and its type's outline_um (a 90/270 degree orient swaps width and height)"""
    p = next((x for x in plan["partitions"] if x["name"] == part), None)
    if p is None:
        raise DiePadError(f"partition {part} not in the plan")
    w, h = plan["partition_types"][p["type"]]["outline_um"]
    if str(p.get("orient", "R0")) in ("R90", "R270", "MXR90", "MYR90"):
        w, h = h, w
    x, y = p["origin_um"]
    return (x, y, x + w, y + h)


def _face_toward(r, c):
    """-> (face midpoint on the side of rect r that looks at point c, outward unit vector)"""
    x0, y0, x1, y1 = r
    cx, cy = (x0 + x1) / 2.0, (y0 + y1) / 2.0
    dx, dy = c[0] - cx, c[1] - cy
    if abs(dx) / max(x1 - x0, 1e-9) >= abs(dy) / max(y1 - y0, 1e-9):
        return ((x1, cy), (1, 0)) if dx >= 0 else ((x0, cy), (-1, 0))
    return ((cx, y1), (0, 1)) if dy >= 0 else ((cx, y0), (0, -1))


def plan_stations(plan, src, dst, add, max_hop=MAX_HOP_UM, street=STREET_UM):
    """Stations for `add` extra stages in front of partition dst, fed from partition src.

    Stations sit on the straight street from dst's face (the side looking at src) toward src, nearest the unit first:
    n = min(add, max(1, ceil(dist / max_hop) - 1)) stations (a long way gets more, shorter segments), the stages split
    over them (remainder to the stations nearest the unit).  Spacing is min(max_hop, dist / (n + 1)), so the first station
    is within max_hop of the face and neighbours are within max_hop.  Returns a dict: stations in SIGNAL order (source
    side first), each {D, x, y}, plus hop_um (face->s1->s2..) and dist_um (face to the source face, Manhattan)."""
    if add <= 0:
        return dict(stations=[], hops_um=[], dist_um=0.0, n=0)
    rs, rd = rect(plan, src), rect(plan, dst)
    fd, ud = _face_toward(rd, ((rs[0] + rs[2]) / 2.0, (rs[1] + rs[3]) / 2.0))
    fs, _ = _face_toward(rs, ((rd[0] + rd[2]) / 2.0, (rd[1] + rd[3]) / 2.0))
    dist = abs(fd[0] - fs[0]) + abs(fd[1] - fs[1])
    n = max(1, min(add, math.ceil(dist / max_hop) - 1)) if dist > max_hop else 1
    step = min(max_hop, max(dist, 1.0) / (n + 1))
    base, rem = divmod(add, n)
    nearest_first = []
    for k in range(n):
        d = base + (1 if k < rem else 0)               # remainder goes to the stations nearest the unit
        off = street + step * k
        nearest_first.append(dict(D=d, x=round(fd[0] + ud[0] * off, 3), y=round(fd[1] + ud[1] * off, 3)))
    hops = [round(street if k == 0 else step, 3) for k in range(n)]
    if any(h > max_hop + 1e-9 for h in hops):
        raise DiePadError(f"{src}->{dst}: hop {max(hops):.1f} um exceeds {max_hop}")
    return dict(stations=list(reversed(nearest_first)), hops_um=hops, dist_um=round(dist, 3), n=n)


def top_chain(nm, width, groups, plans, clk, uid):
    """Die-top RTL for one link wire `nm` ([width-1:0], data + epoch last) whose bits j in groups[add] get `add` extra
    stages.  -> (wires, instances, out_net).  Every other bit passes through unchanged (the epoch bit too: the in-module
    pads never delayed it either).  plans[add] is a plan_stations() result; its stations are chained in signal order."""
    out = f"{nm}_dp"
    wires = [f"    wire [{width - 1}:0] {out};"]
    insts, assigns = [], {}
    for add, bits in sorted(groups.items()):
        st = plans[add]["stations"]
        if sum(s["D"] for s in st) != add:
            raise DiePadError(f"{nm}: stations carry {sum(s['D'] for s in st)} stages, {add} owed")
        cur = "{" + ", ".join(f"{nm}[{j}]" for j in reversed(bits)) + "}"     # concat: the first listed is the MSB, bits[0] the LSB
        for k, s in enumerate(st):
            q = f"{nm}_dpa{add}s{k}"
            wires.append(f"    wire [{len(bits) - 1}:0] {q};")
            insts.append(f"    (* ot_die_pad_site = \"{s['x']} {s['y']}\" *) ot_dp_dly #(.W({len(bits)}), .D({s['D']})) "
                         f"u_dpad_{uid}_a{add}_s{k} (.clk({clk}), .d({cur}), .q({q}));  // die pad station: {s['D']} stage(s)")
            cur = q
        for i, j in enumerate(bits):
            assigns[j] = f"{cur}[{i}]"
    for j in range(width):
        insts.append(f"    assign {out}[{j}] = {assigns.get(j, f'{nm}[{j}]')};")
    return wires, insts, out
