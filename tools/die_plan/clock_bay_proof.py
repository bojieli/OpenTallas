"""clock_bay_proof.py -- PRIVATE proof of the signed-view path (DIE-INTEG CLKBAY): on a COPY of a signed block database,
remove the filler under chosen bays, insert die clock cells there, give each cell pin its own die net ending on a free M8
pin shape (the die's landing), let the detail router build the real M8 -> M1 access, and report every DRC violation, every
original net whose wire changed, and the footprint the router used.  Writes only into the output directory.

  openroad -python -exit clock_bay_proof.py   with env OT_ODB OT_MAP OT_POINTS OT_M8 OT_OUT [OT_THREADS] [OT_END_ITER]
  OT_CONTROL=1: no edit at all: the same detail-route session on the untouched database (its violations are the baseline)
  OT_POINTS json {"points": [[x_nm, y_nm], ...]} requested die-cell lower-left positions (type frame, one instance)
  OT_M8     json {"sig": [[x0, y0, x1, y1, kind], ...]} block M8 signal shapes (nm)
"""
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
CELL = "CKINVDCx16_ASAP7_75t_R"
W, H = B.BODY_W, B.BODY_H
t0 = time.time()
log = lambda *a: print("OT_PROOF", int(time.time() - t0), *a, flush=True)

tech = Tech()
design = Design(tech)
design.readDb(E["OT_ODB"])
block = design.getBlock()
db = block.getDb()
assert block.getDbUnitsPerMicron() == 1000
log("read", block.getName())

END = f" -droute_end_iter {int(E['OT_END_ITER'])}" if E.get("OT_END_ITER") else ""
if E.get("OT_CONTROL"):
    design.evalTclString("set_thread_count " + E.get("OT_THREADS", "16"))
    design.evalTclString("set_routing_layers -signal M2-M8")
    design.evalTclString(f"detailed_route -output_drc {OUT}/drc.rpt -verbose 1{END}")
    txt = open(f"{OUT}/drc.rpt").read() if os.path.exists(f"{OUT}/drc.rpt") else ""
    types = collections.Counter(re.findall(r"violation type: (.+)", txt))
    json.dump(dict(control=True, design=block.getName(), drc_total=sum(types.values()), drc_by_type=types,
                   seconds=int(time.time() - t0)), open(f"{OUT}/result.json", "w"), indent=1)
    log("RESULT control", sum(types.values()), dict(types))
    sys.exit(0)

maps = B.BayMap(B.load_json(E["OT_MAP"]))
req = json.load(open(E["OT_POINTS"]))["points"]
chosen, used = [], collections.defaultdict(list)


def clash(x, y):
    return any(abs(x - a) < W and y == b for b in (y,) for a, b in used[y])


for k, (x, y) in enumerate(sorted(req, key=lambda p: (p[1], p[0]))):
    # alternate the two instance orientations: even -> a die R0 cell over an N row, odd -> mirrored instance (FS row)
    orient = "N" if k % 2 == 0 else "FS"
    got = maps.nearest(x, y, accept=lambda a, b: not clash(a, b), orient=orient)
    assert got, (x, y)
    used[got[1]].append(got)
    chosen.append(dict(k=k, req=[x, y], bay=list(got), row=orient, snap_um=(abs(got[0] - x) + abs(got[1] - y)) / 1000))
log("bays", len(chosen), "max snap um", max(c["snap_um"] for c in chosen))


def wire_hashes():
    out = {}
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

# filler under the chosen bays
rects = collections.defaultdict(list)
for c in chosen:
    rects[c["bay"][1]].append(c["bay"][0])
victims, bad = [], []
for inst in block.getInsts():
    bb = inst.getBBox()
    for y in (bb.yMin(),):
        for x in rects.get(y, ()):
            if bb.xMin() < x + W and bb.xMax() > x:
                name = inst.getMaster().getName()
                (victims if name.startswith(B.FILLER) else bad).append(inst)
                break
assert not bad, [(i.getName(), i.getMaster().getName()) for i in bad[:10]]
nvic = len(victims)
vic_kinds = collections.Counter(i.getMaster().getName() for i in victims)
for i in victims:
    odb.dbInst.destroy(i)
log("filler removed", nvic)

m8 = db.getTech().findLayer("M8")
tg = block.findTrackGrid(m8)
tracks = sorted(tg.getGridY())
sig = json.load(open(E["OT_M8"]))["sig"]
G = 5000
idx = collections.defaultdict(list)


def add(r):
    for i in range(r[0] // G, r[2] // G + 1):
        for j in range(r[1] // G, r[3] // G + 1):
            idx[i, j].append(r)


for s in sig:
    add(tuple(s[:4]))
for bt in block.getBTerms():
    for p in bt.getBPins():
        for bx in p.getBoxes():
            if bx.getTechLayer() is not None and bx.getTechLayer().getName() == "M8":
                add((bx.xMin(), bx.yMin(), bx.xMax(), bx.yMax()))


def m8_free(r, gap=120):
    q = (r[0] - gap, r[1] - gap, r[2] + gap, r[3] + gap)
    for i in range(q[0] // G, q[2] // G + 1):
        for j in range(q[1] // G, q[3] // G + 1):
            for s in idx.get((i, j), ()):
                if s[0] < q[2] and s[2] > q[0] and s[1] < q[3] and s[3] > q[1]:
                    return False
    return True


import bisect

die = block.getDieArea()


def pin_site(cx, cy):
    k = bisect.bisect_left(tracks, cy)
    cands = []
    for ti in range(max(0, k - 40), min(len(tracks), k + 40)):
        ty = tracks[ti]
        for dx in range(-3000, 3001, 200):
            cands.append((abs(ty - cy) + abs(dx), cx + dx, ty))
    for d, x, ty in sorted(cands):
        r = (x - 100, ty - 20, x + 100, ty + 20)
        if r[0] >= die.xMin() and r[2] <= die.xMax() and r[1] >= die.yMin() and r[3] <= die.yMax() and m8_free(r):
            add(r)
            return r, d
    raise SystemExit(f"no free M8 landing near {(cx, cy)}")


design.evalTclString("set_thread_count " + E.get("OT_THREADS", "16"))
design.evalTclString("set_routing_layers -signal M2-M8")
design.evalTclString("global_route -start_incremental")
master = db.findMaster(CELL)
vdd, vss = block.findNet("VDD"), block.findNet("VSS")
new_nets, land = {}, []
for c in chosen:
    x, y = c["bay"]
    inst = odb.dbInst_create(block, master, f"ot_dieck_{c['k']}")
    inst.setOrient("R0" if c["row"] == "N" else "MX")
    inst.setLocation(x, y)
    bb = inst.getBBox()
    assert (bb.xMin(), bb.yMin(), bb.xMax(), bb.yMax()) == (x, y, x + W, y + H), (c, bb.xMin(), bb.yMin())
    inst.setPlacementStatus("FIRM")
    for pin, net in (("VDD", vdd), ("VSS", vss)):
        if net is not None:
            inst.findITerm(pin).connect(net)
    for pin, io, off in (("A", "INPUT", 400), ("Y", "OUTPUT", 1220)):
        name = f"ot_die_{pin}_{c['k']}"
        n = odb.dbNet_create(block, name)
        n.setSigType("SIGNAL")
        inst.findITerm(pin).connect(n)
        bt = odb.dbBTerm_create(n, name)
        bt.setIoType(io)
        r, d = pin_site(x + off, y + (36 if (pin == "A") == (c["row"] == "N") else 234))
        bp = odb.dbBPin_create(bt)
        odb.dbBox_create(bp, m8, *r)
        bp.setPlacementStatus("FIRM")
        new_nets[name] = (c["k"], pin)
        land.append(d / 1000)
log("inserted", len(chosen), "nets", len(new_nets), "landing offset max um", max(land))
design.evalTclString("global_route -end_incremental")
log("grt done")
design.evalTclString(f"detailed_route -output_drc {OUT}/drc.rpt -verbose 1{END}")
log("drt done")

after = wire_hashes()
changed = sorted(n for n in before if before[n] != after.get(n))
unrouted = [n for n in new_nets if block.findNet(n).getWire() is None]

# footprint of the router's access per new net, relative to its cell body
foot = []
shape = odb.dbShape()
for name, (k, pin) in new_nets.items():
    w = block.findNet(name).getWire()
    if w is None:
        continue
    c = next(c for c in chosen if c["k"] == k)
    x, y = c["bay"]
    it = odb.dbWireShapeItr()
    it.begin(w)
    lay = collections.defaultdict(lambda: [10**9, 10**9, -10**9, -10**9])
    while it.next(shape):
        boxes = []
        if shape.isVia():
            v = shape.getVia() or shape.getTechVia()
            px = shape.xMin(), shape.yMin(), shape.xMax(), shape.yMax()
            for bx in v.getBoxes():
                l = bx.getTechLayer()
                if l is not None and l.getName().startswith("M"):
                    cx, cy = (px[0] + px[2]) // 2, (px[1] + px[3]) // 2
                    boxes.append((l.getName(), cx + bx.xMin(), cy + bx.yMin(), cx + bx.xMax(), cy + bx.yMax()))
        elif shape.getTechLayer() is not None:
            boxes.append((shape.getTechLayer().getName(), shape.xMin(), shape.yMin(), shape.xMax(), shape.yMax()))
        for ln, a, b, cc, d in boxes:
            e = lay[ln]
            e[0], e[1], e[2], e[3] = min(e[0], a - x), min(e[1], b - y), max(e[2], cc - x), max(e[3], d - y)
    foot.append(dict(net=name, k=k, pin=pin, layers={l: v for l, v in sorted(lay.items())}))

design.evalTclString("filler_placement {DECAPx10_ASAP7_75t_R DECAPx6_ASAP7_75t_R DECAPx4_ASAP7_75t_R DECAPx2_ASAP7_75t_R DECAPx1_ASAP7_75t_R FILLERxp5_ASAP7_75t_R FILLER_ASAP7_75t_R}") \
    if db.findMaster("DECAPx10_ASAP7_75t_R") else None
design.writeDb(f"{OUT}/proof.odb")
design.evalTclString(f"write_def {OUT}/proof.def")

txt = open(f"{OUT}/drc.rpt").read() if os.path.exists(f"{OUT}/drc.rpt") else ""
types = collections.Counter(re.findall(r"violation type: (.+)", txt))
by_layer = collections.Counter((t.strip(), l) for t, l in re.findall(r"violation type: (.+?)\n(?:.*\n)??.*?on Layer (\S+)", txt))
touch_new = sum(1 for blk in txt.split("violation type:")[1:] if "ot_die" in blk)
res = dict(design=block.getName(), cells=len(chosen), nets=len(new_nets), unrouted=unrouted, filler_removed=nvic,
           filler_removed_kinds=vic_kinds, max_snap_um=max(c["snap_um"] for c in chosen), landing_offset_max_um=max(land),
           drc_total=sum(types.values()), drc_by_type=types, drc_by_type_layer={f"{a} / {b}": v for (a, b), v in by_layer.items()},
           drc_naming_die_nets=touch_new, original_nets=len(before), original_nets_changed=len(changed), changed_sample=changed[:50],
           seconds=int(time.time() - t0))
json.dump(res, open(f"{OUT}/result.json", "w"), indent=1)
json.dump(dict(chosen=chosen, footprint=foot), open(f"{OUT}/footprint.json", "w"))
log("RESULT", json.dumps({k: res[k] for k in ("cells", "drc_total", "drc_naming_die_nets", "original_nets_changed", "filler_removed")}))
