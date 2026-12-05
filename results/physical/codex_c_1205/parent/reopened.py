"""Compare the serialized ECO ODB with the original failed-net record."""
import json
from pathlib import Path
from collections import Counter
import odb
from openroad import Tech, Design

work=Path("/out")
src=json.loads((work/"inspection.json").read_text())
patch=json.loads((work/"repairs.json").read_text())
tech=Tech()
design=Design(tech)
design.readDb("/out/run/results/asap7/dp_kv3_hgi/base/5_1_grt.odb")
block=design.getBlock()
net=block.findNet(src["net"])
def box(r):
    return (r.xMin(),r.yMin(),r.xMax(),r.yMax())
def overlap(a,b):
    return a[0]<b[2] and b[0]<a[2] and a[1]<b[3] and b[1]<a[3]
actual=Counter((g.getLayer().getName(),box(g.getBox())) for g in net.getGuides())
expected=Counter((old[0],tuple(b)) for old,b in zip(src["guides"],patch["witness"]["after"]))
assert actual == expected
worker=src["worker"]
record={"instances":len(block.getInsts()),"nets":len(block.getNets()),"guides_on_failure_net":sum(actual.values()),
        "old_guide_hits_on_failure_worker":sum(overlap(g[1],worker) for g in src["guides"]),
        "reopened_guide_hits_on_failure_worker":sum(n for g,n in actual.items() if overlap(g[1],worker)),"dbu":block.getDbUnitsPerMicron()}
(work/"reopened.json").write_text(json.dumps(record,indent=2)+"\n")
