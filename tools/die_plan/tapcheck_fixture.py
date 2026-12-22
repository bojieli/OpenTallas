# inside openroad -python: writes /out/<case>.odb.  Master MX 10000x10000 with M7 pins clk_t1 (1000..1032 x 1000..2000), clk_t2 (5000..5032 x 3000..4000), a.
# cases: ok / open (instance terminal on no net) / swap (tap net on terminal a) / far (connected, no overlap) / wrongnet (terminal on ANOTHER net) /
# noinst (tap whose instance does not exist) / noterm (tap of a terminal the master lacks) / two (two taps on one instance, both right) / two_swapped /
# mx, my, r180 (mirrored instance: the tap sits where the DIE-frame terminal is)
import os, sys, odb
PINS = {"clk_t1": (1000, 1000, 1032, 2000), "clk_t2": (5000, 3000, 5032, 4000)}
def build(path, case):
    db = odb.dbDatabase.create(); tech = odb.dbTech.create(db, "t"); tech.setLefUnits(1000)
    m7 = odb.dbTechLayer.create(tech, "M7", "ROUTING"); m9 = odb.dbTechLayer.create(tech, "M9", "ROUTING")
    lib = odb.dbLib.create(db, "l", tech, ","); ms = odb.dbMaster.create(lib, "MX"); ms.setType("BLOCK"); ms.setWidth(10000); ms.setHeight(10000)
    for nm, r in list(PINS.items()) + [("a", (7000, 7000, 7032, 8000))]:
        mt = odb.dbMTerm.create(ms, nm, "INPUT", "SIGNAL"); mp = odb.dbMPin.create(mt); odb.dbBox.create(mp, m7, *r)
    ms.setFrozen()
    chip = odb.dbChip.create(db, tech); blk = odb.dbBlock.create(chip, "top"); blk.setDieArea(odb.Rect(0, 0, 20000, 20000))
    inst = odb.dbInst.create(blk, ms, "i0"); inst.setPlacementStatus("PLACED")
    orient = {"mx": "MX", "my": "MY", "r180": "R180"}.get(case, "R0")
    inst.setOrient(orient); inst.setLocation(0, 0)
    def rect(r):                      # the pin rectangle in the die frame for this orientation (explicit, independent of the tool under test)
        x0, y0, x1, y1 = r
        if orient in ("MY", "R180"): x0, x1 = 10000 - x1, 10000 - x0
        if orient in ("MX", "R180"): y0, y1 = 10000 - y1, 10000 - y0
        return (x0, y0, x1, y1)
    def tap(name, term, shift=0):
        net = odb.dbNet.create(blk, name); bt = odb.dbBTerm.create(net, name); bp = odb.dbBPin.create(bt)
        x0, y0, x1, y1 = rect(PINS[term]) if term in PINS else (100, 100, 140, 400)
        odb.dbBox.create(bp, m9, x0 - 4 + shift, y0, x1 + 4 + shift, y0 + 320); bp.setPlacementStatus("PLACED"); return net
    if case == "noinst":
        tap("t_ghost__clk_t1", "clk_t1"); odb.write_db(db, path); return
    if case == "noterm":
        tap("t_i0__clk_t9", "none"); odb.write_db(db, path); return
    n1 = tap("t_i0__clk_t1", "clk_t1", shift=8000 if case == "far" else 0)
    n2 = tap("t_i0__clk_t2", "clk_t2") if case in ("two", "two_swapped") else None
    c1 = inst.findITerm("clk_t1"); c2 = inst.findITerm("clk_t2"); ca = inst.findITerm("a")
    if case not in ("two", "two_swapped"): c2.connect(odb.dbNet.create(blk, "spare"))      # the second clock pin is a tied-off, not tapped
    if case in ("ok", "far", "mx", "my", "r180"): c1.connect(n1)
    elif case == "swap": ca.connect(n1)
    elif case == "wrongnet": c1.connect(odb.dbNet.create(blk, "other"))
    elif case == "two": c1.connect(n1); c2.connect(n2)
    elif case == "two_swapped": c1.connect(n2); c2.connect(n1)
    odb.write_db(db, path)
for c in ("ok", "open", "swap", "far", "wrongnet", "noinst", "noterm", "two", "two_swapped", "mx", "my", "r180"):
    build(f"/out/{c}.odb", c)
print("FIXTURE_DONE"); sys.stdout.flush(); os._exit(0)
