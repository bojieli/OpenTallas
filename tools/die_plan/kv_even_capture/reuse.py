"""Transplant a candidate netlist into its natively detailed-routed ancestor.

A retained wire belongs to the source db throughout. Keep it only if every
physical endpoint still has the same master, orientation, placement and pin.
"""
from pathlib import Path
import collections
import json
import odb


def load(name):
    db = odb.dbDatabase.create()
    odb.read_db(db, "/work/" + name)
    return db, db.getChip().getBlock()


def ports(block):
    return {p.getName(): (p.getIoType(), p.getNet().getName(), (p.getBBox().xMin(), p.getBBox().yMin(), p.getBBox().xMax(), p.getBBox().yMax()))
            for p in block.getBTerms()}


def endpoints(net, placements):
    return (sorted((t.getInst().getName(), t.getMTerm().getName(), placements[t.getInst().getName()])
                   for t in net.getITerms()), sorted(t.getName() for t in net.getBTerms()))


def placement(i):
    return i.getMaster().getName(), i.getOrient(), tuple(i.getLocation())


def signal(net):
    return not net.isSpecial() and net.getSigType() not in ("POWER", "GROUND")


original, base = load("native.odb")
target_db, target = load("cor-grt.odb")
assert base.getName() == target.getName()
assert ports(base) == ports(target)
old, new = ({i.getName(): i for i in block.getInsts()} for block in (base, target))
old_nets, new_nets = ({n.getName(): n for n in block.getNets()} for block in (base, target))
assert old.keys() <= new.keys(), "source has cells absent from the target"
old_pos, new_pos = ({n: placement(i) for n, i in group.items()} for group in (old, new))
counts = collections.Counter()
retained = []
for name, net in old_nets.items():
    if not signal(net):
        continue
    route = net.getWire()
    if route is None:
        continue
    peer = new_nets.get(name)
    drives_clock_port = any(p.getName().startswith("clk") for p in net.getBTerms())
    if (peer is not None and not drives_clock_port and net.getSigType() == peer.getSigType()
            and endpoints(net, old_pos) == endpoints(peer, new_pos)):
        retained.append(name)
    else:
        odb.dbWire_destroy(route)
        counts["reopened_wires"] += 1

for name, candidate in new.items():
    inst = old.get(name)
    if inst is None:
        assert not candidate.getMaster().isBlock()
        master = original.findMaster(candidate.getMaster().getName())
        assert master is not None
        inst = odb.dbInst_create(base, master, name)
        old[name] = inst
        counts["new_instances"] += 1
    elif old_pos[name] == new_pos[name]:
        continue
    else:
        assert inst.getMaster().getName() == candidate.getMaster().getName()
        assert not inst.getMaster().isBlock(), "hard block has moved"
        counts["moved_instances"] += 1
    inst.setOrient(candidate.getOrient())
    inst.setLocation(*candidate.getLocation())
    inst.setPlacementStatus(candidate.getPlacementStatus())
    assert placement(inst) == new_pos[name]

for name, peer in new_nets.items():
    if name not in old_nets:
        assert signal(peer)
        old_nets[name] = odb.dbNet_create(base, name)
        counts["new_nets"] += 1
    net = old_nets[name]
    if net.getSigType() != peer.getSigType():
        net.setSigType(peer.getSigType())

for name, candidate in new.items():
    inst = old[name]
    for pin in candidate.getITerms():
        src = pin.getNet()
        p = inst.findITerm(pin.getMTerm().getName())
        current = p.getNet()
        if (None if current is None else current.getName()) == (None if src is None else src.getName()):
            continue
        counts["changed_" + pin.getSigType().lower() + "_pins"] += 1
        if src is None:
            p.disconnect()
        else:
            p.connect(old_nets[src.getName()])

for name, net in old_nets.items():
    if name not in new_nets:
        assert not net.getITerms() and not net.getBTerms() and signal(net)
        odb.dbNet_destroy(net)
        continue
    for guide in list(net.getGuides()):
        odb.dbGuide_destroy(guide)

counts["retained_native_wires"] = len(retained)
assert len(retained) > 0
Path("/work/retained.txt").write_text("\n".join(sorted(retained))+"\n")
Path("/work/reuse.json").write_text(json.dumps(counts, indent=2)+"\n")
print("NATIVE_REUSE", dict(counts), flush=True)
odb.write_db(original, "/work/seed.odb")
