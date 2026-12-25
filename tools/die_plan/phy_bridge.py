#!/usr/bin/env python3
"""phy_bridge: register BRIDGE partitions between a rigid hard partition (the S81 HBM PHY) and partners that moved.

When a die grows and a hard partition keeps its place, the ports between it and its partners no longer abut: a strip
(or a widened seam) lies between the two pin windows and the partner's window is shifted along the face.  A bridge is
a partition in that gap whose ONLY contents are ft slots, one per port, each a chain of `stations` ot_dp_st registers
(data + reset epoch) from the pin window on one face to the shifted pin window on the other.  It is the plan's existing
pure-register partition (the slice_station__t* types: contents [], ft_slots[]) in a new shape, so nothing new is
generated: tools/die_plan/gen_rtl.py and bind.py write its RTL, schema.Plan.lane_latency() prices it and <die>_lat_pkg
hands the new lane depth to the compiler.  What this tool adds is the ROWS (no plan tool wrote a register partition
into a strip) and the CONTRACT those rows must keep.

    phy_bridge.py rows  PLAN.json --hard phy_hbm [--strip-h 432] [--shift svc_2=604.8,svc_4=1209.6 ...]
                        [--hard-shift 1209.6] [--hop-um 380] [--no-merge] [--stagger GAP [--stagger-in PART,..]]
                        --out ROWS.json [--tsv SITES.tsv]
    phy_bridge.py check ROWS.json [--proven-depth 31]            contract of the rows; exit 1 on a violation
    phy_bridge.py apply PLAN.json ROWS.json OUT.json             the plan with the bridges (types, partitions, ports, lanes)
    phy_bridge.py mini  ROWS.json BRIDGE --out MINI.json         a stand-alone plan of ONE bridge (die IO on both faces):
                                                                 the input of `gen.py rtl` / `gen.py phys` for its kit
    phy_bridge.py bench ROWS.json BRIDGE --out DIR               the bridge's module (gen.py rtl), one copy per planted
                                                                 fault and the tables of rtl/test/phy_bridge/tb_phy_bridge.sv

Geometry (rows).  Both pin windows of a port are read from the plan's own geometry (partition origin + orient + the
type-frame window of the bus / ft slot), never from the port row, so the same call works on a re-floored plan (the
partners already sit at their new place) and on the base plan with --shift (the partners are moved here, the gap across
the face is --strip-h).  --hard-shift moves the hard partition rigidly along x.  For every port:
    along  = shift of the partner's window against the hard partition's window, along the face
    across = the gap between the two faces
    path   = |along| + across (every bit travels exactly this: the bit order is the same at both ends)
    stations = ceil(path / hop-um), at least 1; then EQUALISED per partner and direction (contract rule 1).
Station 0 is the in-face register (the kit places it at the pin, face_flops.tcl); stations 1 .. k-1 get exact per-bit
sites (bit_sites_um) on a SHEARED ROW BANK: bit i of station j sits at its in pin + j/k of (along, across).  Every bit
of every hop then travels path / k, the ribbons of two ports with the same shift never cross, and the bits keep the
pin order (no fan-in to a compact bank and back).
Stagger (--stagger GAP, 12-23).  Two ports that flow in OPPOSITE directions across the gap (hard -> partner and partner ->
hard) with the same shear lie side by side with their pin windows touching, so their sheared ribbons touch along a SEAM
and every station and hop buffer cloud of the one meets that of the other (the 8_12 bridge: ft3 | ft4 at x = 2358.7 um,
station 2, 1855 markers in one 12 x 15 um box, global-route overflow 466).  --stagger opens GAP um of clear distance at
each such seam: the left ribbon's internal stations move west and its right neighbour's east by GAP/2/(1+|along|/across)
each and, so that no hop gets longer, across by the same amount the other way (sign(along)*d_along + sign(flow)*d_across
= 0: every end hop keeps its Manhattan length; the pin rows do not move).  Station count, bit order and hop sum are the
unstaggered ones; rule 7 of check proves the gap.  Without the option the rows are those of the first release, bit for bit.
Bridges whose spans along the face overlap are merged into one partition (a partition must touch both faces, so they
cannot be stacked); --no-merge refuses instead.

Contract (check; the same list is in tools/die_plan/PHY_BRIDGE.md):
  1. equal depth: all ports of one partner in one direction have the same station count (a status bit that travels on
     its own port, e.g. flt of svc_8 = one k_rdy bit, keeps its relation to the completions on the data port).
  2. pure pipeline: a slot holds stations and nothing else -- no enable, no valid gating, no skid, no FIFO.  The buses
     are credit / schedule controlled end to end; a skid on a pair that spans two lanes would break it.
  3. every per-bit hop <= the plan's ft_station_max_um (405); hop-um is the design target below it.
  4. order: in_order = out_order = the port's order; width and layers unchanged; both pin windows inside the outline.
  5. the added depth keeps each lane inside --proven-depth (the transport gate rtl/dsrom_sys/s81_ph/ctrl/test/
     run_ctrl_pcr_transport.sh runs the real controller against the real PHY controller up to 31 / 31).
  6. reset: data registers are reset-less and are flushed by the producer; reset must be held for more cycles than the
     deepest lane (rows.reset_min_cycles) before either end is released.
  7. seam (rows made with --stagger): counter-flowing sheared ribbons of a staggered bridge are not closer than SEAM_UM
     (20 um), and a moved pair is not closer than 0.9 x the stagger.
"""
import argparse
import hashlib
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

SCHEMA = "opentallas.phy_bridge_rows.v1"
GRID = 8.64                  # die lattice (schema.GRID_UM)
SITE_X, ROW_Y = 0.054, 0.27  # ASAP7 site
CELL = (1.404, 0.27)         # station bit cell envelope (the bit_site_cell_um of every S81 slot)
REACH = 405.0                # schema.SIGNAL_REACH_UM
SEAM_UM = 20.0               # counter-flowing ribbons whose edges lie closer than this (at mid gap) MEET at a seam
OPP = dict(N="S", S="N", E="W", W="E")
EPS = 1e-6


class BridgeError(Exception):
    pass


def sha12(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 22), b""):
            h.update(blk)
    return h.hexdigest()[:12]


def r3(v):
    return round(float(v), 3)


# ------------------------------------------------------------------------------------------------------- geometry
def _bus_row(t, bus):
    """(face, [lo, hi], order, layers, width) of a bus or ft-slot end in the TYPE frame."""
    for b in t.get("buses", []):
        if b["name"] == bus:
            return b["face"], list(b["window_um"]), b.get("order", "lsb_low"), b.get("layers"), b["width"]
    for s in t.get("ft_slots", []):
        for sfx, fk, wk, lk, ok in (("_i", "in_face", "in_window_um", "in_layers", "in_order"),
                                    ("_o", "out_face", "out_window_um", "out_layers", "out_order")):
            if s["name"] + sfx == bus:
                if wk not in s:
                    raise BridgeError(f"ft slot {s['name']} has no {wk}: the pin window must be in the type row")
                return (s[fk], list(s[wk]), s.get(ok, s.get("order", "lsb_low")), s.get(lk, s.get("layers")),
                        s["width"])
    raise BridgeError(f"bus {bus} not in the type")


def end_window(raw, parts, part, bus, moves):
    """Pin window of `part`.`bus` in the DIE frame: dict(face, lo, hi, at) -- face in the die frame, [lo, hi] along the
    face, at = the face's own coordinate (y of an N / S face, x of an E / W face).  `moves` = {part: (dx, dy)}."""
    p = parts[part]
    t = raw["partition_types"][p["type"]]
    face, (lo, hi), order, layers, width = _bus_row(t, bus)
    W, H = t["outline_um"]
    ox, oy = p["origin_um"]
    dx, dy = moves.get(part, (0.0, 0.0))
    ox, oy = ox + dx, oy + dy
    orient = p.get("orient", "R0")
    fx, fy = orient in ("MY", "R180"), orient in ("MX", "R180")     # mirrored in x / in y
    if face in "NS":
        if fx:
            lo, hi = W - hi, W - lo
            order = "lsb_high" if order == "lsb_low" else "lsb_low"
        if fy:
            face = OPP[face]
        return dict(face=face, lo=ox + lo, hi=ox + hi, at=oy + (H if face == "N" else 0.0), order=order,
                    layers=layers, width=width)
    if fy:
        lo, hi = H - hi, H - lo
        order = "lsb_high" if order == "lsb_low" else "lsb_low"
    if fx:
        face = OPP[face]
    return dict(face=face, lo=oy + lo, hi=oy + hi, at=ox + (W if face == "E" else 0.0), order=order, layers=layers,
                width=width)


def snap(v, g, up=False):
    k = v / g
    k = math.ceil(k - 1e-9) if up else math.floor(k + 1e-9)
    return round(k * g, 6)


def bit_sites(width, in_lo, in_hi, order, along, across, k, in_at, sgn_across, vertical_gap, origin, outline=None,
              shift=(0.0, 0.0)):
    """Sheared row bank of one slot.  Returns (regs, sites, worst):
    regs   k station points in the TYPE frame (station 0 = the in pin row, then the centre of each internal bank);
    sites  k - 1 stages (stations 1 .. k-1) of width + 1 cell lower-left points (payload bits, then the epoch);
    worst  the longest hop of any bit (in pin -> station 1 -> ... -> station k-1 -> out pin), centre to centre.
    `origin` is the bridge's lower-left corner in the die frame.  Bits that share one cell width along the face are
    stacked across it (rows of a vertical gap, columns of a horizontal one), so no two bits of a stage share a site.
    `shift` = (along, across) die-frame displacement of every INTERNAL station (the pin rows stay): the stagger of rows().
    A stage whose end cell would cross the bridge's `outline` (a pin window that starts at the outline's edge: the cell
    is wider than half a pin pitch) is moved as a whole, by less than one cell, back inside."""
    n = width + 1
    pitch = (in_hi - in_lo) / n
    step = ROW_Y if vertical_gap else CELL[0]                        # stacking pitch across the gap
    stack = max(1, math.ceil((CELL[0] if vertical_gap else ROW_Y) / max(pitch, 1e-9)))
    regs, sites, worst, prev = [], [], 0.0, None
    for j in range(k + 1):                                           # j = k is the out pin row (no register there)
        f = j / k
        cur, stage = [], []
        for i in range(n):
            pin = in_lo + (i + 0.5) * pitch if order == "lsb_low" else in_hi - (i + 0.5) * pitch
            a = pin + f * along                                      # along the face, die frame
            c = in_at + sgn_across * f * across                      # across the gap, die frame
            if 0 < j < k:                                            # an internal station: a legal site
                a += shift[0]
                c += shift[1]
                c += (i % stack - (stack - 1) / 2.0) * step
                x, y = (a, c) if vertical_gap else (c, a)
                x = snap(x - origin[0] - CELL[0] / 2.0, SITE_X)
                y = snap(y - origin[1] - CELL[1] / 2.0, ROW_Y)
                stage.append([x, y])
            else:
                x, y = (a, c) if vertical_gap else (c, a)
                cur.append((x - origin[0], y - origin[1]))
        if stage:
            for ax, cell, g in ((0, CELL[0], SITE_X), (1, CELL[1], ROW_Y)):
                if outline is None:
                    break
                lo_, hi_ = min(p[ax] for p in stage), max(p[ax] for p in stage)
                d = snap(-lo_, g, up=True) if lo_ < 0 else (-snap(hi_ - (outline[ax] - cell), g, up=True)
                                                           if hi_ > outline[ax] - cell + EPS else 0.0)
                for p in stage:
                    p[ax] = r3(p[ax] + d)
            stage = [[r3(x), r3(y)] for x, y in stage]
            cur = [(x + CELL[0] / 2.0, y + CELL[1] / 2.0) for x, y in stage]
        if prev is not None:
            worst = max(worst, max(abs(p[0] - q[0]) + abs(p[1] - q[1]) for p, q in zip(cur, prev)))
        prev = cur
        if j < k:
            regs.append([r3(sum(p[0] for p in cur) / n), r3(sum(p[1] for p in cur) / n)])
            if j > 0:
                sites.append(stage)
    return regs, sites, worst


def _interp(xs, ys, x):
    for (x0, y0), (x1, y1) in zip(zip(xs, ys), zip(xs[1:], ys[1:])):
        if x0 - EPS <= x <= x1 + EPS:
            return y0 if x1 - x0 < EPS else y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    raise ValueError(x)


def seam_gaps(t):
    """[(slot, slot, gap_um)] of the counter-flowing slot pairs of a bridge TYPE that have internal stations: the least
    clear distance between the two ribbons' edges (bit centres, cell width added) over the y span both cover between
    their first and last internal station.  Negative = the ribbons overlap.  Vertical gaps (N / S faces) only."""
    prof = {}
    for s in t["ft_slots"]:
        st = s.get("bit_sites_um") or []
        if s["in_face"] not in "NS" or len(st) < 2:
            continue
        pts = sorted((sum(p[1] for p in g) / len(g) + CELL[1] / 2, min(p[0] for p in g),
                      max(p[0] for p in g) + CELL[0]) for g in st)
        prof[s["name"]] = (s["in_face"], [q[0] for q in pts], [q[1] for q in pts], [q[2] for q in pts])
    out = []
    names = sorted(prof)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            fa, ya, la, ha = prof[a]
            fb, yb, lb, hb = prof[b]
            if fa == fb:
                continue
            y0, y1 = max(ya[0], yb[0]), min(ya[-1], yb[-1])
            if y1 - y0 < EPS:
                continue
            gap = 1e18
            for m in range(9):
                y = y0 + (y1 - y0) * m / 8.0
                al, ah, bl, bh = _interp(ya, la, y), _interp(ya, ha, y), _interp(yb, lb, y), _interp(yb, hb, y)
                gap = min(gap, (bl - ah) if bl >= al else (al - bh))
            out.append((a, b, r3(gap)))
    return out


def plan_parts(raw):
    return {p["name"]: p for p in raw["partitions"]}


def lane_of(raw):
    return {pid: ln["id"] for ln in raw.get("lanes", []) for pid in ln["ports"]}


def seam_shifts(cs, c_lo, c_hi, gap):
    """Stagger of the ports of ONE bridge: {id(c): (along, across)} die-frame displacement of the internal stations.
    Two ports that flow in OPPOSITE directions across the gap and whose sheared ribbons touch (edge to edge closer than
    SEAM_UM at mid gap) MEET along a seam; `gap` um of clear distance is opened between them, half by each (the left
    one moves west, the right one east).  The across component keeps every end hop's Manhattan length:
    sign(along) * d_along + sign(flow across) * d_across = 0, so no hop gets longer than in the unstaggered rows.
    A shear of |along| / across moves a ribbon's edge at a fixed y by d_along * (1 + |along| / across), so the
    displacement of one slot is gap / 2 / (1 + |along| / across): a few um for the S81 PHY shear."""
    ym = (c_lo + c_hi) / 2.0
    items = []
    for c in cs:
        f = (ym - c["src"]["at"]) * c["sgn"] / c["across"]
        items.append((c["src"]["lo"] + f * c["along"], c["src"]["hi"] + f * c["along"], c))
    items.sort(key=lambda it: (it[0], it[2]["port"]["id"]))
    d = {id(c): 0.0 for c in cs}
    for (l0, h0, c0), (l1, h1, c1) in zip(items, items[1:]):
        if c0["sgn"] != c1["sgn"] and abs(c0["along"]) > EPS and abs(c1["along"]) > EPS and l1 - h0 < SEAM_UM:
            d[id(c0)] -= gap / 2.0 / (1.0 + abs(c0["along"]) / c0["across"])
            d[id(c1)] += gap / 2.0 / (1.0 + abs(c1["along"]) / c1["across"])
    out = {}
    for c in cs:
        da = d[id(c)]
        sa = 1.0 if c["along"] > 0 else -1.0
        out[id(c)] = (da, -sa * c["sgn"] * da)
    return out


def rows(raw, hard, strip_h=None, shifts=None, hard_shift=0.0, hop_um=380.0, merge=True, prefix="phy_br",
         type_prefix="phy_bridge", only=None, base=None, stagger=0.0, stagger_in=None):
    """The bridge rows of every port between `hard` and a partner whose pin window no longer meets it.
    stagger = clear gap (um) opened at every seam between counter-flowing sheared ribbons (see seam_shifts), in the bridges
    named by stagger_in (None = all); 0 = the rows of the first release, bit for bit."""
    if not 0 < hop_um <= REACH:
        raise BridgeError(f"hop-um {hop_um:g} must be in (0, {REACH:g}]")
    parts = plan_parts(raw)
    if hard not in parts:
        raise BridgeError(f"no partition {hard}")
    moves = {k: tuple(v) for k, v in (shifts or {}).items()}
    if hard_shift:
        moves[hard] = (hard_shift, 0.0)
    lanes = lane_of(raw)
    cand = []
    for port in raw["ports"]:
        a, b = port["src"], port["dst"]
        if hard not in (a["part"], b["part"]) or "@die" in (a["part"], b["part"]):
            continue
        partner = b["part"] if a["part"] == hard else a["part"]
        if only and partner not in only:
            continue
        down = b["part"] == hard                                    # partner -> hard
        mv = dict(moves)
        if strip_h is not None and partner not in moves and port["face"] in "NS":
            mv[partner] = (0.0, 0.0)
        e_src = end_window(raw, parts, a["part"], a["bus"], mv)
        e_dst = end_window(raw, parts, b["part"], b["bus"], mv)
        if strip_h is not None and port["face"] in "NS":            # base plan: the partner side moves across by strip_h
            pe = e_src if down else e_dst
            he = e_dst if down else e_src
            if abs(pe["at"] - he["at"]) < EPS:
                pe["at"] += strip_h if he["face"] == "N" else -strip_h
        if e_src["face"] != OPP[e_dst["face"]]:
            raise BridgeError(f"port {port['id']}: faces {e_src['face']} / {e_dst['face']} do not oppose")
        if abs((e_src["hi"] - e_src["lo"]) - (e_dst["hi"] - e_dst["lo"])) > 1e-3:
            raise BridgeError(f"port {port['id']}: the two pin windows differ in length")
        if e_src["order"] != e_dst["order"]:
            raise BridgeError(f"port {port['id']}: bit order differs between the two ends")
        vertical = e_src["face"] in "NS"
        sgn = (1.0 if e_src["face"] in "NE" else -1.0)              # the source's face points across the gap
        across = (e_dst["at"] - e_src["at"]) * sgn
        along = e_dst["lo"] - e_src["lo"]
        if across < -EPS:
            raise BridgeError(f"port {port['id']}: the partitions overlap across the face by {-across:.3f} um")
        if across < EPS and abs(along) < EPS:
            continue                                                # still abutted: no bridge
        if across < EPS:
            raise BridgeError(f"port {port['id']}: windows shifted by {along:.3f} um along an abutted face: no room for "
                              "a bridge (open a strip)")
        cand.append(dict(port=port, lane=lanes.get(port["id"]), partner=partner, down=down, src=e_src, dst=e_dst,
                         vertical=vertical, sgn=sgn, across=across, along=along, path=abs(along) + across))
    if not cand:
        return dict(schema=SCHEMA, hard=hard, bridges=[], partition_types={}, partitions=[], ports_replace={},
                    lanes_patch={}, latency_delta={}, base_plan=base, args=dict(hop_um=hop_um))
    # contract rule 1: one depth per partner and direction
    depth = {}
    for c in cand:
        key = (c["partner"], c["down"])
        depth[key] = max(depth.get(key, 1), max(1, math.ceil(c["path"] / hop_um - 1e-9)))
    for c in cand:
        c["stations"] = depth[(c["partner"], c["down"])]
    # group: per partner, then merge the groups whose spans along the face overlap (same gap only)
    groups = {}
    for c in cand:
        gap = (c["vertical"], r3(min(c["src"]["at"], c["dst"]["at"])), r3(max(c["src"]["at"], c["dst"]["at"])))
        g = groups.setdefault((gap, c["partner"]), dict(gap=gap, partners=[c["partner"]], ports=[]))
        g["ports"].append(c)
    def span(g):
        return (min(min(c["src"]["lo"], c["dst"]["lo"]) for c in g["ports"]),
                max(max(c["src"]["hi"], c["dst"]["hi"]) for c in g["ports"]))
    gl = sorted(groups.values(), key=lambda g: (g["gap"], span(g)))
    merged = []
    for g in gl:
        lo, hi = snap(span(g)[0], GRID), snap(span(g)[1], GRID, up=True)
        if merged and merged[-1]["gap"] == g["gap"] and lo < merged[-1]["hi"] - EPS:
            if not merge:
                raise BridgeError(f"bridges of {merged[-1]['partners']} and {g['partners']} overlap along the face "
                                  f"({lo:.2f} < {merged[-1]['hi']:.2f}); merge them (default) or change the shifts")
            merged[-1]["partners"] += g["partners"]
            merged[-1]["ports"] += g["ports"]
            merged[-1]["hi"] = max(merged[-1]["hi"], hi)
        else:
            merged.append(dict(gap=g["gap"], partners=list(g["partners"]), ports=list(g["ports"]), lo=lo, hi=hi))
    out = dict(schema=SCHEMA, hard=hard, base_plan=base,
               args=dict(strip_h=strip_h, shifts={k: list(v) for k, v in (shifts or {}).items()},
                         hard_shift=hard_shift, hop_um=hop_um, merge=merge,
                         **(dict(stagger_um=stagger, stagger_in=sorted(stagger_in) if stagger_in else None)
                            if stagger else {})),
               bridges=[], partition_types={}, partitions=[], ports_replace={}, lanes_patch={}, latency_delta={})
    lane_ports = {ln["id"]: list(ln["ports"]) for ln in raw.get("lanes", [])}
    used_names = set(parts) | set(raw["partition_types"])
    for bi, g in enumerate(merged):
        vertical, c_lo, c_hi = g["gap"]
        tag = _tag(g["partners"])
        pname, tname = f"{prefix}_{tag}", f"{type_prefix}__{tag}"
        if pname in used_names or tname in used_names:
            raise BridgeError(f"name {pname} / {tname} is taken in the plan")
        if abs(snap(c_lo, GRID) - c_lo) > 1e-3 or abs(snap(c_hi, GRID) - c_hi) > 1e-3:
            raise BridgeError(f"bridge {pname}: the gap faces {c_lo} / {c_hi} are off the {GRID} um die lattice")
        origin = (g["lo"], c_lo) if vertical else (c_lo, g["lo"])
        outline = (g["hi"] - g["lo"], c_hi - c_lo) if vertical else (c_hi - c_lo, g["hi"] - g["lo"])
        slots, brow = [], []
        stag = seam_shifts(g["ports"], c_lo, c_hi, stagger) if stagger and (not stagger_in or pname in stagger_in) \
            else {}
        for si, c in enumerate(sorted(g["ports"], key=lambda c: (c["src"]["lo"] if c["down"] else c["dst"]["lo"],
                                                               c["port"]["id"]))):
            port, s, d = c["port"], c["src"], c["dst"]
            name = f"ft{si}"
            k = c["stations"]
            off = g["lo"]
            regs, sites, worst = bit_sites(port["width"], s["lo"], s["hi"], s["order"], c["along"], c["across"], k,
                                           s["at"], c["sgn"], vertical, origin, outline,
                                           stag.get(id(c), (0.0, 0.0)))
            in_face, out_face = OPP[s["face"]], OPP[d["face"]]       # the bridge's faces (R0) meet the ends' faces
            slot = dict(name=name, in_face=in_face, out_face=out_face, width=port["width"], stations=k,
                        in_window_um=[r3(s["lo"] - off), r3(s["hi"] - off)],
                        out_window_um=[r3(d["lo"] - off), r3(d["hi"] - off)],
                        layers=list(port["layers"]), order=s["order"], regs_um=regs,
                        note=f"PHY-BRIDGE {port['id']}: {port['src']['part']}.{port['src']['bus']} -> "
                             f"{port['dst']['part']}.{port['dst']['bus']}, {c['along']:+.1f} um along + "
                             f"{c['across']:.1f} um across = {c['path']:.1f} um in {k} hop(s), pure pipeline")
            if sites:
                slot["bit_sites_um"] = sites
                slot["bit_site_cell_um"] = list(CELL)
            slots.append(slot)
            # ports: the existing id stays on the partner side (its sidecars are keyed by it), the hard side is new
            new_id = port["id"] + "_br"
            base_row = {k2: v for k2, v in port.items() if k2 not in ("src", "dst", "window_um", "order")}
            if c["down"]:
                p_partner = dict(base_row, src=dict(port["src"]), dst=dict(part=pname, bus=name + "_i"),
                                 window_um=[r3(s["lo"]), r3(s["hi"])], order=s["order"])
                p_hard = dict(base_row, id=new_id, src=dict(part=pname, bus=name + "_o"), dst=dict(port["dst"]),
                              window_um=[r3(d["lo"]), r3(d["hi"])], order=d["order"])
                seq = [port["id"], new_id]
            else:
                p_hard = dict(base_row, id=new_id, src=dict(port["src"]), dst=dict(part=pname, bus=name + "_i"),
                              window_um=[r3(s["lo"]), r3(s["hi"])], order=s["order"])
                p_partner = dict(base_row, src=dict(part=pname, bus=name + "_o"), dst=dict(port["dst"]),
                                 window_um=[r3(d["lo"]), r3(d["hi"])], order=d["order"])
                seq = [new_id, port["id"]]
            out["ports_replace"][port["id"]] = [p_partner, p_hard] if c["down"] else [p_hard, p_partner]
            lid = c["lane"]
            if lid is not None:
                lp = lane_ports[lid]
                i = lp.index(port["id"])
                lp[i:i + 1] = seq
                out["lanes_patch"][lid] = lp
                out["latency_delta"][lid] = out["latency_delta"].get(lid, 0) + k
            brow.append(dict(slot=name, port=port["id"], port_hard=new_id, lane=lid, partner=c["partner"],
                             dir="down" if c["down"] else "up", width=port["width"], stations=k,
                             along_um=r3(c["along"]), across_um=r3(c["across"]), path_um=r3(c["path"]),
                             hop_um=r3(c["path"] / k), worst_bit_hop_um=r3(worst),
                             in_die_um=[r3(s["lo"]), r3(s["hi"])], out_die_um=[r3(d["lo"]), r3(d["hi"])],
                             **(dict(stagger_um=[r3(v) for v in stag[id(c)]]) if any(stag.get(id(c), ())) else {})))
        bits = sum(s["width"] + 1 for s in slots)
        flops = sum((s["width"] + 1) * s["stations"] for s in slots)
        area = outline[0] * outline[1]
        t = dict(module=f"s81p_{tname}" if raw.get("die", {}).get("name", "s81").startswith("s81") else f"dp_{tname}",
                 outline_um=[r3(outline[0]), r3(outline[1])], hard=False, contents=[], buses=[], ft_slots=slots,
                 clock=dict(tap_um=[r3(outline[0] / 2), r3(outline[1] / 2)], layer="M9"),
                 reset=dict(sync_stages=2),
                 note=f"PHY-BRIDGE register bridge {hard} <-> {', '.join(g['partners'])}: {len(slots)} ft slot(s), "
                      f"{bits} bits, {flops} station flops, no logic; DO_NOT_COUNT until its own sign-off")
        out["partition_types"][tname] = t
        out["partitions"].append(dict(name=pname, type=tname, origin_um=[r3(origin[0]), r3(origin[1])], orient="R0"))
        out["bridges"].append(dict(part=pname, type=tname, partners=g["partners"], origin_um=[r3(origin[0]), r3(origin[1])],
                                   outline_um=[r3(outline[0]), r3(outline[1])], slots=brow, bits=bits, flops=flops,
                                   area_um2=r3(area), recipe=recipe(outline, slots, brow, vertical),
                                   **(dict(seam_gaps_um=[list(x) for x in seam_gaps(t) if x[2] < 100.0])
                                      if any("stagger_um" in b for b in brow) else {})))
    out["reset_min_cycles"] = 0
    return out


def _tag(partners):
    """svc_2 -> 2; [svc_8, svc_10, svc_12] -> 8_12; eng -> eng"""
    def short(p):
        tail = p.rsplit("_", 1)[-1]
        return tail if tail.isdigit() else p
    s = [short(p) for p in partners]
    return s[0] if len(s) == 1 else f"{s[0]}_{s[-1]}"


# --------------------------------------------------------------------------------------------------------- recipe
# ASAP7 signal tracks per um, by direction (schema.ASAP7_LAYERS + STACK13_SIGNAL_EXC); M2 / M3 are left to the cells.
TRACKS = dict(H=dict(M4=1 / 0.048, M6=1 / 0.064, M8=1 / 0.080, M10=1 / 0.124),
              V=dict(M5=1 / 0.048, M7=1 / 0.064, M9=1 / 0.080, M11=1 / 0.124))
DFF_UM2 = 0.29160         # DFFHQNx1_ASAP7_75t_R: 20 sites x 0.054 x 0.27
USABLE = 0.6              # share of a layer's tracks a long bus can take (PG straps, pin access, vias): ESTIMATE
TAP_PITCH = 400.0         # schema DEFAULT_BUDGETS.tap_pitch_um
TAP_SINKS = 1500          # clock.tap_max_sinks of the S81 types


def recipe(outline, slots, brow, vertical):
    """Kit recipe numbers of one bridge.  Every figure is an ESTIMATE from the rows (no placement behind it)."""
    w, h = outline
    area = w * h
    flops = sum((s["width"] + 1) * s["stations"] for s in slots)
    L, A = (w, h) if vertical else (h, w)                        # along the face, across the gap
    # wires that cross a cut PERPENDICULAR to the face direction: bits per um of the across span, per slot
    dens = []
    for s, b in zip(slots, brow):
        win = s["in_window_um"][1] - s["in_window_um"][0]
        pin_d = (s["width"] + 1) / win                           # pins per um of face
        dens.append(pin_d * abs(b["along_um"]) / max(b["across_um"], 1e-9))
    # adjacent ports of one partner run side by side in the same band of the across span, so their demand adds
    by_partner, span = {}, {}
    for b, d in zip(brow, dens):
        hw = b["in_die_um"] if b["dir"] == "up" else b["out_die_um"]     # the window on the hard partition's face
        by_partner[b["partner"]] = by_partner.get(b["partner"], 0.0) + d * (hw[1] - hw[0])
        lo, hi = span.get(b["partner"], (1e18, -1e18))
        span[b["partner"]] = (min(lo, hw[0]), max(hi, hw[1]))
    peak = max((by_partner[p] / max(span[p][1] - span[p][0], 1e-9) for p in by_partner), default=0.0)
    lay_along = TRACKS["H" if vertical else "V"]
    cap7 = sum(v for k, v in lay_along.items() if int(k[1:]) <= 7) * USABLE
    cap11 = sum(lay_along.values()) * USABLE
    taps_grid = math.ceil(w / TAP_PITCH) * math.ceil(h / TAP_PITCH)
    taps = max(taps_grid, math.ceil(flops / TAP_SINKS))
    hop = max((b["worst_bit_hop_um"] for b in brow), default=0.0)
    extra = {}
    if any("stagger_um" in b for b in brow):
        # a staggered bridge: the densest single hop (the end hop that gives the stagger back) and the ribbons' clearance
        dense = 0.0
        for s, b in zip(slots, brow):
            win = s["in_window_um"][1] - s["in_window_um"][0]
            pts = [s["regs_um"][0]] + [list(p) for p in s["regs_um"][1:]]
            end = [s["out_window_um"][0] + (s["out_window_um"][1] - s["out_window_um"][0]) / 2.0,
                   0.0 if s["out_face"] == "S" else h]
            pts = pts + [end]
            for p, q in zip(pts, pts[1:]):
                dy, dx = (abs(q[1] - p[1]), abs(q[0] - p[0])) if vertical else (abs(q[0] - p[0]), abs(q[1] - p[1]))
                dense = max(dense, (s["width"] + 1) / win * dx / max(dy, 1e-9))
        extra = dict(dense_hop_wires_per_um=round(dense, 2), congestion_est_dense_hop_m4_m7=round(dense / cap7, 3),
                     stagger_um=sorted({tuple(b["stagger_um"]) for b in brow if "stagger_um" in b}))
    return dict(extra, outline_um=[r3(w), r3(h)], area_mm2=round(area / 1e6, 4), station_flops=flops,
                cells_est=int(flops * 1.25), cells_note="flops + 25 % clock / hold / reset buffers (ESTIMATE)",
                density_est=round(flops * 1.25 * DFF_UM2 / area, 5),
                along_demand_wires_per_um=round(peak, 2),
                along_capacity_m4_m7_per_um=round(cap7, 2), along_capacity_to_m11_per_um=round(cap11, 2),
                congestion_est_m4_m7=round(peak / cap7, 3), congestion_est_to_m11=round(peak / cap11, 3),
                clock_taps=taps, clock_tap_pitch_um=TAP_PITCH, clock_tap_note=f"R4 grid {math.ceil(w / TAP_PITCH)} x "
                f"{math.ceil(h / TAP_PITCH)}, at most {TAP_SINKS} sinks a tap", worst_bit_hop_um=r3(hop),
                reach_um=REACH, basis="ESTIMATE from the rows; the trial kit measures placement and global route")


# -------------------------------------------------------------------------------------------------------- contract
def check(rows_, proven_depth=31, base_latency=None):
    """Contract violations of a rows file: [str].  base_latency = {lane: cycles before the bridge} (plan latency.lanes)."""
    errs = []
    if rows_.get("schema") != SCHEMA:
        return [f"schema {rows_.get('schema')!r} is not {SCHEMA}"]
    deepest = 0
    for br in rows_["bridges"]:
        t = rows_["partition_types"][br["type"]]
        if t.get("contents") or t.get("buses") or t.get("hard"):
            errs.append(f"{br['type']}: rule 2: a bridge has no contents, no buses and is not hard")
        W, H = t["outline_um"]
        depth = {}
        for s, b in zip(t["ft_slots"], br["slots"]):
            extra = set(s) - {"name", "in_face", "out_face", "width", "stations", "in_window_um", "out_window_um",
                              "layers", "order", "regs_um", "bit_sites_um", "bit_site_cell_um", "note"}
            if extra:
                errs.append(f"{br['type']}.{s['name']}: rule 2: keys {sorted(extra)} are not part of a pure pipeline slot")
            depth.setdefault((b["partner"], b["dir"]), set()).add(s["stations"])
            if s["stations"] != b["stations"] or len(s["regs_um"]) != s["stations"]:
                errs.append(f"{br['type']}.{s['name']}: stations {s['stations']} / row {b['stations']} / regs_um "
                            f"{len(s['regs_um'])} disagree")
            if len(s.get("bit_sites_um", [])) not in (0, s["stations"] - 1):
                errs.append(f"{br['type']}.{s['name']}: bit_sites_um has {len(s['bit_sites_um'])} stages, needs "
                            f"{s['stations'] - 1}")
            for st in s.get("bit_sites_um", []):
                if len(st) != s["width"] + 1:
                    errs.append(f"{br['type']}.{s['name']}: a bit_sites_um stage has {len(st)} sites, needs "
                                f"{s['width'] + 1} (payload + epoch)")
                    break
                if len({tuple(p) for p in st}) != len(st):
                    errs.append(f"{br['type']}.{s['name']}: two bits share one site")
                    break
                if any(not (-EPS <= x <= W - CELL[0] + EPS and -EPS <= y <= H - CELL[1] + EPS) for x, y in st):
                    errs.append(f"{br['type']}.{s['name']}: a bit site lies outside the outline")
                    break
            hop = _worst_hop(s, W, H)
            if hop > REACH + EPS:
                errs.append(f"{br['type']}.{s['name']}: rule 3: worst per-bit hop {hop:.1f} um > {REACH:g} um")
            if s["in_face"] != OPP[s["out_face"]]:
                errs.append(f"{br['type']}.{s['name']}: faces {s['in_face']} -> {s['out_face']} do not cross the bridge")
            lim = W if s["in_face"] in "NS" else H
            for wk in ("in_window_um", "out_window_um"):
                lo, hi = s[wk]
                if lo < -EPS or hi > lim + EPS or hi <= lo:
                    errs.append(f"{br['type']}.{s['name']}: rule 4: {wk} {s[wk]} is outside the face [0, {lim:g}]")
            if abs((s["in_window_um"][1] - s["in_window_um"][0]) - (s["out_window_um"][1] - s["out_window_um"][0])) > 2e-3:
                errs.append(f"{br['type']}.{s['name']}: rule 4: in and out windows differ in length")
            if b.get("lane") is not None and base_latency is not None:
                d = int(base_latency.get(b["lane"], {}).get("cycles", 0)) + rows_["latency_delta"].get(b["lane"], 0)
                deepest = max(deepest, d)
                if d > proven_depth:
                    errs.append(f"lane {b['lane']}: rule 5: {d} cycles with the bridge > the proven depth {proven_depth}")
        stg = (rows_.get("args") or {}).get("stagger_um") or 0.0
        sin = (rows_.get("args") or {}).get("stagger_in")
        if stg and (not sin or br["part"] in sin):
            sheared = {b["slot"] for b in br["slots"] if abs(b["along_um"]) > EPS}
            moved = {b["slot"] for b in br["slots"] if "stagger_um" in b}
            for a_, b_, gap in seam_gaps(t):
                if a_ in sheared and b_ in sheared and (gap < SEAM_UM or (gap < 0.9 * stg and {a_, b_} & moved)):
                    errs.append(f"{br['type']}: rule 7: slots {a_} and {b_} flow in opposite directions and their sheared "
                                f"ribbons are {gap:.1f} um apart (seam; the stagger {stg:g} um must open it)")
        for (partner, dr), ks in sorted(depth.items()):
            if len(ks) > 1:
                errs.append(f"{br['type']}: rule 1: {partner} {dr} ports have unequal depths {sorted(ks)}")
        # two slots must not claim the same site
        seen = {}
        for s in t["ft_slots"]:
            for st in s.get("bit_sites_um", []):
                for p in st:
                    q = seen.setdefault(tuple(p), s["name"])
                    if q != s["name"]:
                        errs.append(f"{br['type']}: slots {q} and {s['name']} share the site {p}")
                        break
    rows_["reset_min_cycles"] = deepest + 1 if deepest else rows_.get("reset_min_cycles", 0)
    return errs


def _pin_xy(s, which, i, W, H):
    """Centre of pin i of a slot end in the type frame (even spread over the window; the epoch is pin `width`)."""
    face = s["in_face"] if which == "in" else s["out_face"]
    lo, hi = s["in_window_um" if which == "in" else "out_window_um"]
    n = s["width"] + 1
    pitch = (hi - lo) / n
    a = lo + (i + 0.5) * pitch if s.get("order", "lsb_low") == "lsb_low" else hi - (i + 0.5) * pitch
    if face in "NS":
        return a, (H if face == "N" else 0.0)
    return (W if face == "E" else 0.0), a


def _worst_hop(s, W, H):
    n = s["width"] + 1
    stages = s.get("bit_sites_um")
    if not stages:                                                # station points only: judged at the points
        pts = [list(_pin_xy(s, "in", n // 2, W, H))] + [list(p) for p in s["regs_um"][1:]] + \
              [list(_pin_xy(s, "out", n // 2, W, H))]
        return max(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(pts, pts[1:]))
    worst = 0.0
    for i in (list(range(0, n, max(1, n // 64))) + [n - 1]):
        pts = [_pin_xy(s, "in", i, W, H)] + [(st[i][0] + CELL[0] / 2, st[i][1] + CELL[1] / 2) for st in stages] + \
              [_pin_xy(s, "out", i, W, H)]
        worst = max(worst, max(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(pts, pts[1:])))
    return worst


# ----------------------------------------------------------------------------------------------------- apply / mini
def apply(raw, rows_):
    """The plan with the bridges: new types and partitions, every bridged port split in two, lanes re-listed."""
    names = {p["name"] for p in raw["partitions"]}
    for tn, t in rows_["partition_types"].items():
        if tn in raw["partition_types"]:
            raise BridgeError(f"type {tn} is already in the plan")
        raw["partition_types"][tn] = t
    for p in rows_["partitions"]:
        if p["name"] in names:
            raise BridgeError(f"partition {p['name']} is already in the plan")
        raw["partitions"].append(p)
    have = {p["id"] for p in raw["ports"]}
    missing = set(rows_["ports_replace"]) - have
    if missing:
        raise BridgeError(f"ports {sorted(missing)} are not in the plan")
    ports = []
    for p in raw["ports"]:
        rep = rows_["ports_replace"].get(p["id"])
        if rep is None:
            ports.append(p)
            continue
        for q in rep:
            if q["id"] != p["id"] and q["id"] in have:
                raise BridgeError(f"port id {q['id']} is already in the plan")
        ports += rep
    raw["ports"] = ports
    for ln in raw.get("lanes", []):
        if ln["id"] in rows_["lanes_patch"]:
            ln["ports"] = list(rows_["lanes_patch"][ln["id"]])
    for ch in raw.get("die", {}).get("channels", []) or []:      # a channel that listed a bridged port lists both halves
        if "ports" in ch:
            ch["ports"] = [q["id"] for pid in ch["ports"] for q in rows_["ports_replace"].get(pid, [dict(id=pid)])]
    return raw


def mini(rows_, bridge, period_ps=833):
    """A stand-alone plan of one bridge type: the partition alone on a die of its own outline, each slot end a die port.
    It is what `gen.py rtl` / `gen.py phys` need to write the bridge's RTL and its kit without the 290 MB die plan.
    The die ports carry the epoch pin (epoch: true) as the real partition-to-partition ports do, so the module, its pin
    count and its epoch chain are those of the bridge in the die."""
    br = next((b for b in rows_["bridges"] if bridge in (b["part"], b["type"])), None)
    if br is None:
        raise BridgeError(f"no bridge {bridge} in the rows ({[b['part'] for b in rows_['bridges']]})")
    t = json.loads(json.dumps(rows_["partition_types"][br["type"]]))
    W, H = t["outline_um"]
    ports, lanes = [], []
    for s in t["ft_slots"]:
        n = s["name"]
        ports.append(dict(id=f"{n}_in", src=dict(part="@die", bus=f"{n}_in"), dst=dict(part="br", bus=f"{n}_i"),
                          width=s["width"], face=s["in_face"], layers=s["layers"], window_um=s["in_window_um"],
                          order=s["order"], kind="data", epoch=True))
        ports.append(dict(id=f"{n}_out", src=dict(part="br", bus=f"{n}_o"), dst=dict(part="@die", bus=f"{n}_out"),
                          width=s["width"], face=s["out_face"], layers=s["layers"], window_um=s["out_window_um"],
                          order=s["order"], kind="data", epoch=True))
        lanes.append(dict(id=n, ports=[f"{n}_in", f"{n}_out"]))
    return dict(
        schema="opentallas.die_plan.v1",
        note=f"PHY-BRIDGE stand-alone plan of {br['type']} ({br['part']}); DO_NOT_COUNT trial vehicle",
        die=dict(name="phybr", label=f"PHY bridge {br['type']}", tech="asap7", outline_um=[W, H], period_ps=period_ps,
                 reach_um=REACH, rep_um=450.0, grid_um=GRID,
                 layer_budget=dict(partition_signal_max="M7", die_layers=["M8", "M9"],
                                   die_use=["clock_spine", "reset", "pg"], cut_avail={"M8": 0.0, "M9": 0.0})),
        partition_types={br["type"]: t},
        partitions=[dict(name="br", type=br["type"], origin_um=[0.0, 0.0], orient="R0")],
        ports=ports, lanes=lanes,
        clock=dict(source=dict(part="@die", bus="clk"), insertion_ps=250, insertion_tol_ps=40, neighbour_skew_ps=80,
                   face_xing="budgeted", spine=dict(layers=["M8", "M9"], root_um=[r3(W / 2), r3(H / 2)],
                                                    topology="htree")),
        reset=dict(source=dict(part="@die", bus="rst_n"), sync_stages=2, data_reset=False, epoch_bit=True,
                   release="counted"))


# ---------------------------------------------------------------------------------------------------------- bench
W_DN, W_UP = 342, 280       # one pseudo-channel of the K face: dn {kr_rdy, k_v, k_we, addr 30, len 4, tag 17, wdata 256,
#                             wstrb 32}, up {k_rdy, wr_done, kr_v, tag 17, beat 4, data 256} (tb_phy_bridge.sv)
MUTANTS = ("drop", "swap", "stuck", "hold", "epoch", "cross")
_ST = (r"(?P<cell>ot_dp_ste?) #\(\.W\((?P<w>\d+)\)\) u_ft_{slot}_s{j} \(\.clk\(clk\), \.rst_n\((?P<r>[^)]+)\), "
       r"\.d\((?P<d>[^)]+)\), \.ea\((?P<ea>[^)]+)\), \.q\((?P<q>[^)]+)\), \.eq\((?P<eq>[^)]+)\)\);")
HOLD_CELL = """
// PHY-BRIDGE bench mutant cell: a station whose data register loads only while bit B of its input is 1 (a 'valid-gated'
// station).  It is the planted fault of control `hold`; never part of a generated bridge.
module pbr_mut_hold #(parameter integer W = 1, parameter integer B = 0) (
    input  wire         clk,
    input  wire         rst_n,
    input  wire [W-1:0] d,
    input  wire         ea,
    output reg  [W-1:0] q,
    output reg          eq
);
    always @(posedge clk) if (d[B]) q <= d;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) eq <= 1'b0; else eq <= ea;
endmodule
"""


def _station(text, slot, j):
    import re
    m = re.search(_ST.format(slot=re.escape(slot), j=j), text)
    if not m:
        raise BridgeError(f"station u_ft_{slot}_s{j} not found in the generated module")
    return m


def _line(m, **kw):
    g = dict(m.groupdict(), **kw)
    return (f"{g['cell']} #(.W({g['w']}){g.get('extra', '')}) u_ft_{g['name']} (.clk(clk), .rst_n({g['r']}), .d({g['d']}), "
            f".ea({g['ea']}), .q({g['q']}), .eq({g['eq']}));")


def mutate(text, kind, slot, bit=1, slot2=None):
    """One planted fault in a generated bridge module (bench controls; each must turn the bench red).
    drop   station 1 of `slot` takes station 0's inputs (one register less: rule 1 / the lane depth)
    swap   payload bits `bit`, `bit`+1 crossed into station 1
    stuck  payload bit `bit` stuck at 0 into station 1
    hold   station 1 loads its data only while bit `bit` of its input is 1 (a valid-gated station: rule 2)
    epoch  station 1's epoch input tied to 1 (the reset epoch no longer travels with the data)
    cross  station 1 of `slot` and of `slot2` take each other's data (two ports crossed)"""
    m0, m1 = _station(text, slot, 0), _station(text, slot, 1)
    nm = f"{slot}_s1"
    w = int(m1["w"])
    if kind == "drop":
        new = _line(m1, name=nm, d=m0["d"], ea=m0["ea"])
    elif kind == "swap":
        if not 1 <= bit <= w - 3:
            raise BridgeError(f"swap bit {bit} outside 1 .. {w - 3}")
        d = m1["d"]
        new = _line(m1, name=nm, d=f"{{{d}[{w - 1}:{bit + 2}], {d}[{bit}], {d}[{bit + 1}], {d}[{bit - 1}:0]}}")
    elif kind == "stuck":
        new = _line(m1, name=nm, d=f"{m1['d']} & ~({w}'d1 << {bit})")
    elif kind == "hold":
        new = _line(m1, name=nm, cell="pbr_mut_hold", extra=f", .B({bit})")
    elif kind == "epoch":
        new = _line(m1, name=nm, ea="1'b1")
    elif kind == "cross":
        n1 = _station(text, slot2, 1)
        if n1["w"] != m1["w"]:
            raise BridgeError(f"cross: {slot} and {slot2} differ in width")
        text = text.replace(n1.group(0), _line(n1, name=f"{slot2}_s1", d=m1["d"]))
        new = _line(m1, name=nm, d=n1["d"])
    else:
        raise BridgeError(f"unknown mutant {kind}")
    out = text.replace(m1.group(0), new)
    if out == text:
        raise BridgeError(f"mutant {kind} changed nothing")
    return out + (HOLD_CELL if kind == "hold" else "")


def bench(rows_, bridge, out, partner=None):
    """Bench inputs of one bridge under OUT: its stand-alone plan (mini.json), the module as tools/die_plan/gen.py rtl
    writes it (good/), one directory per planted fault (mut_<name>/), a flat wrapper and the table include of
    rtl/test/phy_bridge/tb_phy_bridge.sv.  Returns the bench description (also OUT/bench.json)."""
    import re
    import subprocess
    out = Path(out)
    (out / "good").mkdir(parents=True, exist_ok=True)
    mp = mini(rows_, bridge)
    (out / "mini.json").write_text(json.dumps(mp, indent=1) + "\n")
    r = subprocess.run([sys.executable, str(HERE / "gen.py"), "rtl", str(out / "mini.json"), "--out", str(out / "good")],
                       capture_output=True, text=True)
    if r.returncode:
        raise BridgeError(f"gen.py rtl failed: {(r.stdout + r.stderr)[-800:]}")
    tn = next(iter(mp["partition_types"]))
    t = mp["partition_types"][tn]
    mod = t["module"]
    text = (out / "good" / f"{mod}.sv").read_text()
    br = next(b for b in rows_["bridges"] if b["type"] == tn)
    slots = t["ft_slots"]
    rowof = {b["slot"]: b for b in br["slots"]}
    # the partner whose down / up ports carry the real controller <-> PHY-controller traffic in the bench
    cands = [p for p in br["partners"] if (partner in (None, p))
             and any(rowof[s["name"]]["partner"] == p and rowof[s["name"]]["dir"] == "down" and s["width"] >= W_DN
                     and s["stations"] >= 2 for s in slots)
             and any(rowof[s["name"]]["partner"] == p and rowof[s["name"]]["dir"] == "up" and s["width"] >= W_UP
                     and s["stations"] >= 2 for s in slots)]
    if not cands:
        raise BridgeError(f"bridge {bridge}: no partner with a down port >= {W_DN} b and an up port >= {W_UP} b of >= 2 stations")
    pu = cands[0]
    idx = {s["name"]: i for i, s in enumerate(slots)}
    dn = next(s for s in slots if rowof[s["name"]]["partner"] == pu and rowof[s["name"]]["dir"] == "down" and s["width"] >= W_DN)
    up = next(s for s in slots if rowof[s["name"]]["partner"] == pu and rowof[s["name"]]["dir"] == "up" and s["width"] >= W_UP)
    other = next((s for s in slots if s["name"] != dn["name"] and s["width"] == dn["width"] and s["stations"] >= 2), None)
    off, o = [], 0
    for s in slots:
        off.append(o)
        o += s["width"] + 1
    taps = re.findall(r"input\s+wire\s+(clk_[A-Za-z0-9_]+)", text)
    arr = lambda v: "'{" + ", ".join(str(x) for x in v) + "}"
    cfg = [f"// GENERATED by tools/die_plan/phy_bridge.py bench: tables of bridge {br['part']} (type {tn}).  Do not edit.",
           f"localparam int PBR_NS = {len(slots)};", f"localparam int PBR_TOT = {o};",
           f"localparam int PBR_KMAX = {max(s['stations'] for s in slots)};",
           f"localparam int PBR_OFF [PBR_NS] = {arr(off)};",
           f"localparam int PBR_W [PBR_NS] = {arr([s['width'] for s in slots])};   // payload bits; the epoch is bit W",
           f"localparam int PBR_K [PBR_NS] = {arr([s['stations'] for s in slots])};   // stations = added cycles",
           f"localparam int PBR_DN = {idx[dn['name']]};   // {dn['name']}: {rowof[dn['name']]['port']}",
           f"localparam int PBR_UP = {idx[up['name']]};   // {up['name']}: {rowof[up['name']]['port']}", ""]
    (out / "phy_bridge_tb_cfg.svh").write_text("\n".join(cfg))
    flat = [f"// GENERATED by tools/die_plan/phy_bridge.py bench: {mod} with its slots on two flat vectors.  Do not edit.",
            "`default_nettype none",
            f"module phy_bridge_flat (input wire clk, input wire arst_n, input wire [{o - 1}:0] i, output wire [{o - 1}:0] o);",
            f"    {mod} u_br (", "        .clk(clk),"]
    flat += [f"        .{n}(clk)," for n in taps]
    flat.append("        .arst_n(arst_n),")
    conns = []
    for s, f0 in zip(slots, off):
        conns.append(f"        .{s['name']}_i(i[{f0 + s['width']}:{f0}])")
        conns.append(f"        .{s['name']}_o(o[{f0 + s['width']}:{f0}])")
    flat += [",\n".join(conns), "    );", "endmodule", "`default_nettype wire", ""]
    (out / "phy_bridge_flat.sv").write_text("\n".join(flat))
    plan = dict(drop=dict(slot=up["name"]), swap=dict(slot=dn["name"], bit=288), stuck=dict(slot=up["name"], bit=277),
                hold=dict(slot=dn["name"], bit=340), epoch=dict(slot=dn["name"]))
    if other is not None:
        plan["cross"] = dict(slot=dn["name"], slot2=other["name"])
    for k, kw in plan.items():
        d = out / f"mut_{k}"
        d.mkdir(exist_ok=True)
        (d / f"{mod}.sv").write_text(mutate(text, k, **kw))
    desc = dict(bridge=br["part"], type=tn, module=mod, partner=pu, down=dn["name"], up=up["name"],
                stations=dict(down=dn["stations"], up=up["stations"]), mutants=sorted(plan), slots=len(slots), bits=o,
                reset_min_cycles=rows_.get("reset_min_cycles", 0), module_sha12=sha12(out / "good" / f"{mod}.sv"))
    (out / "bench.json").write_text(json.dumps(desc, indent=1) + "\n")
    return desc


# ------------------------------------------------------------------------------------------------------------ cli
def _shifts(items):
    out = {}
    for it in items or []:
        for kv in it.split(","):
            if not kv:
                continue
            k, v = kv.split("=")
            xy = [float(x) for x in v.split(":")]
            out[k] = (xy[0], xy[1] if len(xy) > 1 else 0.0)
    return out


def tsv(rows_):
    h = ["bridge", "type", "origin_x", "origin_y", "w", "h", "slot", "port", "port_hard", "lane", "partner", "dir",
         "bits", "stations", "along_um", "across_um", "path_um", "worst_bit_hop_um", "in_lo", "in_hi", "out_lo", "out_hi"]
    out = ["\t".join(h)]
    for b in rows_["bridges"]:
        for s in b["slots"]:
            out.append("\t".join(str(x) for x in (
                b["part"], b["type"], *b["origin_um"], *b["outline_um"], s["slot"], s["port"], s["port_hard"], s["lane"],
                s["partner"], s["dir"], s["width"], s["stations"], s["along_um"], s["across_um"], s["path_um"],
                s["worst_bit_hop_um"], *s["in_die_um"], *s["out_die_um"])))
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("rows")
    a.add_argument("plan")
    a.add_argument("--hard", required=True)
    a.add_argument("--strip-h", type=float)
    a.add_argument("--shift", action="append", help="part=dx[:dy], comma separated; repeatable")
    a.add_argument("--hard-shift", type=float, default=0.0)
    a.add_argument("--hop-um", type=float, default=380.0)
    a.add_argument("--no-merge", action="store_true")
    a.add_argument("--only", help="comma separated partner partitions")
    a.add_argument("--stagger", type=float, default=0.0,
                   help="um of clear gap opened at every seam of counter-flowing sheared ribbons (0 = off)")
    a.add_argument("--stagger-in", help="comma separated bridge partitions the stagger applies to (default all)")
    a.add_argument("--prefix", default="phy_br")
    a.add_argument("--type-prefix", default="phy_bridge")
    a.add_argument("--out", required=True)
    a.add_argument("--tsv")
    a.add_argument("--proven-depth", type=int, default=31)
    a = sub.add_parser("check")
    a.add_argument("rows")
    a.add_argument("--plan", help="the base plan (lane depths for rule 5)")
    a.add_argument("--proven-depth", type=int, default=31)
    a = sub.add_parser("apply")
    a.add_argument("plan")
    a.add_argument("rows")
    a.add_argument("out")
    a = sub.add_parser("mini")
    a.add_argument("rows")
    a.add_argument("bridge")
    a.add_argument("--out", required=True)
    a = sub.add_parser("bench")
    a.add_argument("rows")
    a.add_argument("bridge")
    a.add_argument("--out", required=True)
    a.add_argument("--partner")
    g = ap.parse_args(argv)
    try:
        if g.cmd == "rows":
            raw = json.loads(Path(g.plan).read_text())
            r = rows(raw, g.hard, strip_h=g.strip_h, shifts=_shifts(g.shift), hard_shift=g.hard_shift, hop_um=g.hop_um,
                     merge=not g.no_merge, prefix=g.prefix, type_prefix=g.type_prefix,
                     only=set(g.only.split(",")) if g.only else None, stagger=g.stagger,
                     stagger_in=set(g.stagger_in.split(",")) if g.stagger_in else None,
                     base=dict(path=str(g.plan), sha12=sha12(g.plan)))
            errs = check(r, g.proven_depth, (raw.get("latency") or {}).get("lanes"))
            Path(g.out).write_text(json.dumps(r, separators=(",", ":")) + "\n")
            if g.tsv:
                Path(g.tsv).write_text(tsv(r))
            for b in r["bridges"]:
                rc = b["recipe"]
                print(f"BRIDGE {b['part']} type {b['type']} origin {b['origin_um']} outline {b['outline_um']} slots "
                      f"{len(b['slots'])} bits {b['bits']} flops {b['flops']} density {rc['density_est']} "
                      f"demand {rc['along_demand_wires_per_um']}/um cap {rc['along_capacity_m4_m7_per_um']}/"
                      f"{rc['along_capacity_to_m11_per_um']} taps {rc['clock_taps']} worst hop {rc['worst_bit_hop_um']}"
                      + (f" dense-hop {rc['dense_hop_wires_per_um']}/um ({rc['congestion_est_dense_hop_m4_m7']:.3f} of "
                         f"M4-M7) seams {b['seam_gaps_um']}" if "dense_hop_wires_per_um" in rc else ""))
                for s in b["slots"]:
                    print(f"  {s['slot']} {s['port']} {s['dir']} {s['width']} b along {s['along_um']:+.1f} across "
                          f"{s['across_um']:.1f} stations {s['stations']} hop {s['worst_bit_hop_um']:.1f}")
            for lid, d in sorted(r["latency_delta"].items()):
                b0 = ((raw.get("latency") or {}).get("lanes") or {}).get(lid, {}).get("cycles")
                print(f"LANE {lid} +{d}" + (f" ({b0} -> {b0 + d})" if b0 is not None else ""))
            print(f"RESET-MIN-CYCLES {r['reset_min_cycles']}")
            for e in errs:
                print("CONTRACT", e)
            print(f"WROTE {g.out} sha12 {sha12(g.out)} bridges {len(r['bridges'])} contract "
                  f"{'FAIL ' + str(len(errs)) if errs else 'PASS'}")
            return 1 if errs else 0
        if g.cmd == "check":
            r = json.loads(Path(g.rows).read_text())
            lat = (json.loads(Path(g.plan).read_text()).get("latency") or {}).get("lanes") if g.plan else None
            errs = check(r, g.proven_depth, lat)
            for e in errs:
                print("CONTRACT", e)
            print(f"PHY-BRIDGE-CONTRACT {'FAIL ' + str(len(errs)) if errs else 'PASS'} bridges {len(r['bridges'])}")
            return 1 if errs else 0
        if g.cmd == "apply":
            raw = json.loads(Path(g.plan).read_text())
            r = json.loads(Path(g.rows).read_text())
            base = r.get("base_plan") or {}
            if base.get("sha12") and base["sha12"] != sha12(g.plan):
                raise BridgeError(f"the rows were made on plan {base['sha12']}, this plan is {sha12(g.plan)}")
            Path(g.out).write_text(json.dumps(apply(raw, r), separators=(",", ":")) + "\n")
            print(f"WROTE {g.out} sha12 {sha12(g.out)}")
            return 0
        if g.cmd == "mini":
            r = json.loads(Path(g.rows).read_text())
            Path(g.out).write_text(json.dumps(mini(r, g.bridge), indent=1) + "\n")
            print(f"WROTE {g.out} sha12 {sha12(g.out)}")
            return 0
        if g.cmd == "bench":
            r = json.loads(Path(g.rows).read_text())
            d = bench(r, g.bridge, g.out, g.partner)
            print(f"WROTE {g.out} module {d['module']} sha12 {d['module_sha12']} partner {d['partner']} down {d['down']} "
                  f"up {d['up']} stations {d['stations']} mutants {','.join(d['mutants'])}")
            return 0
    except BridgeError as e:
        print(f"PHY-BRIDGE ERROR {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
