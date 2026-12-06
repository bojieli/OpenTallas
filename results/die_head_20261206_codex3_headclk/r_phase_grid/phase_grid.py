"""Shift the DRT worker-grid phase while preserving every routing guide box."""
import hashlib

import odb

DB = odb.dbDatabase.create()
odb.read_db(DB, '/input.odb')
block = DB.getChip().getBlock()
grid = block.getGCellGrid()
die = block.getDieArea()

def guide_digest():
    digest = hashlib.sha256()
    count = 0
    for net in block.getNets():
        for guide in net.getGuides():
            box = guide.getBox()
            digest.update(repr((net.getName(), guide.getLayer().getName(),
                               box.xMin(), box.yMin(), box.xMax(), box.yMax())).encode())
            count += 1
    return count, digest.hexdigest()

before = guide_digest()
x = list(grid.getGridX())
y = list(grid.getGridY())
pitch_x = x[1] - x[0]
pitch_y = y[1] - y[0]
if pitch_x != 570 or pitch_y != 570 or not before[0]:
    raise ValueError(f'Unexpected native grid or guides: {pitch_x}/{pitch_y}, {before[0]} guides')
grid.resetGrid()
for low, high, old_origin, add_pattern in (
    (die.xMin(), die.xMax(), x[0], grid.addGridPatternX),
    (die.yMin(), die.yMax(), y[0], grid.addGridPatternY),
):
    pitch = 570
    shifted_origin = old_origin + pitch // 2
    offset = shifted_origin + (low - shifted_origin) // pitch * pitch
    add_pattern(offset, (high - offset) // pitch + 1, pitch)

after = guide_digest()
if before != after or grid.getNumGridPatternsX() != 1 or grid.getNumGridPatternsY() != 1:
    raise ValueError(f'Guide or grid integrity check failed: {before} vs {after}')
print(f'DRT_WORKER_GRID origin +285 dbu, pitch 570 dbu; preserved {after[0]} guide boxes; SHA256 {after[1]}', flush=True)
odb.write_db(DB, '/out/5_1_grt.odb')
