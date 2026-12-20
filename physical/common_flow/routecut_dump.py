"""routecut_dump.py -- CHECK-ROUTECUT, OpenROAD side.  Runs INSIDE the ORFS container on a placed DB (read only):

    openroad -python -exit routecut_dump.py        (env OT_ODB=<3_place.odb>, OT_OUT=<dump.npz>, OT_MAX_LAYER=<M2..M11>)

Writes die box, hard-macro boxes, per-layer routing obstruction rects (macro LEF OBS transformed + block obstructions) and the
signal nets as pin positions, each net with a label (the bus / instance name with indices removed) so a cut can be attributed.
Supply nets and nets with more than OT_FANOUT_MAX (1000) terminals (ideal clock / reset before CTS) are skipped."""
import os
import re
import sys
import time

import numpy as np
from openroad import Design, Tech

T0 = time.time()


def log(*a):
    print("[routecut_dump %6.1fs]" % (time.time() - T0), *a, flush=True)


ANON = re.compile(r"^(net|_|clknet|hold|rebuffer|place|max_cap|max_length|fanout|input|output|wire|repeater|load_slew)\d*_?\d*_?$")
IDX = re.compile(r"\\?\[\d+\\?\]")
NUM = re.compile(r"\d{2,}")


def base(name):
    s = IDX.sub("[]", name.replace("\\", ""))
    s = re.sub(r"\$_\w+_$", "", s)
    s = NUM.sub("#", s)
    return s[:90]


def label(net_name, inst_names):
    for n in [net_name] + inst_names:
        b = base(n)
        if not ANON.match(b.replace("#", "").replace("[]", "")) and not re.match(r"^_?#?_$", b):
            return b
    return "(anonymous)"


tech = Tech()
design = Design(tech)
design.evalTclString("read_db %s" % os.environ["OT_ODB"])
block = design.getBlock()
dbu = float(block.getDbUnitsPerMicron())
die = block.getDieArea()
die_um = np.array([die.xMin(), die.yMin(), die.xMax(), die.yMax()], float) / dbu
max_layer = os.environ.get("OT_MAX_LAYER", "M7")
fan_max = int(os.environ.get("OT_FANOUT_MAX", "1000"))
log("read", os.environ["OT_ODB"], "insts", len(block.getInsts()))

LAYERS = ["M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9", "M10", "M11"]
obs = {l: [] for l in LAYERS}
macros, mnames, mmasters = [], [], []
master_obs = {}
inst_xy = {}
for inst in block.getInsts():
    m = inst.getMaster()
    bb = inst.getBBox()
    if not m.isBlock():
        continue
    bx = (bb.xMin(), bb.yMin(), bb.xMax(), bb.yMax())
    macros.append([v / dbu for v in bx])
    mnames.append(inst.getName())
    mmasters.append(m.getName())
    if m.getName() not in master_obs:
        rects = []
        for o in m.getObstructions():
            lay = o.getTechLayer()
            if lay is not None and lay.getName() in obs:
                rects.append((lay.getName(), o.xMin(), o.yMin(), o.xMax(), o.yMax()))
        master_obs[m.getName()] = rects
    # transform master obstructions by the instance orientation (bbox lower-left is the placed origin of the outline)
    orient = str(inst.getOrient())
    w, h = m.getWidth(), m.getHeight()
    for (lay, x0, y0, x1, y1) in master_obs[m.getName()]:
        a, b, c, d = x0, y0, x1, y1
        if orient == "R180":
            a, b, c, d = w - x1, h - y1, w - x0, h - y0
        elif orient == "MY":
            a, c = w - x1, w - x0
        elif orient == "MX":
            b, d = h - y1, h - y0
        elif orient == "R90":
            a, b, c, d = h - y1, x0, h - y0, x1
        elif orient == "R270":
            a, b, c, d = y0, w - x1, y1, w - x0
        elif orient == "MXR90":
            a, b, c, d = y0, x0, y1, x1
        elif orient == "MYR90":
            a, b, c, d = h - y1, w - x1, h - y0, w - x0
        obs[lay].append((bx[0] + a, bx[1] + b, bx[0] + c, bx[1] + d))
for o in block.getObstructions():
    b = o.getBBox()
    lay = b.getTechLayer()
    if lay is not None and lay.getName() in obs:
        obs[lay.getName()].append((b.xMin(), b.yMin(), b.xMax(), b.yMax()))
log("macros", len(macros), "obs rects", sum(len(v) for v in obs.values()))

xs, ys, ptr, lab = [], [], [0], []
vocab, vindex = [], {}
skipped = 0
for net in block.getNets():
    if str(net.getSigType()) in ("POWER", "GROUND"):
        continue
    its = net.getITerms()
    bts = net.getBTerms()
    n = len(its) + len(bts)
    if n < 2:
        continue
    if n > fan_max:
        skipped += 1
        continue
    drivers, others = [], []
    for it in its:
        inst = it.getInst()
        iid = inst.getId()
        p = inst_xy.get(iid)
        if p is None:
            if inst.getMaster().isBlock():
                p = False
            else:
                bb = inst.getBBox()
                p = ((bb.xMin() + bb.xMax()) // 2, (bb.yMin() + bb.yMax()) // 2)
            inst_xy[iid] = p
        if p is False:                       # macro pin: its own box, not the macro centre
            bb = it.getBBox()
            q = ((bb.xMin() + bb.xMax()) // 2, (bb.yMin() + bb.yMax()) // 2)
        else:
            q = p
        xs.append(q[0])
        ys.append(q[1])
    for bt in bts:
        bb = bt.getBBox()
        xs.append((bb.xMin() + bb.xMax()) // 2)
        ys.append((bb.yMin() + bb.yMax()) // 2)
    ptr.append(len(xs))
    name = net.getName()
    cand = []
    if ANON.match(base(name).replace("#", "").replace("[]", "")) or re.match(r"^_\d+_$", name):
        cand = [it.getInst().getName() for it in its[:6]]
        cand = [c for c in cand if not re.match(r"^(_\d+_|(rebuffer|place|hold|max_cap|max_length|fanout|load_slew|wire|repeater|input|output|clkbuf|clkload)\w*)$", c)] + [b.getName() for b in bts]
    lb = label(name, cand)
    k = vindex.get(lb)
    if k is None:
        k = vindex[lb] = len(vocab)
        vocab.append(lb)
    lab.append(k)
log("nets", len(lab), "pins", len(xs), "skipped_high_fanout", skipped)

arrs = dict(die=die_um, macros=np.array(macros, float).reshape(-1, 4), mnames=np.array(mnames, str), mmasters=np.array(mmasters, str),
            px=(np.array(xs, np.float64) / dbu).astype(np.float32), py=(np.array(ys, np.float64) / dbu).astype(np.float32),
            ptr=np.array(ptr, np.int64), lab=np.array(lab, np.int32), vocab=np.array(vocab, str), max_layer=np.array(max_layer),
            design=np.array(block.getName()))
for l in LAYERS:
    arrs["obs_" + l] = (np.array(obs[l], float).reshape(-1, 4) / dbu).astype(np.float32)
np.savez_compressed(os.environ["OT_OUT"], **arrs)
log("wrote", os.environ["OT_OUT"])
