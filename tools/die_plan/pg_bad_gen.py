# injected PG defects (run inside `openroad -python`): one macro with a two-piece VDD pin, a VSS pin and a VDDPHY pin
import odb

LEF = "/OpenROAD-flow-scripts/flow/platforms/asap7/lef/"
CASES = ("good", "vddphy_cut", "vdd_piece_cut", "phy_pin_on_vdd")


def build(case):
    db = odb.dbDatabase.create()
    odb.read_lef(db, LEF + "asap7_tech_1x_201209.lef")
    odb.read_lef(db, LEF + "asap7sc7p5t_28_R_1x_220121a.lef")
    tech = db.getTech()
    m4 = tech.findLayer("M4")
    mlib = odb.dbLib.create(db, "mac", tech)
    mac = odb.dbMaster.create(mlib, "phy1")
    mac.setWidth(4000)
    mac.setHeight(8000)
    mac.setType("BLOCK")
    for name, use, ys in (("VDD", "POWER", (1000, 3000)), ("VSS", "GROUND", (5000,)), ("VDDPHY", "POWER", (7000,))):
        t = odb.dbMTerm.create(mac, name, "INOUT", use)
        for y in ys:
            odb.dbBox.create(odb.dbMPin.create(t), m4, 0, y - 48, 4000, y + 48)
    mac.setFrozen()
    chip = odb.dbChip.create(db, tech)
    b = odb.dbBlock.create(chip, "pg_" + case)
    b.setDefUnits(1000)
    b.setDieArea(odb.Rect(0, 0, 40000, 40000))
    inst = odb.dbInst.create(b, mac, "u_phy")
    inst.setLocation(20000, 20000)
    inst.setPlacementStatus("FIRM")
    nets = {}
    for name, use in (("VDD", "POWER"), ("VSS", "GROUND"), ("VDDPHY", "POWER")):
        n = nets[name] = odb.dbNet.create(b, name)
        n.setSpecial()
        n.setSigType(use)
    for k, (name, ys) in enumerate((("VDD", (21000, 23000)), ("VSS", (25000,)), ("VDDPHY", (27000,)))):
        n = nets[name]
        x = 2000 + 1000 * k                                   # a vertical trunk per net, with a horizontal strap per pin piece
        sw = odb.dbSWire.create(n, "ROUTED")
        odb.dbSBox.create(sw, m4, x, 0, x + 96, 30000, "STRIPE")
        bt = odb.dbBTerm.create(n, name)
        bt.setSigType(n.getSigType())
        bp = odb.dbBPin.create(bt)
        odb.dbBox.create(bp, m4, x, 0, x + 96, 96)
        bp.setPlacementStatus("FIRM")
        for j, y in enumerate(ys):
            cut = (case == "vddphy_cut" and name == "VDDPHY") or (case == "vdd_piece_cut" and name == "VDD" and j == 1)
            odb.dbSBox.create(sw, m4, x, y - 48, 19000 if cut else 20500, y + 48, "STRIPE")
    for term in ("VDD", "VSS", "VDDPHY"):
        inst.findITerm(term).connect(nets["VDD" if case == "phy_pin_on_vdd" and term == "VDDPHY" else term])
    odb.write_db(db, "/w/%s.odb" % case)


for c in CASES:
    build(c)
print("PGBAD built", len(CASES))
