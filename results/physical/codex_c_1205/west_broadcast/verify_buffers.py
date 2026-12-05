"""Prove the incremental pad ECO is an insertion of identity buffers on the original nets."""
import collections
import json
import os
from pathlib import Path
from openroad import Design, Tech

tech0, tech1 = Tech(), Tech()
before, after = Design(tech0), Design(tech1)
before.readDb(os.environ["BEFORE"])
after.readDb(os.environ["AFTER"])
old, new = before.getBlock(), after.getBlock()

parents = {}
def root(net):
    while net in parents:
        net = parents[net]
    return net

def name(net):
    return net.getName() if net else None

old_nets = {net.getName() for net in old.getNets()}
old_insts = {inst.getName():inst for inst in old.getInsts()}
counts = collections.Counter()
source_of = {}
original_drivers = collections.defaultdict(set)
for inst in new.getInsts():
    n = inst.getName()
    if n in old_insts:
        assert inst.getMaster().getName() == old_insts[n].getMaster().getName(), n
        continue
    cell = inst.getMaster().getName()
    assert cell == "HB4xp67_ASAP7_75t_R", (n,cell)
    comb = {pin.getMTerm().getIoType():pin for pin in inst.getITerms() if pin.getMTerm().getSigType()=="SIGNAL"}
    assert len(comb)==2, n
    a,b = [name(comb[k].getNet()) for k in ("INPUT","OUTPUT")]
    assert a and b and root(a)!=root(b), (n,a,b)
    assert b not in source_of, (n,b)
    source_of[b] = a
    parents[root(a)] = root(b)
    counts["capture" if n.startswith("west_hold_") else "output"] += 1

original = {}
for n in old_nets:
    group = root(n)
    assert group not in original, (n,original.get(group))
    original[group] = n
def restored(net):
    if not net:
        return None
    return original[root(net.getName())]

checked = 0
for iname, inst in old_insts.items():
    candidate = new.findInst(iname)
    assert candidate, iname
    for pin in inst.getITerms():
        mterm = pin.getMTerm().getName()
        target = candidate.findITerm(mterm)
        assert target and name(pin.getNet())==restored(target.getNet()), (iname,mterm)
        if target.getIoType()=="OUTPUT" and target.getNet():
            original_drivers[restored(target.getNet())].add(target.getNet().getName())
        checked += 1
old_ports = {b.getName() for b in old.getBTerms()}
assert old_ports == {b.getName() for b in new.getBTerms()}
for p in old_ports:
    assert name(old.findBTerm(p).getNet())==restored(new.findBTerm(p).getNet()), p
    target = new.findBTerm(p)
    if target.getIoType()=="INPUT" and target.getNet():
        original_drivers[restored(target.getNet())].add(target.getNet().getName())
for load in source_of:
    driver = load
    while driver in source_of:
        driver = source_of[driver]
    assert original_drivers[original[root(load)]] == {driver}, (load, driver)
result = dict(existing_instances=len(old_insts), existing_terminals=checked, top_ports=len(old_ports), original_nets=len(old_nets),
              added_buffers=dict(counts), mismatches=0)
Path("/audit/buffers.json").write_text(json.dumps(result,indent=2)+"\n")
print(result)
