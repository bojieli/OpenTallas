"""Cross-check actual ODB ft6 endpoints and macro geometry against planned rectangle centers."""
import json
import os
import re
from openroad import Tech, Design

tech = Tech()
design = Design(tech)
design.readDb(os.environ["ODB"])
blk = design.getBlock()
dbu = blk.getDbUnitsPerMicron()
sites = {bit:(layer, y) for bus,bit,layer,x,y,face in json.load(open("/ref/d1_external.json")) if bus=="ft6_i"}
columns = {p["bit"]:(p["layer"],p["y"]) for p in json.load(open("/in/pins.json")) if p["bus"]=="b_ft6_o"}
width = blk.getDieArea().xMax() / dbu
summary = {}
for bus, contract, edge in [("ft6_i_i",sites,0),("b_ft6_o",columns,width)]:
    seen = {}
    for term in blk.getBTerms():
        m = re.fullmatch(re.escape(bus)+r"\[(\d+)\]", term.getName())
        if not m: continue
        bit = int(m[1])
        if bit not in contract: raise ValueError(term.getName())
        layer,y = contract[bit]
        hits = []
        for pin in term.getBPins():
            for rect in pin.getBoxes():
                if rect.getTechLayer().getName()==layer and rect.yMin()<=round(y*dbu)<=rect.yMax() and rect.xMin()<=round(edge*dbu)<=rect.xMax():
                    hits.append((rect.xMin(),rect.yMin(),rect.xMax(),rect.yMax()))
        seen[bit]=len(hits)==1
    summary[bus]={"matches":sum(seen.values()),"expected":len(contract),"mismatches":sorted(i for i in contract if not seen.get(i))}
macro=[i for i in blk.getInsts() if i.getMaster().getName()=="kv_cland_w1057_ew_94a44"]
assert len(macro)==1
m=macro[0]
b=m.getBBox()
summary["macro"]={"orientation":m.getOrient(),"status":m.getPlacementStatus(),"bbox_um":[round(c/dbu,6) for c in [b.xMin(),b.yMin(),b.xMax(),b.yMax()]]}
summary["stage"]=os.environ["ODB"].split("/")[-1]
print(json.dumps(summary,sort_keys=True))
assert all(summary[bus]["matches"]==1057 for bus in ("ft6_i_i","b_ft6_o"))
