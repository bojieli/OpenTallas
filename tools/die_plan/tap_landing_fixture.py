# DIE-HEAD-PIPE: fixture for tap_landing_odb.py (inside openroad -python, writes /out/<case>.odb)
# fixture: tap at 4 nm beside a pin; cases: jog (V8+M8+V7 pad on pin), nowire, wire_beside (M7 wire 4nm off the pin, no via), far (tap 1um away, no wire)
import os, sys, odb
def build(path, case):
    db = odb.dbDatabase.create(); tech = odb.dbTech.create(db, "t"); tech.setLefUnits(1000)
    L = {}
    for i, n in enumerate(["M7", "V7", "M8", "V8", "M9"]):
        L[n] = odb.dbTechLayer.create(tech, n, "ROUTING" if n[0] == "M" else "CUT")
    for n, (w) in (("M7", 32), ("M8", 36), ("M9", 40)): L[n].setWidth(w); L[n].setDirection("HORIZONTAL" if n == "M8" else "VERTICAL")
    for n in ("V7", "V8"): L[n].setWidth(24)
    for n, (lo, up, r) in (("VIA78", ("M7", "M8", "V7")), ("VIA89", ("M8", "M9", "V8"))):
        v = odb.dbTechVia.create(tech, n); odb.dbBox.create(v, L[lo], -18, -18, 18, 18); odb.dbBox.create(v, L[r], -12, -12, 12, 12); odb.dbBox.create(v, L[up], -18, -18, 18, 18)
    lib = odb.dbLib.create(db, "l", tech, ","); ms = odb.dbMaster.create(lib, "MX"); ms.setType("BLOCK"); ms.setWidth(10000); ms.setHeight(10000)
    mt = odb.dbMTerm.create(ms, "clk_t1", "INPUT", "SIGNAL"); mp = odb.dbMPin.create(mt); odb.dbBox.create(mp, L["M8" if case == "m8" else "M7"], 1000, 1000, 1032, 2000); ms.setFrozen()
    chip = odb.dbChip.create(db, tech); blk = odb.dbBlock.create(chip, "top"); blk.setDieArea(odb.Rect(0, 0, 20000, 20000))
    inst = odb.dbInst.create(blk, ms, "i0"); inst.setPlacementStatus("PLACED"); inst.setLocation(0, 0)
    net = odb.dbNet.create(blk, "n1"); bt = odb.dbBTerm.create(net, "t_i0__clk_t1"); bp = odb.dbBPin.create(bt)
    dx = 1000 if case == "far" else 0
    odb.dbBox.create(bp, L["M9"], 1036 + dx, 1100, 1076 + dx, 1420); bp.setPlacementStatus("PLACED")
    inst.findITerm("clk_t1").connect(odb.dbNet.create(blk, "other") if case == "wrongnet" else net)      # wrongnet: the terminal sits on ANOTHER net than the tap
    if case == "ghost": odb.dbBTerm.create(odb.dbNet.create(blk, "gn"), "t_nope__clk_t3")      # a tap whose instance does not exist
    if case == "m8":
        wire = odb.dbWire.create(net); enc = odb.dbWireEncoder(); enc.begin(wire)
        enc.newPath(L["M9"], "ROUTED"); enc.addPoint(1056, 1200); enc.addPoint(1016, 1200); enc.addTechVia(tech.findVia("VIA89")); enc.end()
    if case in ("jog", "ghost", "wrongnet"):
        wire = odb.dbWire.create(net); enc = odb.dbWireEncoder(); enc.begin(wire)
        enc.newPath(L["M9"], "ROUTED"); enc.addPoint(1056, 1200); enc.addTechVia(tech.findVia("VIA89")); enc.addPoint(1016, 1200); enc.addTechVia(tech.findVia("VIA78")); enc.end()
    if case in ("jog_old", "wire_beside"):
        wire = odb.dbWire.create(net); enc = odb.dbWireEncoder(); enc.begin(wire)
        enc.newPath(L["M9"], "ROUTED"); enc.addPoint(1056, 1200); enc.addTechVia(tech.findVia("VIA89")); enc.addPoint(1016 if case == "jog" else 1056, 1200)
        if case == "jog": enc.addTechVia(tech.findVia("VIA78"))
        else: enc.newPath(L["M8"], "ROUTED"); enc.addPoint(1056, 1200); enc.addPoint(1056, 1300)
        enc.end()
    odb.write_db(db, path)
for c in ("jog", "nowire", "wire_beside", "far", "ghost", "m8", "wrongnet"): build(f"/out/{c}.odb", c)
print("FIXTURE_DONE"); sys.stdout.flush(); os._exit(0)
