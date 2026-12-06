"""Read stored grid counters in the two v2 interface windows."""
import json
from pathlib import Path
import odb

print("grid interface", [n for n in dir(odb.dbGCellGrid) if "apacity" in n or "sage" in n or "ongest" in n],flush=True)
db=odb.dbDatabase.create()
odb.read_db(db,"/work/seed.odb")
block=db.getChip().getBlock()
grid=block.getGCellGrid()
xs,ys=grid.getGridX(),grid.getGridY()
scale=block.getDbUnitsPerMicron()
summary={}
for key,(xl,yl,xh,yh) in {"north":(950,1500,1050,1521),"east":(1000,200,1050,250)}.items():
    zones={}
    for name in ("M2","M3","M4","M5","M6","M7","M8"):
        layer=db.getTech().findLayer(name)
        use=capacity=overflow=0
        xids=[i for i,v in enumerate(xs) if xl<=v/scale<xh]
        yids=[i for i,v in enumerate(ys) if yl<=v/scale<yh]
        for i in xids:
            for j in yids:
                u=grid.getUsage(layer,i,j)
                c=grid.getCapacity(layer,i,j)
                use+=u
                capacity+=c
                overflow+=max(u-c,0)
        zones[name]={"use":use,"capacity":capacity,"overflow":overflow}
    summary[key]=zones
print(summary,flush=True)
Path("/work/stored_grid.json").write_text(json.dumps(summary,indent=2)+"\n")
