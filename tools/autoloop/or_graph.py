# or_graph.py (AUTOLOOP/CORE): read-only netlist pass, NO timing.  openroad -python -exit or_graph.py ; env ODB, RECORDS
# (measure.py records.json), DEPTH (core_depth.tsv), OUT (graph.json), AL_DIR.  loopgraph.py does the analysis.
import json
import os
import sys
import time

import odb

sys.path.insert(0, os.environ.get("AL_DIR", "/al"))
import loopgraph as L  # noqa: E402

t0 = time.time()
db = odb.dbDatabase.create()
odb.read_db(db, os.environ["ODB"])
blk = db.getChip().getBlock()
dbu = float(blk.getDbUnitsPerMicron())
RST = {"RESETN", "SETN", "RESET", "SET", "RN", "SN"}
CLK = {"CLK", "CK", "clk", "CLKN", "clock"}


def kind_of(m):
    n = m.getName()
    if m.isBlock():
        return "macro"
    if n.startswith(("DFF", "SDF", "ASYNC_DFF")):
        return "flop"
    if n.startswith(("DLL", "DHL")):
        return "latch"
    if n.startswith("ICG"):
        return "icg"
    return "comb"


def clean(n):
    return n.replace("\\", "")


insts, objs = {}, {}
for inst in blk.getInsts():
    m = inst.getMaster()
    n = clean(inst.getName())
    insts[n] = (kind_of(m), m.getName())
    objs[n] = inst


def isclk(it, k):
    mt = it.getMTerm()
    n = mt.getName()
    if k in ("flop", "latch", "icg") and n in CLK:
        return True
    return k == "macro" and (mt.getSigType() == "CLOCK" or bool(L.CLKPIN.search(n)))


records = json.load(open(os.environ["RECORDS"]))["records"]
# asynchronous set / reset pins are only edges when a failing endpoint is one (its start must be traceable)
rstends = {tuple(L.split_pin(r["end"])) for r in records if L.split_pin(r["end"])[1] in RST}
nets = []
for net in blk.getNets():
    if net.getSigType() in ("POWER", "GROUND"):
        continue
    drv, snk = [], []
    for bt in net.getBTerms():
        io = bt.getIoType()
        (drv if io == "INPUT" else snk).append(("", clean(bt.getName())))
    for it in net.getITerms():
        nm = clean(it.getInst().getName())
        k = insts[nm][0]
        pin = clean(it.getMTerm().getName())
        if it.isOutputSignal():
            drv.append((nm, pin))
        elif it.isInputSignal():
            if isclk(it, k) or (k in ("flop", "latch") and pin in RST and (nm, pin) not in rstends):
                continue
            snk.append((nm, pin))
    if drv and snk:
        nets.append((drv, snk))
macro_pins = {}
for n, (k, _m) in insts.items():
    if k == "macro":
        macro_pins[n] = [(clean(it.getMTerm().getName()), bool(it.isOutputSignal())) for it in objs[n].getITerms()
                         if it.getMTerm().getSigType() not in ("POWER", "GROUND")]
bterms = {clean(b.getName()): b for b in blk.getBTerms() if b.getSigType() not in ("POWER", "GROUND")}
PINCACHE = {}


def pos(inst, pin):
    key = (inst, pin)
    v = PINCACHE.get(key)
    if v is None:
        try:
            if not inst:
                bb = bterms[pin].getBBox()
            else:
                o = objs[inst]
                bb = o.getBBox()
                if insts[inst][0] == "macro" and pin:
                    it = o.findITerm(pin)
                    if it is None:
                        it = next(t for t in o.getITerms() if clean(t.getMTerm().getName()) == pin)
                    bb = it.getBBox()
            v = (round((bb.xMin() + bb.xMax()) / 2.0 / dbu, 2), round((bb.yMin() + bb.yMax()) / 2.0 / dbu, 2))
        except Exception:
            v = (-1.0, -1.0)
        PINCACHE[key] = v
    return v


res = L.analyse(insts, nets, macro_pins, sorted(bterms), L.read_depth(os.environ["DEPTH"]), records, pos)
res["seconds"] = round(time.time() - t0)
res["instances"] = len(insts)
L.write(res, os.environ["OUT"])
print("OR_GRAPH OK", os.environ["OUT"], len(insts), "insts", res["seconds"], "s")
