#!/usr/bin/env python3
"""die_pg_stack14: die power grid of a stitched die ODB on the "ASAP7 + 5 added layers" stack (tools/die_plan/stack14.py).

STACK-TOOLS 12-07.  Companion of die_pg_build.py (M8/M9 grid) for dies on stack14; opt-in, the old tool is unchanged.
  stripes   M14 horizontal, one net per row, centres y = 2.16 + 4.32 k (the block pad rows; VDD on even k), width PG14_W;
            M13 vertical, centres x = PG13_X0 + PG13_HALF k, width PG13_W, nets alternate (VDD first).
  vias      M13-M14 cut array at every same-net crossing.
  contacts  for every block M7 supply pin rectangle and every M14 stripe of its net whose pad row lies inside the block
            (4.411 um off the S / N edges): one via stack M7 -> M14 through the reserved pad (M8..M12, strap width x 0.20 um).
            Skipped and counted when an other-net M13 stripe is in the way, or when PG_BLOCK_METAL lists real block metal
            on M8..M12 under the pad.  A block's abstract OBS is NOT treated as metal (old views list reservations there):
            PG_BLOCK_METAL = JSON {master: {"M8": [[x0,y0,x1,y1] dbu master frame], ...}} read from the block's own routed
            database is the check; without it the stats say checked: false.
NOT done: IR / EM, PHY supply domains, die-level standard cells, die clock and reset (DIE-ASSEMBLY).  Defaults are assumed.
  slide     PG_BLOCKED = JSON {master: {"<M7 strap centre x, dbu, master frame>": [[y0, y1] dbu, master frame, ...]}}: the y ranges
            where the block DATABASE has metal on M8..M12 inside that strap's pad column.  A blocked pad slides along its strap
            inside the M14 stripe; if no free y is left there the contact is dropped and counted.
            Lists keyed by die PLAN TYPE names (QC, S81, KV) need PG_NAME_MAP = JSON {die master name: list key}; the stats name
            every block master that found no list (masters_without_list).  Remove wrong-outline records from the JSON first.
  thinning  PG_K = K keeps the first, every K-th and last contact of each pin rectangle (default 4; 1 = every pad row).
  PG_IN=die.odb PG_OUT=die_pg.odb PG_STATS=s.json [PG_K=4] [PG_BLOCKED=b.json] [PG_BLOCK_METAL=m.json] openroad -no_init -python -exit die_pg_stack14.py
Everything above build() is pure geometry in dbu, importable without odb (test_die_pg_stack14.py)."""
import bisect
import collections
import json
import os

DBU = 1000
SCHEMA = "opentallas.die_pg_stack14.v1"
NETS = ("VDD", "VSS")
ROW0, ROW = 2160, 4320                 # pad rows in the die frame (block origins are on the 4.32 um lattice)
EDGE = 4411                            # no contact closer than this to a block's S / N edge
PAD_W, PAD_H = 288, 200
M13_LAND = 720                         # square M13 landing where a stack is not under a same-net M13 stripe (min area)
M13_SP = 360
DEFAULTS = dict(w14=1080, w13=1800, half13=21600, x0_13=10800)


def m14_rows(die_h, w14=DEFAULTS["w14"]):
    """[(y centre, net)]"""
    out, k = [], 0
    while ROW0 + ROW * k + w14 // 2 <= die_h:
        out.append((ROW0 + ROW * k, NETS[k % 2]))
        k += 1
    return out


def m13_stripes(die_w, w13=DEFAULTS["w13"], half13=DEFAULTS["half13"], x0_13=DEFAULTS["x0_13"]):
    out, k = [], 0
    while x0_13 + half13 * k + w13 // 2 <= die_w:
        out.append((x0_13 + half13 * k, NETS[k % 2]))
        k += 1
    return out


def m13_clear(x, half, net, stripes, w13):
    """-> (blocked by an other-net stripe, already on a same-net stripe) for an M13 shape x +- half"""
    same = False
    xs = [s[0] for s in stripes]
    i = bisect.bisect_left(xs, x)
    for cx, n in stripes[max(0, i - 2):i + 2]:
        gap = abs(cx - x) - w13 // 2 - half
        if n != net and gap < M13_SP:
            return True, False
        if n == net:
            if abs(cx - x) + 180 <= w13 // 2:
                same = True
            elif gap < M13_SP and gap > 0:
                return True, False       # same net but a slot narrower than the spacing
    return False, same


SP = 40                                # spacing kept from listed block metal


def slide(y, blocked, reach):
    """pad centre nearest to y with [c - PAD_H/2, c + PAD_H/2] clear of every blocked (y0, y1) by SP, |c - y| <= reach; else None"""
    half = PAD_H // 2 + SP

    def free(c):
        return not any(a < c + half and b > c - half for a, b in blocked)
    cands = [y] + [a - half for a, _b in blocked] + [b + half for _a, b in blocked]
    ok = [c for c in cands if abs(c - y) <= reach and free(c)]
    return min(ok, key=lambda c: (abs(c - y), c)) if ok else None


def thin(items, k):
    return [v for i, v in enumerate(items) if i % k == 0 or i == len(items) - 1]


def contacts(pin, net, inst_y0, inst_y1, rows, stripes13, w13=DEFAULTS["w13"], metal=(), blocked_y=(), w14=DEFAULTS["w14"]):
    """one block M7 supply pin rect (die frame) -> ([(x, y, landing_needed)], {reason: count})"""
    x0, y0, x1, y1 = pin
    x = (x0 + x1) // 2
    got, why = [], collections.Counter()
    ys = [r[0] for r in rows]
    for y, n in rows[bisect.bisect_left(ys, y0 + PAD_H // 2):bisect.bisect_right(ys, y1 - PAD_H // 2)]:
        if n != net or y - inst_y0 < EDGE or inst_y1 - y < EDGE:
            continue
        if blocked_y:
            moved = slide(y, blocked_y, w14 // 2 - PAD_H // 2)
            if moved is None:
                why["no_free_y"] += 1
                continue
            why["slid"] += moved != y
            y = moved
        pad = (x - PAD_W // 2, y - PAD_H // 2, x + PAD_W // 2, y + PAD_H // 2)
        if any(a < pad[2] and c > pad[0] and b < pad[3] and d > pad[1] for a, b, c, d in metal):
            why["block_metal"] += 1
            continue
        in_way, on = m13_clear(x, M13_LAND // 2, net, stripes13, w13)
        if on:
            got.append((x, y, False))
        elif in_way:
            why["other_net_m13"] += 1
        else:
            got.append((x, y, True))
    return got, why


def place_rect(orient, ox, oy, w, h, r):
    a, b, c, d = r
    if orient in ("MY", "R180"):
        a, c = w - c, w - a
    if orient in ("MX", "R180"):
        b, d = h - d, h - b
    if orient not in ("R0", "MY", "MX", "R180"):
        raise ValueError("orientation %s not handled" % orient)
    return (ox + a, oy + b, ox + c, oy + d)


STACK_VIAS = ("VIA78", "VIA89", "VIAM9_M10", "VIAM10_M11", "VIAM11_M12")     # two each; VIAM12_M13 / VIAM13_M14 one
PAD_LAYERS = ("M8", "M9", "M10", "M11", "M12")


def blocked_of(master, blk, names):
    """the blocked-column record of a die master: by its own name, else through the name map; None = no list"""
    return blk.get(master, blk.get(names.get(master)))


def build(env=os.environ):
    import odb
    db = odb.dbDatabase.create()
    odb.read_db(db, env["PG_IN"])
    block = db.getChip().getBlock()
    tech = db.getTech()
    p = {k: int(env.get("PG_" + k.upper(), v)) for k, v in DEFAULTS.items()}
    die = block.getDieArea()
    W, H = die.xMax(), die.yMax()
    layer = {n: tech.findLayer(n) for n in PAD_LAYERS + ("M7", "M13", "M14")}
    vias = {n: tech.findVia(n) for n in STACK_VIAS + ("VIAM12_M13", "VIAM13_M14")}
    missing = [n for n, v in list(layer.items()) + list(vias.items()) if v is None]
    if missing:
        raise SystemExit("die_pg_stack14: database is not on the stack14 tech LEF, missing %s" % missing)
    rows, s13 = m14_rows(H, p["w14"]), m13_stripes(W, p["w13"], p["half13"], p["x0_13"])
    metal = json.load(open(env["PG_BLOCK_METAL"])) if env.get("PG_BLOCK_METAL") else {}
    blk = json.load(open(env["PG_BLOCKED"])) if env.get("PG_BLOCKED") else {}
    names = json.load(open(env["PG_NAME_MAP"])) if env.get("PG_NAME_MAP") else {}
    unlisted = set()
    K = max(1, int(env.get("PG_K", 4)))
    wires = {}
    for name in NETS:
        net = block.findNet(name) or odb.dbNet.create(block, name)
        net.setSpecial()
        net.setSigType("POWER" if name == "VDD" else "GROUND")
        wires[name] = odb.dbSWire.create(net, "ROUTED")

    def box(net, lay, a, b, c, d):
        odb.dbSBox_create(wires[net], layer[lay], a, b, c, d, "STRIPE")

    def via(net, v, x, y):
        odb.dbSBox_create(wires[net], vias[v], x, y, "STRIPE")
    pins = {}
    for name in NETS:                                   # one block terminal per supply, a FIRM shape on every M14 stripe
        net = block.findNet(name)
        bt = block.findBTerm(name) or odb.dbBTerm.create(net, name)
        bt.setSigType("POWER" if name == "VDD" else "GROUND")
        bt.setSpecial()
        pins[name] = odb.dbBPin.create(bt)
        pins[name].setPlacementStatus("FIRM")
    for y, n in rows:
        box(n, "M14", 0, y - p["w14"] // 2, W, y + p["w14"] // 2)
        odb.dbBox.create(pins[n], layer["M14"], 0, y - p["w14"] // 2, W, y + p["w14"] // 2)
    for x, n in s13:
        box(n, "M13", x - p["w13"] // 2, 0, x + p["w13"] // 2, H)
    n1314 = 0
    span = (p["w13"] // 2 - 200) // 700
    for y, n in rows:
        for x, m in s13:
            if n == m:
                for k in range(-span, span + 1):
                    via(n, "VIAM13_M14", x + 700 * k, y)
                    n1314 += 1
    log = lambda *a: print("DIE_PG_STACK14", *a, flush=True)
    log("stripes", len(rows), len(s13), "M13-M14 vias", n1314)
    stats = collections.Counter()
    for inst in block.getInsts():
        master = inst.getMaster()
        if not master.isBlock():
            continue
        loc = inst.getLocation()
        w, h = master.getWidth(), master.getHeight()
        orient = inst.getOrient()
        stats["instances"] += 1
        stats["instances_off_row_lattice"] += bool(loc[1] % ROW)
        bm = blocked_of(master.getName(), blk, names)
        stats["instances_with_blocked_list"] += bm is not None
        if blk and bm is None:
            unlisted.add(master.getName())
        bm = bm or {}
        m = metal.get(master.getName(), {})
        placed = [place_rect(orient, loc[0], loc[1], w, h, r) for lay in PAD_LAYERS for r in m.get(lay, ())]
        for mterm in master.getMTerms():
            name = mterm.getName()
            if name not in NETS:
                continue
            for mpin in mterm.getMPins():
                for g in mpin.getGeometry():
                    if g.getTechLayer() is None or g.getTechLayer().getName() != "M7":
                        continue
                    pin = place_rect(orient, loc[0], loc[1], w, h, (g.xMin(), g.yMin(), g.xMax(), g.yMax()))
                    near = [r for r in placed if r[0] < pin[2] + PAD_W and r[2] > pin[0] - PAD_W]
                    cx = (g.xMin() + g.xMax()) // 2
                    col = next((v for kx, v in bm.items() if abs(int(kx) - cx) <= 2), ())
                    col = [(loc[1] + h - b, loc[1] + h - a) if orient in ("MX", "R180") else (loc[1] + a, loc[1] + b) for a, b in col]
                    got, why = contacts(pin, name, loc[1], loc[1] + h, rows, s13, p["w13"], near, col, p["w14"])
                    stats.update(why)
                    stats["pin_rects"] += 1
                    stats["pin_rects_without_contact"] += not got
                    for x, y, land in thin(got, K):
                        for lay in PAD_LAYERS:
                            box(name, lay, x - PAD_W // 2, y - PAD_H // 2, x + PAD_W // 2, y + PAD_H // 2)
                        for v in STACK_VIAS:
                            via(name, v, x - 70, y)
                            via(name, v, x + 70, y)
                        via(name, "VIAM12_M13", x, y)
                        if land:
                            box(name, "M13", x - M13_LAND // 2, y - M13_LAND // 2, x + M13_LAND // 2, y + M13_LAND // 2)
                        via(name, "VIAM13_M14", x, y)
                        stats["stacks"] += 1
    odb.write_db(db, env["PG_OUT"])
    out = dict(schema=SCHEMA, params=p, m14_stripes=len(rows), m13_stripes=len(s13), vias_m13_m14=n1314,
               k=K, checked=bool(metal or blk), masters_without_list=sorted(unlisted), **stats)
    json.dump(out, open(env["PG_STATS"], "w"), indent=1)
    print("DIE_PG_STACK14", json.dumps(out))
    return out


if os.environ.get("PG_IN") and __name__ in ("__main__", "builtins"):
    build()
