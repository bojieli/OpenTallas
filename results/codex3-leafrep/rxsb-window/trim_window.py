"""Diagnostic only. Test exact parent-rectangle trims in the RXSB GDS window."""
import json

import pya

M4 = (40, 0)
PATCHES = [
    ((311135, 934236, 311149, 934260), (311135, 934236, 311148, 934260)),
    ((451547, 859068, 451573, 859092), (451548, 859068, 451573, 859092)),
]


def box_at(layout, coords):
    return pya.Box(*(round(value / (1000 * layout.dbu)) for value in coords))


def matches(layout, coords):
    layer = layout.find_layer(*M4)
    if layer is None:
        raise ValueError("No physical M4 layer")
    box = box_at(layout, coords)
    return [shape for shape in layout.top_cell().shapes(layer).each_overlapping(box) if shape.is_box() and shape.box == box]


parent = pya.Layout()
parent.read("/src/win/parent_only_11.gds")
merged = pya.Layout()
merged.read("/src/win/merged_11.gds")
receipt = []
for original, trimmed in PATCHES:
    parent_shapes = matches(parent, original)
    merged_shapes = matches(merged, original)
    if not parent_shapes or len(parent_shapes) != len(merged_shapes):
        raise ValueError(f"Ambiguous parent ownership for original rectangle {original}")
    for shape in merged_shapes:
        shape.box = box_at(merged, trimmed)
    receipt.append({"original_nm": original, "patched_nm": trimmed, "parent_shapes": len(parent_shapes)})
merged.write("/out/trimmed_11.oas")
with open("/out/trimmed_11.json", "w") as stream:
    json.dump(receipt, stream, indent=2)
