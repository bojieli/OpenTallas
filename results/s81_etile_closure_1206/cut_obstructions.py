"""Project filled child cut keepouts into the ETILE route at measured marker sites."""
import json
import re
import sys
from decimal import Decimal
from pathlib import Path

seed_def, views, marker_json, out = map(Path, sys.argv[1:])
wanted = {"V4", "V5", "V6"}
markers = []
for row in json.loads(marker_json.read_text())["rows"]:
    layer = row["category"].split(".")[0]
    if layer in wanted:
        markers.append((row["master"], layer, row["nm"]))

placements = {}
component = re.compile(r"^\s*-\s+\S+\s+(\S+)\s+\+\s+FIXED\s+\(\s*(\d+)\s+(\d+)\s*\)\s+(\w+)\s*;")
with seed_def.open() as handle:
    for line in handle:
        if line.startswith("END COMPONENTS"):
            break
        match = component.match(line)
        if match:
            master, x, y, orientation = match.groups()
            placements.setdefault(master, []).append((int(x), int(y), orientation))

layer_pattern = re.compile(r"^\s*LAYER\s+(\S+)\s*;")
rectangle = re.compile(r"^\s*RECT\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s*;")
boxes = set()
summary = []
for master, layer, marker in markers:
    chosen = set()
    for ox, oy, orient in placements.get(master, []):
        assert orient == "N", (master, orient)
        obs = (views / f"{master}.lef").read_text().split("\n  OBS\n", 1)[1]
        cut_layer = None
        for line in obs.splitlines():
            match = layer_pattern.match(line)
            if match:
                cut_layer = match[1]
                continue
            match = rectangle.match(line)
            if cut_layer != layer or match is None:
                continue
            a, b, c, d = [int(Decimal(value) * 1000) for value in match.groups()]
            g = (a + ox, b + oy, c + ox, d + oy)
            # Select nearby physical child cuts. The native cut-spacing rule owns the clearance.
            x0, y0, x1, y1 = marker
            if x0 - 50 <= g[2] and g[0] <= x1 + 50 and y0 - 50 <= g[3] and g[1] <= y1 + 50:
                chosen.add((layer, *g))
    boxes |= chosen
    summary.append({"master": master, "layer": layer, "marker_nm": marker, "child_cuts": len(chosen)})

(out / "child_cuts.json").write_text(json.dumps(summary, indent=2) + "\n")
with (out / "child_cuts.tcl").open("w") as handle:
    for layer, *rect in sorted(boxes):
        coords = " ".join(map(str, rect))
        handle.write(f"lappend ::seam_obs [odb::dbObstruction_create [ord::get_db_block] [[ord::get_db_tech] findLayer {layer}] {coords}]\n")
print(f"ETILE_CUT_KEEPOUT {len(boxes)} exact child cuts at {len(markers)} markers")
