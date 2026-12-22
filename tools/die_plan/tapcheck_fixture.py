# inside openroad -python: writes /out/ok.odb (tap connected + overlapping), /out/open.odb (instance terminal on no net), /out/swap.odb (tap net joined to the OTHER terminal), /out/far.odb (connected, no overlap)
import os, sys, odb
def build(path, connect, far=False):
    db = odb.dbDatabase.create(); tech = odb.dbTech.create(db, "t"); tech.setLefUnits(1000)
    m7 = odb.dbTechLayer.create(tech, "M7", "ROUTING"); m9 = odb.dbTechLayer.create(tech, "M9", "ROUTING")
    lib = odb.dbLib.create(db, "l", tech, ","); ms = odb.dbMaster.create(lib, "MX"); ms.setType("BLOCK"); ms.setWidth(10000); ms.setHeight(10000)
    for k, (nm, x) in enumerate((("clk_t1", 1000), ("a", 5000))):
        mt = odb.dbMTerm.create(ms, nm, "INPUT", "SIGNAL"); mp = odb.dbMPin.create(mt); odb.dbBox.create(mp, m7, x, 1000, x + 32, 2000)
    ms.setFrozen()
    chip = odb.dbChip.create(db, tech); blk = odb.dbBlock.create(chip, "top"); blk.setDieArea(odb.Rect(0, 0, 20000, 20000))
    inst = odb.dbInst.create(blk, ms, "i0"); inst.setOrigin(0, 0); inst.setPlacementStatus("PLACED")
    net = odb.dbNet.create(blk, "t_i0__clk_t1"); bt = odb.dbBTerm.create(net, "t_i0__clk_t1"); bp = odb.dbBPin.create(bt)
    bx = 9000 if far else 1000
    odb.dbBox.create(bp, m9, bx - 4, 1000, bx + 36, 1320); bp.setPlacementStatus("PLACED")
    if connect == "same": inst.findITerm("clk_t1").connect(net)
    elif connect == "swap": inst.findITerm("a").connect(net)
    odb.write_db(db, path)
build("/out/ok.odb", "same"); build("/out/open.odb", None); build("/out/swap.odb", "swap"); build("/out/far.odb", "same", far=True)
print("FIXTURE_DONE"); sys.stdout.flush(); os._exit(0)
