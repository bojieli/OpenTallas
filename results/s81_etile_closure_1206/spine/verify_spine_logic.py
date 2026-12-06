"""Check each staged logic stream against the bound signal-pin geometry."""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "source/tools/die_plan"))
from view_sources import parse_lef

macros = root / "spine10/ot_s81_spine_h10r2__t1/macros"
out = root / "spine_logic"


def load_pins(path):
    text = path.read_text()
    units = int(re.search(r"^UNITS DISTANCE MICRONS (\d+) ;", text, re.M)[1])
    die = tuple(map(int, re.search(r"^DIEAREA \( (-?\d+) (-?\d+) \) \( (-?\d+) (-?\d+) \) ;", text, re.M).groups()))
    pins_text = text.split("\nPINS ", 1)[1].split("\nEND PINS", 1)[0]
    pins = {}
    for pin in pins_text.split("\n    - ")[1:]:
        name = pin.split()[0].replace("\\", "")
        if re.search(r"\+ USE (?:POWER|GROUND)\b", pin):
            continue
        shapes = []
        for port in re.split(r"\+ PORT\b", pin):
            layers = re.findall(r"\+ LAYER (\S+) \( (-?\d+) (-?\d+) \) \( (-?\d+) (-?\d+) \)", port)
            if not layers:
                continue
            placement = re.findall(r"\+ (?:FIXED|PLACED) \( (-?\d+) (-?\d+) \) (\S+)", port)
            assert len(placement) == 1 and placement[0][2] == "N", (path, name, placement)
            x, y = map(int, placement[0][:2])
            for layer, x0, y0, x1, y1 in layers:
                shapes.append((layer, x + int(x0), y + int(y0), x + int(x1), y + int(y1)))
        assert shapes, (path, name)
        pins[name] = set(shapes)
    return units, die, pins


def overlaps(a, b):
    l, x0, y0, x1, y1 = a
    m, u0, v0, u1, v1 = b
    return l == m and max(x0, u0) < min(x1, u1) and max(y0, v0) < min(y1, v1)


def geometry_report(master, deffile):
    units, die, physical = load_pins(deffile)
    width_height, origin, abstract, _ = parse_lef((macros / f"{master}.lef").read_text(), master)
    assert origin == (0, 0) and die[:2] == (0, 0), (master, origin, die)
    assert die[2:] == tuple(round(s * units) for s in width_height), (master, width_height, die)
    lef = {
        k.replace("\\", ""): {(l, *(round(v*units) for v in coords)) for l, *coords in shapes}
        for k, shapes in abstract.items() if k not in ("VDD", "VSS")
    }
    common = lef.keys() & physical.keys()
    exact = [name for name in common if lef[name] == physical[name]]
    mismatched = [
        name for name in sorted(common)
        if not all(any(overlaps(a,b) for b in physical[name]) for a in lef[name])
    ]
    return {
        "physical_signal_pins": len(physical), "bound_signal_pins": len(lef), "exact_signal_pins": len(exact),
        "missing_in_db": sorted(lef.keys() - physical.keys()),
        "missing_in_lef": sorted(physical.keys() - lef.keys()),
        "no_overlap": mismatched,
        "nonidentical_matching_pins": {
            name: {"lef": sorted(lef[name]), "def": sorted(physical[name])}
            for name in sorted(common - set(exact))
        },
    }


reports = {}
for directory in sorted(out.glob("*.gds.work")):
    master = directory.name.removesuffix(".gds.work")
    reports[master] = geometry_report(master, directory / "core.def")
(out / "signed_pin_geometry.json").write_text(json.dumps(reports, indent=2) + "\n")
for master, report in reports.items():
    print(master, {k: v for k, v in report.items() if k != "nonidentical_matching_pins"})
assert len(reports) == 4 and all(
    not r["missing_in_db"] and not r["missing_in_lef"] and not r["no_overlap"] for r in reports.values()
), "Preflight found differing logic pin geometry."
