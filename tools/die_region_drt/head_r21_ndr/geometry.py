"""KLayout batch macro. Apply the routed DEF rectangle delta to the full R21 GDS."""
from collections import Counter
import json
import pya

layout = pya.Layout()
layout.read("die_metal.gds")
assert abs(layout.dbu - 0.001) < 1e-12
cell = layout.top_cell()
assert cell.child_instances() == 0
patch = json.load(open("patch.json"))
layers = {r[1] for r in patch["removed"] + patch["added"]}
for layer in sorted(layers):
    number = {'M7': 70, 'V7': 75, 'M8': 80, 'M9': 90}[layer]
    shapes = cell.shapes(layout.layer(number, 0))
    pending = Counter(tuple(row[2:]) for row in patch["removed"] if row[1] == layer)
    deleting = []
    for shape in shapes.each():
        if shape.is_box():
            b = shape.box
            key = (b.left, b.bottom, b.right, b.top)
            if pending[key]:
                deleting.append(shape.dup())
                pending[key] -= 1
    assert not +pending, pending
    for shape in deleting:
        shapes.erase(shape)
    for name, metal, *box in patch["added"]:
        if metal == layer:
            shapes.insert(pya.Box(*box))
layout.write("candidate.gds")
