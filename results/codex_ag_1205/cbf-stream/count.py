import hashlib
import json
from collections import Counter
from functools import lru_cache
from pathlib import Path
import pya
path = Path("/src/macros_only.gds")
layout = pya.Layout()
layout.read(str(path))

@lru_cache(None)
def empty_counts(idx):
    cell = layout.cell(idx)
    if cell.is_empty():
        return Counter({cell.name: 1})
    counts = Counter()
    for inst in cell.each_inst():
        multiplicity = max(1, inst.na) * max(1, inst.nb)
        for master, count in empty_counts(inst.cell_index).items():
            counts[master] += multiplicity * count
    return counts

top, = layout.top_cells()
with path.open("rb") as src:
    digest = hashlib.sha256()
    for chunk in iter(lambda: src.read(4 << 20), b""):
        digest.update(chunk)
rec = dict(top=top.name, sha256=digest.hexdigest(), empty_instances=empty_counts(top.cell_index()))
Path("/work/stream.json").write_text(json.dumps(rec, indent=1) + "\n")
print(json.dumps(rec))
