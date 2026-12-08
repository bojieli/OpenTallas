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
            database is the check.  The run FAILS (exit 1, metal_proof.verdict FAIL, checked false) unless every block instance has
            a list and a contact; metal_proof.coverage states what was covered.  PG_ALLOW_UNLISTED=1 keeps exit 0 (still FAIL).
  domains   PG_PLAN = die plan JSON: each die.pg.domains row (power net such as VDDPHY, VSS common) gets local die metal inside
            its rect_um: every other core-VDD stripe (M14 rows k%4 == 0, M13 stripes j%4 == 0) becomes the domain net there, with a
            spacing gap to the core pieces, so both core VDD and the domain supply exist in the region and VSS is shared.  Block
            supply pins named after a domain net get stacks to it; one block terminal per domain net (fed by the region's bumps).
NOT done: IR / EM (including the halved core VDD density inside a domain), die-level standard cells, die clock and reset (DIE-ASSEMBLY).  Defaults are assumed.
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


M14_SP = 360                           # gap between a domain segment and the core segment of the same stripe


def plan_domains(plan):
    """die.pg.domains -> [(net, (x0, y0, x1, y1) dbu)]; the net of a domain is its one non-VSS supply"""
    out = []
    for d in ((plan.get("die") or {}).get("pg") or {}).get("domains") or []:
        nets = [n for n in d.get("nets", ()) if n != "VSS"]
        if len(nets) != 1:
            raise ValueError("pg domain %s: expected one power net beside VSS, got %s" % (d.get("name"), d.get("nets")))
        out.append((nets[0], tuple(int(round(v * DBU)) for v in d["rect_um"])))
    return out


def snap_domains(domains, die_w, die_h, mx=90000, my=20000):
    """a domain edge closer than mx / my to the die edge goes to the edge: a shorter core remnant would cross no core stripe"""
    return [(n, (0 if x0 < mx else x0, 0 if y0 < my else y0, die_w if die_w - x1 < mx else x1, die_h if die_h - y1 < my else y1))
            for n, (x0, y0, x1, y1) in domains]


def net_at(index, base, x, y, domains):
    """net of stripe `index` (core net `base`) at point (x, y): a domain takes every 4th stripe (index%4 == 0, a VDD one)"""
    if index % 4 == 0:
        for net, (x0, y0, x1, y1) in domains:
            if x0 <= x <= x1 and y0 <= y <= y1:
                return net
    return base


def stripe_pieces(index, base, centre, length, width, horizontal, domains):
    """[(a, b, net)] along one stripe: the core net, cut where a domain takes it, with M14_SP gaps at the domain ends"""
    if index % 4:
        return [(0, length, base)]
    spans = []
    for net, (x0, y0, x1, y1) in domains:
        lo, hi, a, b = (y0, y1, x0, x1) if horizontal else (x0, x1, y0, y1)
        if lo <= centre <= hi:
            spans.append((max(0, a), min(length, b), net))
    out, at = [], 0
    for a, b, net in sorted(spans):
        if a - M14_SP > at:
            out.append((at, a - M14_SP, base))
        out.append((max(a, at), b, net))
        at = b + M14_SP
    if at < length:
        out.append((at, length, base))
    return out


def m13_clear(x, half, net, stripes, w13, y=0, domains=()):
    """-> (blocked by an other-net stripe, already on a same-net stripe) for an M13 shape x +- half"""
    same = False
    xs = [s[0] for s in stripes]
    i = bisect.bisect_left(xs, x)
    for j in range(max(0, i - 2), min(len(stripes), i + 2)):
        cx, base = stripes[j]
        n = net_at(j, base, cx, y, domains) if domains else base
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


def contacts(pin, net, inst_y0, inst_y1, rows, stripes13, w13=DEFAULTS["w13"], metal=(), blocked_y=(), w14=DEFAULTS["w14"],
             domains=()):
    """one block M7 supply pin rect (die frame) -> ([(x, y, landing_needed)], {reason: count})"""
    x0, y0, x1, y1 = pin
    x = (x0 + x1) // 2
    got, why = [], collections.Counter()
    ys = [r[0] for r in rows]
    first = bisect.bisect_left(ys, y0 + PAD_H // 2)
    for k, (y, n) in enumerate(rows[first:bisect.bisect_right(ys, y1 - PAD_H // 2)], first):
        if domains:
            n = net_at(k, n, x, y, domains)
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
        in_way, on = m13_clear(x, M13_LAND // 2, net, stripes13, w13, y, domains)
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


def metal_proof(instances, listed, pin_rects, pin_rects_listed, unlisted, dead):
    """-> dict(verdict, reasons, coverage).  PASS only when EVERY block instance has a block-metal list (PG_BLOCKED or
    PG_BLOCK_METAL) and every block instance got at least one supply contact.  DIE-S81-KV R22 12-08: a run that listed 54 of
    809 instances used to say checked: true."""
    reasons = []
    if not instances:
        reasons.append("no block instance")
    if listed < instances:
        reasons.append("%d of %d block instances have no block-metal list (%d masters)" % (instances - listed, instances, len(unlisted)))
    if dead:
        reasons.append("%d block instances without any supply contact, e.g. %s" % (len(dead), sorted(dead)[:4]))
    return dict(verdict="FAIL" if reasons else "PASS", reasons=reasons,
                coverage=dict(instances=instances, instances_listed=listed, pin_rects=pin_rects, pin_rects_listed=pin_rects_listed,
                              masters_unlisted=len(unlisted), instances_without_contact=len(dead)))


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
    domains = plan_domains(json.load(open(env["PG_PLAN"]))) if env.get("PG_PLAN") else []
    domains = snap_domains(domains, W, H)
    dnets = sorted({n for n, _r in domains})
    allnets = NETS + tuple(dnets)
    wires = {}
    for name in allnets:
        net = block.findNet(name) or odb.dbNet.create(block, name)
        net.setSpecial()
        net.setSigType("GROUND" if name == "VSS" else "POWER")
        wires[name] = odb.dbSWire.create(net, "ROUTED")

    def box(net, lay, a, b, c, d):
        odb.dbSBox_create(wires[net], layer[lay], a, b, c, d, "STRIPE")

    def via(net, v, x, y):
        odb.dbSBox_create(wires[net], vias[v], x, y, "STRIPE")
    pins = {}
    for name in allnets:                                # one block terminal per supply, a FIRM shape on every M14 piece
        net = block.findNet(name)
        bt = block.findBTerm(name) or odb.dbBTerm.create(net, name)
        bt.setSigType("GROUND" if name == "VSS" else "POWER")
        bt.setSpecial()
        pins[name] = odb.dbBPin.create(bt)
        pins[name].setPlacementStatus("FIRM")
    for k, (y, n) in enumerate(rows):
        for a, b, m in stripe_pieces(k, n, y, W, p["w14"], True, domains):
            box(m, "M14", a, y - p["w14"] // 2, b, y + p["w14"] // 2)
            odb.dbBox.create(pins[m], layer["M14"], a, y - p["w14"] // 2, b, y + p["w14"] // 2)
    for j, (x, n) in enumerate(s13):
        for a, b, m in stripe_pieces(j, n, x, H, p["w13"], False, domains):
            box(m, "M13", x - p["w13"] // 2, a, x + p["w13"] // 2, b)
    n1314 = 0
    span = (p["w13"] // 2 - 200) // 700
    for kk, (y, base14) in enumerate(rows):
        for j, (x, base13) in enumerate(s13):
            n = net_at(kk, base14, x, y, domains)
            if n == net_at(j, base13, x, y, domains):
                for k in range(-span, span + 1):
                    via(n, "VIAM13_M14", x + 700 * k, y)
                    n1314 += 1
    log = lambda *a: print("DIE_PG_STACK14", *a, flush=True)
    log("stripes", len(rows), len(s13), "M13-M14 vias", n1314)
    stats = collections.Counter()
    dead = []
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
        listed = bm is not None or master.getName() in metal
        stats["instances_listed"] += listed
        if not listed:
            unlisted.add(master.getName())
        bm = bm or {}
        before, rects_before = stats["stacks"], stats["pin_rects"]
        m = metal.get(master.getName(), {})
        placed = [place_rect(orient, loc[0], loc[1], w, h, r) for lay in PAD_LAYERS for r in m.get(lay, ())]
        for mterm in master.getMTerms():
            name = mterm.getName()
            if name not in allnets:
                continue
            iterm = inst.findITerm(name)                 # the die net owns the block supply pin (S81 VDDPHY: PSM saw floating pads)
            if iterm is not None and iterm.getNet() is None:
                iterm.connect(block.findNet(name))
                stats["iterms_connected"] += 1
            for mpin in mterm.getMPins():
                for g in mpin.getGeometry():
                    if g.getTechLayer() is None or g.getTechLayer().getName() != "M7":
                        continue
                    pin = place_rect(orient, loc[0], loc[1], w, h, (g.xMin(), g.yMin(), g.xMax(), g.yMax()))
                    near = [r for r in placed if r[0] < pin[2] + PAD_W and r[2] > pin[0] - PAD_W]
                    cx = (g.xMin() + g.xMax()) // 2
                    col = next((v for kx, v in bm.items() if abs(int(kx) - cx) <= 2), ())
                    col = [(loc[1] + h - b, loc[1] + h - a) if orient in ("MX", "R180") else (loc[1] + a, loc[1] + b) for a, b in col]
                    got, why = contacts(pin, name, loc[1], loc[1] + h, rows, s13, p["w13"], near, col, p["w14"], domains)
                    if name in dnets:
                        stats["domain_pin_rects"] += 1
                        stats["domain_pin_rects_without_contact"] += not got
                        stats["domain_stacks"] += len(thin(got, K))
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
        if listed:
            stats["pin_rects_listed"] += stats["pin_rects"] - rects_before
        if stats["stacks"] == before:
            dead.append(inst.getName())
    odb.write_db(db, env["PG_OUT"])
    out = dict(schema=SCHEMA, params=p, m14_stripes=len(rows), m13_stripes=len(s13), vias_m13_m14=n1314,
               k=K, domains=len(domains), domain_nets=dnets, masters_without_list=sorted(unlisted), **stats)
    proof = metal_proof(stats["instances"], stats["instances_listed"], stats["pin_rects"], stats["pin_rects_listed"], unlisted, dead)
    out.update(checked=proof["verdict"] == "PASS", metal_proof=proof)
    json.dump(out, open(env["PG_STATS"], "w"), indent=1)
    print("DIE_PG_STACK14", json.dumps(out))
    print("DIE_PG_STACK14_PROOF", proof["verdict"], json.dumps(proof["coverage"]), "; ".join(proof["reasons"]), flush=True)
    if proof["verdict"] != "PASS" and env.get("PG_ALLOW_UNLISTED") != "1":
        raise SystemExit(1)                       # the grid is written for inspection, but the proof FAILED
    return out


if os.environ.get("PG_IN") and __name__ in ("__main__", "builtins"):
    build()
