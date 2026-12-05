"""Intersect instantiated parent supply conductors with net-owned child ODB geometry."""
import collections
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from merged_net_witness_odb import ORIENT, block_of, owners, to_local


def supply_shapes(net):
    for wire in net.getSWires():
        for shape in wire.getWires():
            if shape.isVia():
                via = shape.getTechVia() or shape.getBlockVia()
                x, y = shape.getViaXY()
                for box in via.getBoxes():
                    yield box.getTechLayer().getName(), (
                        x + box.xMin(), y + box.yMin(), x + box.xMax(), y + box.yMax())
            else:
                yield shape.getTechLayer().getName(), (
                    shape.xMin(), shape.yMin(), shape.xMax(), shape.yMax())


def main(parent_file, child_file, output):
    parent = block_of(parent_file)
    child = block_of(child_file)
    rows = []
    queries = []
    for inst in parent.getInsts():
        master = inst.getMaster()
        if master.getName() != child.getName():
            continue
        x, y = inst.getLocation()
        w, h = master.getWidth(), master.getHeight()
        pose = x, y, ORIENT[str(inst.getOrient())], w, h
        for name in ("VDD", "VSS"):
            iterm = inst.findITerm(name)
            net = iterm.getNet()
            assert net.getName() == name
            expected = child.findBTerm(name).getNet().getName()
            for layer, (a, b, c, d) in supply_shapes(net):
                rect = max(x, a), max(y, b), min(x + w, c), min(y + h, d)
                if rect[0] > rect[2] or rect[1] > rect[3]:
                    continue
                local = to_local(rect, pose)
                queries.append((layer, tuple(v * 4 for v in local)))
                rows.append((inst.getName(), expected, layer, rect))
    assert rows, "no parent supply shapes over child"
    hits = owners(child, queries, True, layers={layer for layer, _ in queries})
    foreign = []
    counts = collections.Counter()
    for (inst, expected, layer, rect), nets in zip(rows, hits):
        counts[inst, expected, layer, "queried"] += 1
        if expected in nets:
            counts[inst, expected, layer, "same_net"] += 1
        for net, kinds in nets.items():
            if net != expected:
                foreign.append(dict(instance=inst, supply=expected, layer=layer,
                                    parent_bbox_nm=rect, child_net=net, kinds=kinds))
    Path(output).write_text(json.dumps(dict(foreign=foreign, counts=[
        [*key, count] for key, count in sorted(counts.items())]), indent=1))
    print("parent shapes", len(rows), "foreign contacts", len(foreign))


if __name__ == "__main__":
    import os
    main(os.environ["PARENT_DB"], os.environ["CHILD_DB"], os.environ["CONTACT_JSON"])
