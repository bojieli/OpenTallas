"""Count distinct landing reset-copy nets and trace each output back to its launching register."""
import json
import os
import re
from pathlib import Path
from openroad import Design,Tech
tech=Tech()
design=Design(tech)
design.readDb(os.environ["ODB"])
block=design.getBlock()
out={}
for master,expected in [("kv_cland_w1057_ew_94a44",35),("kv_cland_w1560_ew_0433f",51)]:
    inst,=[i for i in block.getInsts() if i.getMaster().getName()==master]
    pins=[t for t in inst.getITerms() if re.fullmatch(r"rst_xn\[\d+\]",t.getMTerm().getName())]
    assert len(pins)==expected
    traces=[]
    for pin in pins:
        net=pin.getNet()
        trace=[]
        launch=None
        while len(trace)<10:
            drivers=[t for t in net.getITerms() if t.getMTerm().getIoType()=="OUTPUT"]
            if len(drivers)!=1: break
            drv=drivers[0].getInst()
            name=drv.getMaster().getName()
            trace.append([net.getName(),drv.getName(),name])
            if "DFF" in name:
                launch=drv.getName()
                break
            inputs=[t for t in drv.getITerms() if t.getMTerm().getIoType()=="INPUT" and t.getMTerm().getSigType()=="SIGNAL"]
            if len(inputs)!=1: break
            net=inputs[0].getNet()
        traces.append(dict(pin=pin.getMTerm().getName(),net=pin.getNet().getName(),launch=launch,cells=trace))
    nets={t["net"] for t in traces}
    launches={t["launch"] for t in traces}
    out[master]=dict(pins=len(pins),unique_nets=len(nets),unique_registers=len(launches-{None}),
                     unresolved=sum(t["launch"] is None for t in traces),traces=traces)
    print(master,{k:v for k,v in out[master].items() if k!="traces"})
Path(os.environ["RESULT"]).write_text(json.dumps(out,indent=2)+"\n")
if os.environ.get("EXPECT_ALL")=="1":
    assert all(d["unique_nets"]==d["unique_registers"]==d["pins"] and d["unresolved"]==0 for d in out.values())
