"""KLayout batch script. Count physical memory references in the streamed hierarchy."""
import json
import re
from collections import Counter
from functools import lru_cache

import pya

layout = pya.Layout()
layout.read(gds_path)
top = layout.cell(design_name)
if top is None:
    raise ValueError("missing design " + design_name)
known = set(json.loads(open(policy_path).read())["conditional_empty_memory"])
unmodelled_nonmemory = set()

@lru_cache(maxsize=None)
def physical_counts(index):
    cell = layout.cell(index)
    name = re.sub(r"\$[0-9]+$", "", cell.name)
    if cell.is_empty():
        if name in known:
            return {name: 1}
        if not name.startswith("VIA_") and not name.endswith("_DEF_FILL"):
            unmodelled_nonmemory.add(name)
        return {}
    counts = Counter()
    for inst in cell.each_inst():
        repeat = max(1, inst.na) * max(1, inst.nb)
        for child_name, count in physical_counts(inst.cell_index).items():
            counts[child_name] += count * repeat
    return dict(counts)

counts = physical_counts(top.cell_index())
result = dict(design=design_name, by_memory_master=counts, total_empty_memory=sum(counts.values()),
              total_empty_sram=sum(v for k, v in counts.items() if k.startswith("ot_sram_")),
              unmodelled_nonmemory=sorted(unmodelled_nonmemory))
open(count_path, "w").write(json.dumps(result, indent=2) + "\n")
