"""Compare routed strip LEF access rectangles to the planned R5f outer-column bit sites."""
import argparse
import collections
import hashlib
import json
import re
from decimal import Decimal
from pathlib import Path


def edge_shapes(lef, strip_x):
    shapes = collections.defaultdict(list)
    pin = layer = None
    for line in lef.read_text().splitlines():
        words = line.split()
        if words[:1] == ["PIN"]:
            pin = words[1]
            layer = None
        elif words == ["END", pin]:
            pin = layer = None
        elif words[:1] == ["LAYER"]:
            layer = words[1]
        elif pin and words[:1] == ["RECT"]:
            x0, y0, x1, y1 = map(Decimal, words[1:5])
            if x0 <= strip_x <= x1:
                shapes[layer].append((pin, y0, y1))
    return shapes


def audit(lef, plan, buses, column_x, strip_x):
    shapes = edge_shapes(lef, strip_x)
    tally = {}
    for bus, strip_bus in buses.items():
        sites = [p for p in json.loads(plan.read_text(), parse_float=Decimal)["pins"]
                 if p["name"].startswith(bus + "[")]
        if not sites or any(p["x"] != column_x for p in sites):
            raise ValueError(f"Unexpected column face for {bus} in {plan}")
        counts = collections.Counter()
        for p in sites:
            bit = re.fullmatch(r".+\[(\d+)\]", p["name"])[1]
            hits = {name for name, lo, hi in shapes[p["layer"]] if lo <= p["y"] <= hi}
            if hits == {f"{strip_bus}[{bit}]"}:
                counts["matched"] += 1
            elif hits:
                counts["occupied_other"] += 1
            else:
                counts["empty"] += 1
        tally[bus] = dict(sites=len(sites), **counts)
    return tally


def external(plan, east_lef, west_lef):
    data = json.loads(plan.read_text(), parse_float=Decimal)
    # Port.face is the SOURCE face. MY reverses X in the placed destination.
    opposite = {"E": "W", "W": "E"}
    specs = {
        "i_ectl_Q_N_tN": (east_lef, "i_ectl_tN_i", "E", Decimal("103.68")),
        "ft6_i": (west_lef, "ft6_i_i", "W", Decimal("0")),
    }
    outputs = {}
    for bus, (lef, prefix, strip_face, edge_x) in specs.items():
        rectangles = edge_shapes(lef, edge_x)
        for port in data["ports"]:
            if port["dst"]["bus"] != bus:
                continue
            part = data["parts"][port["dst"]["part"]]
            assert part["orient"] in ("R0", "MY") and part["origin_um"][1] == 0
            face = opposite[port["face"]] if part["orient"] == "R0" else port["face"]
            lo, hi = port["window_um"]
            width = port["width"]
            ys = collections.defaultdict(list)
            for layer in port["layers"]:
                for name, y0, y1 in rectangles[layer]:
                    m = re.fullmatch(re.escape(prefix) + r"\[(\d+)\]", name)
                    if m and int(m[1]) < width:
                        ys[int(m[1])].append((y0, y1))
            assert set(ys) == set(range(width))
            outside = sum(all(y1 < lo or y0 > hi for y0, y1 in rects) for rects in ys.values())
            outputs[port["id"]] = dict(bus=bus, instance=port["dst"]["part"], width=width,
                                      plan_face=face, pilot_face=strip_face, wrong_face=width if face != strip_face else 0,
                                      outside_y_window=outside)
    return outputs


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("east_lef", "odd_plan", "west_lef", "ea_plan"):
        parser.add_argument(arg, type=Path)
    parser.add_argument("port_extract", type=Path)
    a = parser.parse_args()
    east = {bus + "_i": bus + "_o" for bus in ("a_bt", "a_be", "a_ft0", "a_ft2", "a_ft5")}
    result = dict(east=audit(a.east_lef, a.odd_plan, east, Decimal("319.68"), Decimal("0")),
                  west=audit(a.west_lef, a.ea_plan, {"b_ft6_i": "b_ft6_o"}, Decimal("0"), Decimal("112.32")),
                  external=external(a.port_extract, a.east_lef, a.west_lef),
                  inputs={k: {"path": str(v), "sha256": hashlib.sha256(v.read_bytes()).hexdigest()}
                          for k, v in vars(a).items()})
    print(json.dumps(result, indent=2))
