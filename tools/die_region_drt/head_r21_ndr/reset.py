"""Move the R21 sp3 reset to a 120 nm track with 1000 nm clearance.

The nearby start signal stays on its original track. Both reset vias slide
1280 nm along existing M7 access legs; neither lower-layer terminal moves.
Run after route.py, in reset/, with the parent's inputs available.
"""
import json
from pathlib import Path
import re

from route import RULE

NET = "rstw_sp3_rst_o_0"
DY = 1280
source = Path("../candidate.def").read_text()
match = re.search(r"^    - " + NET + r" .*? ;$", source, re.M | re.S)
body = match[0].removesuffix(" ;")
assert body.count("8764200") == 7
lines = body.splitlines()
lines[0] += " + NONDEFAULTRULE " + RULE
keep = [line.replace("8764200", "8765480") for line in lines if "NEW M8 " not in line]
assert len(lines) - len(keep) == 3
keep.append("      NEW M8 ( 8884448 8765480 60 ) ( 9011040 8765480 60 )")
Path("candidate.def").write_text(source[:match.start()] + "\n".join(keep) + " ;" + source[match.end():])

removed = []
added = []
for line in Path("../shapes.txt.tag").open():
    layer, *coords, kind, ndr, name = line.split()
    if name != NET:
        continue
    x, y, xx, yy = map(int, coords)
    if not y <= 8764200 <= yy:
        continue
    removed.append([name, layer, x, y, xx, yy])
    if kind == "via":
        added.append([name, layer, x, y + DY, xx, yy + DY])
    elif layer == "M7" and kind == "wire":
        added.append([name, layer, x, y + DY, xx, yy])
    else:
        assert layer == "M8" and kind == "wire"
assert len(removed) == 11 and len(added) == 8
added.append([NET, "M8", 8884388, 8765420, 9011100, 8765540])
Path("patch.json").write_text(json.dumps(dict(removed=removed, added=added), indent=2))
