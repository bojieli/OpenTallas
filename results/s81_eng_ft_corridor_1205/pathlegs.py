"""Trace each FT payload D pin back through inserted buffers/inverters to its preceding Q pin."""
import collections
import json
import os
import re

from openroad import Design, Tech

arm = os.environ["ARM"]
tech = Tech()
design = Design(tech)
design.evalTclString("read_db " + arm + ".odb")
block = design.getBlock()
scale = block.getDbUnitsPerMicron()
pattern = re.compile(r"^u_bound\.u_ft_ft([01])_o_(\d+)/q\[(\d+)\]\$_DFF")
def payload(inst):
    return pattern.match(inst.getName().replace(chr(92), ""))
def gap(a, b):
    return (max(0, a.xMin()-b.xMax(), b.xMin()-a.xMax())
            + max(0, a.yMin()-b.yMax(), b.yMin()-a.yMax())) / scale

paths = collections.defaultdict(list)
skips = collections.Counter()
for inst in block.getInsts():
    m = payload(inst)
    if not m or not inst.getMaster().getName().startswith("DFF"): continue
    slot, stage, bit = map(int,m.groups())
    if stage == 0: continue
    pin = inst.findITerm("D")
    length = 0.0
    intermediates = []
    visited = set()
    while True:
        net = pin.getNet()
        if not net or net.getId() in visited: raise RuntimeError(inst.getName())
        visited.add(net.getId())
        drivers = [term for term in net.getITerms() if term.getIoType()=="OUTPUT" and term.getSigType()=="SIGNAL"]
        if len(drivers)!=1:
            skips["driver_count"] += 1
            break
        driver = drivers[0]
        length += gap(driver.getBBox(),pin.getBBox())
        source = driver.getInst()
        s = payload(source)
        if s:
            if list(map(int,s.groups()))!=[slot,stage-1,bit]:
                skips["different_payload"] += 1
                break
            paths[f"ft{slot}_{stage-1}_to_{stage}"].append((round(length,3), bit, intermediates))
            break
        master = source.getMaster().getName()
        if not master.startswith(("BUF","INV")):
            skips[master] += 1
            break
        inputs = [t for t in source.getITerms() if t.getIoType()=="INPUT" and t.getSigType()=="SIGNAL"]
        if len(inputs)!=1: raise RuntimeError(master)
        intermediates.append(source.getName())
        pin = inputs[0]
report={}
for key,legs in sorted(paths.items()):
    legs.sort()
    report[key]=dict(count=len(legs),over405=sum(p[0]>405 for p in legs),max_um=legs[-1][0],
                     worst_bit=legs[-1][1],worst_intermediates=legs[-1][2],sum_um=round(sum(p[0] for p in legs),3))
with open(arm+"_paths.json","w") as f:
    json.dump(dict(paths=report,skipped=dict(skips)),f,indent=2)
