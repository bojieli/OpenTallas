"""start_cell_proof.py -- PRIVATE proof that the REAL START stage cells route in a signed block's bays (HEAD-START-SOLVE).

On a COPY of a signed block database: pick one stage site from a bay map, remove the filler under it, insert the real cells of a
3-flop START row (3 x DFFHQNx1 + NOR2xp33 side by side, pitch 1296 nm; in a second bay BUFx4 + 6 INVx1), connect them as
ot_dp_rrelay_ph does (flop QN -> NOR A, NOR Y -> next flop D, reset on every NOR B), give every net that comes from outside the
relay a die net ending on a free M8 landing, let the detail router build the access and report every DRC violation, unrouted net
and original net whose wire changed.  The nets between neighbours (QN->A, Y->D) are local: the router sees them as ordinary nets.

  openroad -python -exit start_cell_proof.py     env OT_ODB OT_MAP OT_OUT [OT_AT=x,y nm] [OT_BAD=1] [OT_THREADS] [OT_END_ITER] [OT_SKIP=n]
  OT_BAD=1: deliberate failure control: M1 and M2 obstructions over the output pin of the middle NOR2 (must fail)
Writes only into OT_OUT: result.json, drc.rpt, site.json.
"""
import bisect
import collections
import hashlib
import json
import os
import re
import struct
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clock_free_bays as B
import odb
from openroad import Design, Tech

E = os.environ
OUT = E["OT_OUT"]
t0 = time.time()
log = lambda *a: print("OT_START", int(time.time() - t0), *a, flush=True)
FLOP, NOR, BUF, INV = ("DFFHQNx1_ASAP7_75t_R", "NOR2xp33_ASAP7_75t_R", "BUFx4_ASAP7_75t_R", "INVx1_ASAP7_75t_R")
PITCH, DFFW, NFLOP, BUFW, INVW, NINV = 1296, 1080, 3, 378, 162, 6
CLKW = BUFW + NINV * INVW

tech = Tech()
design = Design(tech)
design.readDb(E["OT_ODB"])
block = design.getBlock()
db = block.getDb()
assert block.getDbUnitsPerMicron() == 1000
log("read", block.getName())
maps = B.BayMap(B.load_json(E["OT_MAP"]))
H = B.BODY_H


ROWIDX = collections.defaultdict(list)
for _i in block.getInsts():
    _b = _i.getBBox()
    ROWIDX[_b.yMin()].append((_b.xMin(), _b.xMax(), _i.getName(), _i.getMaster().getName()))
log("row index", sum(len(v) for v in ROWIDX.values()))


def occupant_kinds(x0, x1, y):
    return [(n, m) for a, b, n, m in ROWIDX.get(y, ()) if a < x1 and b > x0]


rows = sorted(maps.rows)
ax, ay = (int(v) for v in E["OT_AT"].split(",")) if E.get("OT_AT") else (0, 0)


# every free x of a row from the map (rows: [y, orient, runs, ...] in BayMap.rows)
def free_xs(y):
    xs = []
    for a, b in maps.rows[y][1]:
        xs.extend(range(a, b + 1, B.SITE))
    return xs


def free(x, y):
    return maps.free(x, y)


chosen = None
skip = int(E.get("OT_SKIP", "0"))
order = sorted(rows, key=lambda y: abs(y - ay))
for y in order:
    o = maps.rows[y][0]
    xs = sorted(x for x in free_xs(y) if abs(x - ax) < 40000)
    xs = sorted(xs, key=lambda x: abs(x - ax))
    for x0 in xs:
        if not all(free(x0 + k * PITCH, y) for k in range(NFLOP)):
            continue
        xc = next((x for x in range(x0 + NFLOP * PITCH + 54, x0 + NFLOP * PITCH + 20000, 54) if free(x, y)), None)
        if xc is None:
            continue
        foot = [(x0, x0 + NFLOP * PITCH), (xc, xc + CLKW)]
        if any(any(not m.startswith(B.FILLER) for n, m in occupant_kinds(a, b, y)) for a, b in foot):
            continue
        if skip:
            skip -= 1
            continue
        chosen = dict(y=y, orient=o, x0=x0, xc=xc, foot=foot)
        break
    if chosen:
        break
assert chosen, "no site"
y, o, x0, xc = chosen["y"], chosen["orient"], chosen["x0"], chosen["xc"]
log("site", chosen)
json.dump(chosen, open(f"{OUT}/site.json", "w"))


def wire_hashes():
    out = {}
    if E.get('OT_NOHASH'):
        return out
    for n in block.getNets():
        if str(n.getSigType()) in ("POWER", "GROUND"):
            continue
        w = n.getWire()
        h = hashlib.sha256()
        if w is not None:
            for k in range(w.length()):
                op = w.getOpcode(k)
                op = ord(op) if isinstance(op, (str, bytes)) else int(op)
                h.update(struct.pack("<II", op & 255, int(w.getData(k)) & 0xffffffff))
        out[n.getName()] = h.hexdigest()
    return out


before = wire_hashes()
log("fingerprint nets", len(before))
victims = sorted({n for a, b in chosen["foot"] for n, m in occupant_kinds(a, b, y)})     # one filler can overlap both bodies
for n in victims:
    odb.dbInst.destroy(block.findInst(n))
nfill = len(victims)
log("filler removed", nfill)

log("pre-m8")
m8 = db.getTech().findLayer("M8")
tracks = sorted(block.findTrackGrid(m8).getGridY())
G = 5000
idx = collections.defaultdict(list)


def add(r):
    for i in range(r[0] // G, r[2] // G + 1):
        for j in range(r[1] // G, r[3] // G + 1):
            idx[i, j].append(r)


# every M8 shape of the block: signal wires, PG special wires, pins, obstructions
for n in ([] if E.get('OT_NOSW') else block.getNets()):
    for sw in n.getSWires():
        for bx in sw.getWires():
            if bx.getTechLayer() is not None and bx.getTechLayer().getName() == "M8":
                add((bx.xMin(), bx.yMin(), bx.xMax(), bx.yMax()))
for bt in block.getBTerms():
    for p in bt.getBPins():
        for bx in p.getBoxes():
            if bx.getTechLayer() is not None and bx.getTechLayer().getName() == "M8":
                add((bx.xMin(), bx.yMin(), bx.xMax(), bx.yMax()))
for ob in block.getObstructions():
    bx = ob.getBBox()
    if bx.getTechLayer() is not None and bx.getTechLayer().getName() == "M8":
        add((bx.xMin(), bx.yMin(), bx.xMax(), bx.yMax()))


log("m8 index", len(idx))


def m8_free(r, gap=40):
    q = (r[0] - gap, r[1] - gap, r[2] + gap, r[3] + gap)
    for i in range(q[0] // G, q[2] // G + 1):
        for j in range(q[1] // G, q[3] // G + 1):
            for s in idx.get((i, j), ()):
                if s[0] < q[2] and s[2] > q[0] and s[1] < q[3] and s[3] > q[1]:
                    return False
    return True


die = block.getDieArea()


def pin_site(cx, cy):
    k = bisect.bisect_left(tracks, cy)
    cands = []
    for ti in range(max(0, k - 40), min(len(tracks), k + 40)):
        ty = tracks[ti]
        for dx in range(-6000, 6001, 200):
            cands.append((abs(ty - cy) + abs(dx), cx + dx, ty))
    for d, x, ty in sorted(cands):
        r = (x - 100, ty - 20, x + 100, ty + 20)
        if r[0] >= die.xMin() and r[2] <= die.xMax() and r[1] >= die.yMin() and r[3] <= die.yMax() and m8_free(r):
            add(r)
            return r, d
    raise SystemExit(f"no free M8 landing near {(cx, cy)}")


log("pre-grt")
design.evalTclString("set_thread_count " + E.get("OT_THREADS", "8"))
design.evalTclString("set_routing_layers -signal M2-M8")
design.evalTclString("global_route -start_incremental")
vdd, vss = block.findNet("VDD"), block.findNet("VSS")
log("grt started")
orient = "R0" if o == "N" else "MX"
mk = lambda name: db.findMaster(name)
insts = {}


def place(name, master, x):
    inst = odb.dbInst_create(block, mk(master), name)
    inst.setOrient(orient)
    inst.setLocation(x, y)
    inst.setPlacementStatus("FIRM")
    for pin, net in (("VDD", vdd), ("VSS", vss)):
        it = inst.findITerm(pin)
        if net is not None and it is not None:
            it.connect(net)
    insts[name] = inst
    return inst


for k in range(NFLOP):
    place(f"ot_sc_dff{k}", FLOP, x0 + k * PITCH)
    place(f"ot_sc_nor{k}", NOR, x0 + k * PITCH + DFFW)
place("ot_sc_buf", BUF, xc)
for i in range(NINV):
    place(f"ot_sc_inv{i}", INV, xc + BUFW + i * INVW)

die_nets, local_nets, land = {}, {}, []


def local(name, *pins):
    n = odb.dbNet_create(block, name)
    n.setSigType("SIGNAL")
    for inst, pin in pins:
        insts[inst].findITerm(pin).connect(n)
    local_nets[name] = len(pins)


def external(name, io, *pins):
    """a net that reaches the relay from outside: one die net, one free M8 landing near its first pin"""
    n = odb.dbNet_create(block, name)
    n.setSigType("SIGNAL")
    for inst, pin in pins:
        insts[inst].findITerm(pin).connect(n)
    bt = odb.dbBTerm_create(n, name)
    bt.setIoType(io)
    bb = insts[pins[0][0]].getBBox()
    r, d = pin_site((bb.xMin() + bb.xMax()) // 2, (bb.yMin() + bb.yMax()) // 2)
    bp = odb.dbBPin_create(bt)
    odb.dbBox_create(bp, m8, *r)
    bp.setPlacementStatus("FIRM")
    die_nets[name] = len(pins)
    land.append(d / 1000)


external("ot_sc_clk_in", "INPUT", ("ot_sc_buf", "A"))
local("ot_sc_clk", ("ot_sc_buf", "Y"), *[(f"ot_sc_dff{k}", "CLK") for k in range(NFLOP)])
external("ot_sc_d_in", "INPUT", ("ot_sc_dff0", "D"))
external("ot_sc_rst", "INPUT", *[(f"ot_sc_nor{k}", "B") for k in range(NFLOP)])
for k in range(NFLOP):
    local(f"ot_sc_q{k}", (f"ot_sc_dff{k}", "QN"), (f"ot_sc_nor{k}", "A"))
    if k + 1 < NFLOP:
        local(f"ot_sc_y{k}", (f"ot_sc_nor{k}", "Y"), (f"ot_sc_dff{k + 1}", "D"))
external("ot_sc_out", "OUTPUT", (f"ot_sc_nor{NFLOP - 1}", "Y"))
for i in range(NINV):
    external(f"ot_sc_iin{i}", "INPUT", (f"ot_sc_inv{i}", "A"))
    external(f"ot_sc_iout{i}", "OUTPUT", (f"ot_sc_inv{i}", "Y"))
log("inserted", len(insts), "die nets", len(die_nets), "local nets", len(local_nets), "landing offset max um", max(land))

if E.get("OT_BAD"):
    bb = insts["ot_sc_nor1"].getBBox()
    for ln in ("M1", "M2"):
        odb.dbObstruction_create(block, db.getTech().findLayer(ln), bb.xMin() + 100, bb.yMin(), bb.xMax(), bb.yMax())
    log("BAD control: M1 and M2 obstructions over", (bb.xMin() + 100, bb.yMin(), bb.xMax(), bb.yMax()))

design.evalTclString("global_route -end_incremental")
END = f" -droute_end_iter {int(E['OT_END_ITER'])}" if E.get("OT_END_ITER") else ""
design.evalTclString(f"detailed_route -output_drc {OUT}/drc.rpt -verbose 1{END}")
log("drt done")
after = wire_hashes()
changed = sorted(n for n in before if before[n] != after.get(n))
ours = list(die_nets) + list(local_nets)
unrouted = [n for n in ours if block.findNet(n).getWire() is None]
txt = open(f"{OUT}/drc.rpt").read() if os.path.exists(f"{OUT}/drc.rpt") else ""
blocks = txt.split("violation type:")[1:]
types = collections.Counter(b.split("\n", 1)[0].strip() for b in blocks)
naming = [b for b in blocks if "ot_sc_" in b]
res = dict(design=block.getName(), site=chosen, bad_control=bool(E.get("OT_BAD")), filler_removed=nfill, die_nets=len(die_nets),
           local_nets=len(local_nets), unrouted=unrouted, drc_total=len(blocks), drc_by_type=types, drc_naming_start_cells=len(naming),
           drc_naming_sample=[b[:400] for b in naming[:5]], original_nets=len(before), original_nets_changed=len(changed),
           changed_sample=changed[:30], seconds=int(time.time() - t0))
json.dump(res, open(f"{OUT}/result.json", "w"), indent=1)
log("RESULT", json.dumps({k: res[k] for k in ("drc_total", "drc_naming_start_cells", "original_nets_changed")}), "unrouted", unrouted)
