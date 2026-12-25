# known-bad databases for the short checks (run inside `openroad -python`): one injected defect per case, plus a clean one
import odb

LEF = "/OpenROAD-flow-scripts/flow/platforms/asap7/lef/"
CASES = ("clean", "pin_pin", "wire_on_block_pin", "wire_on_macro_pin", "wire_on_cell_pin", "wire_wire", "strap_on_macro_pin", "wire_over_macro_obs", "open_on_blanket_pin", "wire_in_die_pad", "own_wire_in_die_pad", "half_routed",
         "rect_short", "rect_clear", "rect_landing", "rect_only", "mirrored_clean", "mirrored_open_on_blanket_pin", "net_swap")


def build(case):
    db = odb.dbDatabase.create()
    odb.read_lef(db, LEF + "asap7_tech_1x_201209.lef")
    lib = odb.read_lef(db, LEF + "asap7sc7p5t_28_R_1x_220121a.lef")
    tech = db.getTech()
    L = {n: tech.findLayer(n) for n in ("M1", "M2", "M4", "M7", "M8")}
    mlib = odb.dbLib.create(db, "mac", tech)
    mac = odb.dbMaster.create(mlib, "mac1")
    mac.setWidth(4000)
    mac.setHeight(4000)
    mac.setType("BLOCK")
    for name, use, y in (("A", "SIGNAL", 1000), ("VSS", "GROUND", 3000)):
        t = odb.dbMTerm.create(mac, name, "INOUT", use)
        odb.dbBox.create(odb.dbMPin.create(t), L["M4"], 0, y - 50, 600, y + 50)
    t = odb.dbMTerm.create(mac, "B", "INPUT", "SIGNAL")      # a real stub plus a block that is not pin metal (CFG7 clk)
    mp = odb.dbMPin.create(t)
    odb.dbBox.create(mp, L["M4"], 3400, 1975, 4000, 2025)
    odb.dbBox.create(mp, L["M4"], 2000, 1500, 3900, 2500)      # interior: a face rect is the ordinary pin
    odb.dbBox.create(mac, L["M4"], 0, 0, 4000, 4000)        # blanket obstruction over the pins too (as lep_pair)
    mac.setFrozen()
    chip = odb.dbChip.create(db, tech)
    b = odb.dbBlock.create(chip, "kb_" + case)
    b.setDefUnits(1000)
    b.setDieArea(odb.Rect(0, 0, 40000, 40000))
    nets = {}
    for n in ("a", "b", "c", "d"):
        nets[n] = odb.dbNet.create(b, n)
    vdd = odb.dbNet.create(b, "VDD")
    vdd.setSpecial()
    vdd.setSigType("POWER")
    vss = odb.dbNet.create(b, "VSS")
    vss.setSpecial()
    vss.setSigType("GROUND")

    def pin(net, name, layer, x0, y0, x1, y1):
        t = odb.dbBTerm.create(nets[net], name)
        p = odb.dbBPin.create(t)
        odb.dbBox.create(p, L[layer], x0, y0, x1, y1)
        p.setPlacementStatus("FIRM")

    def wire(net, layer, x0, y0, x1, y1):
        w = nets[net].getWire() or odb.dbWire.create(nets[net])
        e = odb.dbWireEncoder()
        e.append(w)
        e.newPath(L[layer], "ROUTED")
        e.addPoint(x0, y0)
        if case == "rect_only" and net == "b":
            e.addRect(-23, -9, 0, 9)
            e.end()
            return
        e.addPoint(x1, y1)
        if net == "d" and case in ("rect_short", "rect_clear"):
            e.addRect(-23, -9, 0, 9)  # QC326 M2 patch. Only the patch can overlap b.
        if net == "a" and case == "rect_landing":
            e.addRect(0, -12, 76, 12)  # only this patch reaches mac1/A at x=20000
        e.end()
    cell = odb.dbInst.create(b, db.findMaster("INVx1_ASAP7_75t_R"), "u0")
    cell.setLocation(10000, 10800)
    cell.setPlacementStatus("PLACED")
    cell.findITerm("A").connect(nets["c"])
    m = odb.dbInst.create(b, mac, "m0")
    mirrored = case.startswith("mirrored_")
    if mirrored:
        m.setOrient("MY")
    m.setLocation(20000, 20000)
    mx = (lambda x: 44000 - x) if mirrored else (lambda x: x)   # x of a wire end that must follow the mirrored macro
    m.setPlacementStatus("FIRM")
    m.findITerm("VSS").connect(vss)  # the strap defect needs a real ground owner at the M4 pin
    m.findITerm("A").connect(nets["d" if case == "net_swap" else "a"])
    pin("a", "pa", "M7", 1000, 100, 1032, 900)
    pin("b", "pb", "M7", 3000, 100, 3032, 900)
    wire("a", "M4", mx(19000), 21000, mx(19970 if case == "rect_landing" else 20300), 21000)  # a reaches its own macro pin: legal
    wire("b", "M2", 1000, 5000, 3000, 5000)
    if case == "rect_only":
        pin("b", "pb2", "M2", 980, 4992, 1000, 5008)
    ab = cell.findITerm("A").getBBox()
    cx, cy = (ab.xMin() + ab.xMax()) // 2, (ab.yMin() + ab.yMax()) // 2
    if case != "half_routed":
        wire("c", "M2", 1000, 7000, 3000, 7000)
        if case in ("rect_short", "rect_clear"):
            wire("d", "M2", 5000, 5000, 3026 if case == "rect_short" else 3038, 5000)
        else:
            wire("d", "M2", 1000, 9000, 3000, 9000)
    if case == "pin_pin":
        pin("b", "pb2", "M7", 1000, 800, 1032, 1500)
    if case == "wire_on_block_pin":
        wire("d", "M7", 3016, 500, 3016, 2000)
    if case == "wire_on_macro_pin":
        wire("b", "M4", 19000, 21000 - 0, 20300, 21000)
    if case == "wire_on_cell_pin":
        wire("d", "M1", cx - 20, cy, cx + 20, cy)
    if case == "wire_wire":
        wire("d", "M2", 2000, 5000, 4000, 5000)
    if case == "strap_on_macro_pin":
        sw = odb.dbSWire.create(vdd, "ROUTED")
        odb.dbSBox.create(sw, L["M4"], 19000, 22950, 25000, 23050, "STRIPE")
    if case == "wire_over_macro_obs":                    # a net crossing the obstruction away from its own pin
        wire("d", "M4", 19000, 23500, 22000, 23500)
    if case in ("clean", "open_on_blanket_pin", "mirrored_clean", "mirrored_open_on_blanket_pin", "net_swap"):
        m.findITerm("B").connect(nets["a" if case == "net_swap" else "d"])   # net_swap: right wires, two pin nets exchanged
        good = "open" not in case                              # a good one reaches the real stub; the bad one stops on the block
        y = 22000 if good else 21600
        wire("d", "M4", mx(25000), y, mx(23500 if good else 22500), y)
    if True:                                                 # a die clock tap pin on M7 and one vertical M7 supply strap
        t = odb.dbBTerm.create(nets["b"], "clk_t0")
        bp = odb.dbBPin.create(t)
        odb.dbBox.create(bp, L["M7"], 30000, 30000, 30032, 30200)
        bp.setPlacementStatus("FIRM")
        sw = odb.dbSWire.create(vdd, "ROUTED")
        odb.dbSBox.create(sw, L["M7"], 35000, 0, 35288, 40000, "STRIPE")
    if case == "own_wire_in_die_pad":                        # the tap net's own metal over its tap: not a violation
        wire("b", "M8", 29000, 30100, 31000, 30100)
    if case == "wire_in_die_pad":                            # signal metal on M8 right over the tap pin: no keepout held it off
        wire("d", "M8", 29000, 30100, 31000, 30100)
    if case == "clean":                                     # same foreign M8 as the failing case, 80 nm clear of the tap
        wire("d", "M8", 29000, 30400, 31000, 30400)
    odb.write_db(db, "/w/%s.odb" % case)


for c in CASES:
    build(c)
print("CORPUS built", len(CASES))
