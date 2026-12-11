# CHANNEL-AUDIT: read-only odb macro + row dump (adds blk.getRows() for row-indexed metrics PVG_A/B/C: "R0/R1 horizontal gaps").
# openroad -python -exit dump_macros_rows.py ; env OT_ODB, OT_OUT  (STACK-TOOLS 12-11, COORD: fix for repeated "measure failed" since 12-10 22:34,
# proposed by KV-CHANNEL lanes/posts/KV-CHANNEL.md: dump_macros{,_blk,_halo}.py never call getRows(), only macro bboxes).
# Drop-in: same output shape as dump_macros.py plus a top-level "rows" list; existing consumers reading die/core/macros are unaffected.
import os, json, hashlib
import odb
from openroad import Design, Tech
tech = Tech(); design = Design(tech)
design.evalTclString("read_db %s" % os.environ["OT_ODB"])
blk = design.getBlock(); dbu = float(blk.getDbUnitsPerMicron())
d = blk.getDieArea(); core = blk.getCoreArea()
out = {"odb": os.environ["OT_ODB"], "dbu": dbu, "die": [d.xMin()/dbu, d.yMin()/dbu, d.xMax()/dbu, d.yMax()/dbu],
       "core": [core.xMin()/dbu, core.yMin()/dbu, core.xMax()/dbu, core.yMax()/dbu], "ninst": len(blk.getInsts()), "macros": []}
for i in blk.getInsts():
    m = i.getMaster()
    if not m.isBlock(): continue
    b = i.getBBox()
    out["macros"].append({"n": i.getName(), "m": m.getName(), "o": str(i.getOrient()), "st": str(i.getPlacementStatus()),
                          "b": [b.xMin()/dbu, b.yMin()/dbu, b.xMax()/dbu, b.yMax()/dbu]})
# ROW DUMP (new): one entry per placement row -- bbox (die-frame um) + site width/height (um) + orient, in the row-y order OpenROAD stores
# them.  PVG_A/B/C ("R0/R1 horizontal gaps") is row-indexed (R0 = first row by y, R1 = second, ...): index this list by row-y rank, not getRows()
# iteration order, if the two differ on a given odb.
rows = []
for r in blk.getRows():
    rb = r.getBBox(); site = r.getSite()
    rows.append({"b": [rb.xMin()/dbu, rb.yMin()/dbu, rb.xMax()/dbu, rb.yMax()/dbu], "o": str(r.getOrient()),
                "site_w": site.getWidth()/dbu, "site_h": site.getHeight()/dbu, "site": site.getName()})
rows.sort(key=lambda x: (x["b"][1], x["b"][0]))   # row-y rank, then x: R0/R1 naming expects ascending y
out["rows"] = rows
json.dump(out, open(os.environ["OT_OUT"], "w"))
print("macros", len(out["macros"]), "insts", out["ninst"], "rows", len(rows))
