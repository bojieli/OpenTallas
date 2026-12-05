"""Check whether actual same-net M4 metal covers the archived PG ports."""
import json
from pathlib import Path
import odb

db = odb.dbDatabase.create()
odb.read_db(db, "/lane/fixed.odb")
block = db.getChip().getBlock()
dbu = block.getDbUnitsPerMicron()
ref = json.load(open("/views/views.json"))["views"][block.getName()]["pins"]
report = {}
for supply in ("VDD", "VSS"):
    n = block.findNet(supply)
    metal = []
    for swire in n.getSWires():
        for s in swire.getWires():
            if not s.isVia() and s.getTechLayer().getName() == "M4":
                metal.append([s.xMin(),s.yMin(),s.xMax(),s.yMax()])
    targets = [[round(v*dbu) for v in r[1:]] for r in ref[supply]["rects"]]
    assert all(r[0]=="M4" for r in ref[supply]["rects"])
    gaps = [r for r in targets if not any(x1<=r[0] and y1<=r[1] and x2>=r[2] and y2>=r[3] for x1,y1,x2,y2 in metal)]
    report[supply] = dict(source_rectangles=len(targets), actual_swire_rectangles=len(metal), wholly_covered=len(targets)-len(gaps),
                          sample_uncovered_dbu=gaps[:1], sample_candidate_rect_dbu=sorted(metal)[:1])
Path("/lane/supply.json").write_text(json.dumps(report,indent=1)+"\n")
print(report)
