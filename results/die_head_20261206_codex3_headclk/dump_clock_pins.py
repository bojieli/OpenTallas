"""Read physical BPin rectangles from the exact candidate ODB."""
import json
import os
import re
from pathlib import Path

import openroad

tech = openroad.Tech()
design = openroad.Design(tech)
design.readDb('/input.odb')
block = design.getBlock()
dbu = block.getDbUnitsPerMicron()
ports = {}
for term in block.getBTerms():
    name = term.getName()
    if not re.fullmatch(r'clk(?:_[tc]\d+)?', name):
        continue
    ports[name] = [[shape.getTechLayer().getName(),
                    *[coordinate / dbu for coordinate in
                      (shape.xMin(), shape.yMin(), shape.xMax(), shape.yMax())]]
                   for pin in term.getBPins() for shape in pin.getBoxes()]
Path(os.environ.get('OT_PIN_DUMP', '/out/physical_pins.json')).write_text(
    json.dumps(ports, indent=2, sort_keys=True) + '\n')
