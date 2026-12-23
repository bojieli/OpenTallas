# openroad -python (env ODB OUT STEP START [CLEAR=0]): SEAM-REVIEW private copy with the gcell grid re-laid: one pattern per axis, start START, step STEP.
# Metal, vias, patches, pins, placement untouched; guides kept unless CLEAR=1. Window lines of drt::check_drc become START + 7k*STEP (+-2000 load box).
import odb, os
db = odb.dbDatabase.create(); odb.read_db(db, os.environ["ODB"]); blk = db.getChip().getBlock()
step = int(os.environ["STEP"]); start = int(os.environ["START"]); d = blk.getDieArea()
if os.environ.get("CLEAR", "0") == "1":
    for net in blk.getNets(): net.clearGuides()
gg = blk.getGCellGrid(); old = ([gg.getGridPatternX(i) for i in range(gg.getNumGridPatternsX())], [gg.getGridPatternY(i) for i in range(gg.getNumGridPatternsY())])
gg.resetGrid(); nx = -(-(d.xMax() - start) // step); ny = -(-(d.yMax() - start) // step)
gg.addGridPatternX(start, nx, step); gg.addGridPatternY(start, ny, step)
odb.write_db(db, os.environ["OUT"]); print("REGRID2 old", old, "new start", start, "step", step, "count", nx, ny, "die", d.xMin(), d.yMin(), d.xMax(), d.yMax())
