import json
import math
import re
from decimal import Decimal
from pathlib import Path

BOX = re.compile(r"\+ LAYER (\S+)\s+\( (-?\d+) (-?\d+) \)\s+\( (-?\d+) (-?\d+) \)")
FIXED = re.compile(r"\+ (?:FIXED|PLACED)\s+\( (-?\d+) (-?\d+) \) (\S+)")
USE = re.compile(r"\+ USE (\S+)")
DIRECTION = re.compile(r"\+ DIRECTION (\S+)")

def def_pins(path):
    pins = {}
    with path.open() as stream:
        for line in stream:
            if line.startswith("PINS "):
                break
        entry = ""
        for line in stream:
            if line.startswith("END PINS"):
                break
            entry += line
            if ";" not in line:
                continue
            name = entry.split()[1].replace(r"\[", "[").replace(r"\]", "]")
            if USE.search(entry)[1] not in {"POWER", "GROUND"}:
                placement = FIXED.search(entry)
                if not placement or placement[3] not in {"N", "N;"}:
                    raise ValueError(f"Unexpected pin orientation on {name} in {path}: {placement}")
                x, y = map(int, placement.groups()[:2])
                boxes = sorted((layer, int(a)+x, int(b)+y, int(c)+x, int(d)+y)
                               for layer, a, b, c, d in BOX.findall(entry))
                if not boxes or name in pins:
                    raise ValueError(f"Missing shape or duplicate pin: {path}:{name}")
                pins[name] = (DIRECTION.search(entry)[1], boxes)
            entry = ""
    return pins

def lef_pins(path):
    pins = {}
    for match in re.finditer(r"^  PIN (\S+)\n(.*?)^  END \1$", path.read_text(), re.M | re.S):
        name, body = match.groups()
        if re.search(r"USE (POWER|GROUND)", body):
            continue
        direction = re.search(r"DIRECTION (\S+)", body)[1]
        boxes = []
        for layer, shapes in re.findall(r"LAYER (\S+)\s*;(.*?)(?=LAYER|\Z)", body, re.S):
            for box in re.findall(r"RECT\s+([^;]+);", shapes):
                boxes.append((layer, *(int(Decimal(c)*1000) for c in box.split())))
        pins[name] = (direction, sorted(boxes))
    return pins

children = {}
for lef in sorted(Path("macros").glob("*.lef")):
    master = lef.stem
    current = lef_pins(lef)
    routed = def_pins(Path("children", master+".def"))
    mismatches = [name for name in sorted(current.keys() & routed.keys()) if current[name] != routed[name]]
    children[master] = {
        "lef_signal_pins": len(current), "def_signal_pins": len(routed),
        "missing": sorted(current.keys() - routed.keys()), "extra": sorted(routed.keys() - current.keys()),
        "shape_or_direction_mismatches": len(mismatches),
        "examples": {name: {"lef": current[name], "def": routed[name]} for name in mismatches[:10]},
    }

clk_name = re.compile(r"clk(?:_[tc]\d+)?$")
parent = def_pins(next(Path("run").glob("results/asap7/*/base/6_final.def")))
clock_pins = {name: boxes for name, (_, boxes) in parent.items() if clk_name.fullmatch(name)}
modeled = json.loads(Path("r002p_modeled_die_taps.json").read_text())
site_rows = []
for name, boxes in sorted(clock_pins.items()):
    layer, a, b, c, d = boxes[0]
    site = (16390.08+(a+c)/2000, 10177.92+(b+d)/2000)
    peer = modeled["taps"].get(name)
    site_rows.append({"name":name, "routed_boxes_nm":boxes, "routed_xy_um":site,
                      "modeled":peer, "site_distance_um":math.dist(site, peer["xy_um"]) if peer else None})
Path("pin_audit.json").write_text(json.dumps({"archived_children":children,
    "partition":"sl_E0_su_l1", "die_clock_basis":modeled["basis"], "clock_sites":site_rows,
    "model_only_keys":sorted(modeled["taps"].keys()-clock_pins.keys())}, indent=2)+"\n")
