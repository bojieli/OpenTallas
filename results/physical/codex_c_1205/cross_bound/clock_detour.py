"""Route two measured single-load clock limbs around solid head macros by adding repeaters."""
import json
import os
from pathlib import Path
import odb
from openroad import Design, Tech
tech = Tech()
design = Design(tech)
design.readDb(os.environ["ODB"])
block = design.getBlock()
design.evalTclString("global_connect")
units = block.getDbUnitsPerMicron()
hotspots = json.loads(Path(os.environ["HOTSPOTS"]).read_text())
report = []
for net_name, detail in hotspots.items():
    net = block.findNet(net_name)
    pins = list(net.getITerms())
    assert not list(net.getBTerms()) and len(pins) == 2
    source, = [p for p in pins if p.getMTerm().getIoType() == "OUTPUT"]
    sink, = [p for p in pins if p.getMTerm().getIoType() == "INPUT"]
    src_inst = source.getInst()
    master = src_inst.getMaster()
    assert master.getName().startswith("BUF") and net_name.startswith("clknet_")
    obstacle, = detail["inside_macro"]
    box = block.findInst(obstacle).getBBox()
    ends = [src_inst.getBBox(), sink.getInst().getBBox()]
    x = [(r.xMax()+r.xMin())/2 for r in ends]
    y = [(r.yMax()+r.yMin())/2 for r in ends]
    assert min(x) < box.xMin() and max(x) > box.xMax()
    x_sites = [box.xMin()-4*units, box.xMax()+4*units]
    if x[0] > x[1]:
        x_sites.reverse()
    y_site = min((box.yMin()-5*units,box.yMax()+5*units), key=lambda a:sum(abs(v-a) for v in y))
    variant = net_name.split("__")[0]
    sink.disconnect()
    signal = net
    instances = []
    for index, x_site in enumerate(x_sites):
        n = f"codex_clock_{variant}_{index}"
        assert not block.findInst(n) and not block.findNet(n+"_o")
        inst = odb.dbInst_create(block, master, n)
        inst.setOrient("R0")
        inst.setLocation(round(x_site), round(y_site))
        inst.setPlacementStatus("PLACED")
        new_net = odb.dbNet_create(block, n+"_o")
        new_net.setSigType(net.getSigType())
        inst.findITerm("A").connect(signal)
        inst.findITerm("Y").connect(new_net)
        supplies = 0
        for orig in src_inst.getITerms():
            if orig.getMTerm().getSigType() in ("POWER","GROUND"):
                assert orig.getNet()
                inst.findITerm(orig.getMTerm().getName()).connect(orig.getNet())
                supplies += 1
        assert supplies >= 2
        instances.append(inst)
        signal = new_net
    sink.connect(signal)
    report.append({"net":net_name,"source":src_inst.getName(),"sink":sink.getInst().getName(),
                   "around":obstacle,"repeater":master.getName(),"added":[i.getName() for i in instances]})
design.evalTclString("detailed_placement")
design.evalTclString("check_placement -verbose")
for rec in report:
    rec["sites_um"] = [[round(v/units,3) for v in block.findInst(n).getLocation()] for n in rec["added"]]
Path(os.environ["OUT_JSON"]).write_text(json.dumps(report, indent=2))
design.writeDb(os.environ["OUT_ODB"])
