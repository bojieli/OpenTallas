"""Collect exact flat BEOL around the retained full-window marker locations."""
import collections
import json
from pathlib import Path
import pya

groups = collections.defaultdict(list)
for line in Path("/base/new_markers.jsonl").read_text().splitlines():
    row = json.loads(line)
    if row["zone"] == "HARDCORE" and not row["category"].startswith("SHORT."):
        groups[row["window"]].append(pya.Box(*row["bbox_dbu"]).enlarged(2400,2400))
for kind in ("parent_only", "merged", "macros_only"):
    out = pya.Layout()
    out.dbu = .00025
    block = out.create_cell("feedback")
    metals = collections.defaultdict(pya.Region)
    for i, boxes in groups.items():
        layout = pya.Layout()
        layout.read(f"/win/{kind}_{i}.gds")
        assert layout.dbu == out.dbu
        top = layout.top_cell()
        region = pya.Region()
        for box in boxes:
            region.insert(box)
        for area in region.merged().each():
            for layer in layout.layer_indices():
                info = layout.get_info(layer)
                if info.datatype or info.layer not in range(19,97):
                    continue
                shapes = pya.Region(top.begin_shapes_rec_touching(layer,area.bbox()))
                metals[info.layer] += shapes & pya.Region(area)
    for n, region in metals.items():
        block.shapes(out.layer(n,0)).insert(region.merged())
    out.write(f"{kind}.oas")
    print(kind, len(groups), flush=True)
