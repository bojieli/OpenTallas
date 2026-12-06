#!/usr/bin/env python3
"""Match every frozen clock port to the actual routed DEF pin center."""
import json
import re
import sys
from pathlib import Path

from clock_sites import digest


def audit(def_path, pins_path):
    frozen = {
        row["name"]: (row["layer"], row["x"], row["y"])
        for row in json.loads(pins_path.read_text())["pins"]
        if re.fullmatch(r"clk(?:_[tc]\d+)?|fclk_in_\S+", row["name"])
    }
    if not frozen:
        raise ValueError("No frozen clock pin rows")
    routed, aliases, row, dbu, pin_section = {}, {}, [], None, False
    for line in def_path.open():
        if line.startswith("UNITS DISTANCE MICRONS "):
            dbu = int(line.split()[3])
        if line.startswith("PINS "):
            pin_section = True
            continue
        if line.startswith("END PINS"):
            break
        if not pin_section:
            continue
        left = line.lstrip()
        if left.startswith("- "):
            row = [left]
        elif row:
            row.append(left)
        if row and left.rstrip().endswith(";"):
            entry = " ".join(row)
            row = []
            def_name = entry.split()[1]
            name = def_name
            if name not in frozen and name.startswith("fclk_in_") and name.endswith("[0]"):
                name = name[:-3]
            if name not in frozen:
                continue
            if name in routed:
                raise ValueError(f"{name}: more than one matching DEF pin")
            if name != def_name:
                aliases[name] = def_name
            places = re.findall(r"\+ (?:PLACED|FIXED|COVER)\s*\(\s*(-?\d+)\s+(-?\d+)\s*\)\s+(\S+)", entry)
            shapes = re.findall(r"\+ LAYER (\S+)\s*\(\s*(-?\d+)\s+(-?\d+)\s*\)\s*\(\s*(-?\d+)\s+(-?\d+)\s*\)", entry)
            if len(places) != 1 or len(shapes) != 1:
                raise ValueError(f"{name}: expected one pin rectangle and one placement")
            x, y, orient = places[0]
            if orient != "N":
                raise ValueError(f"{name}: unsupported orientation {orient}")
            layer, x0, y0, x1, y1 = shapes[0]
            if not dbu:
                raise ValueError("Missing DEF DBU scale")
            routed[name] = (layer, (int(x) + (int(x0) + int(x1))/2)/dbu, (int(y) + (int(y0) + int(y1))/2)/dbu)
    missing = sorted(frozen.keys() - routed.keys())
    mismatches = {
        n: dict(frozen=frozen[n], routed=routed[n])
        for n in sorted(frozen.keys() & routed.keys())
        if frozen[n][0] != routed[n][0]
        or any(abs(a-b) > 0.001 for a, b in zip(frozen[n][1:], routed[n][1:]))
    }
    return dict(def_sha256=digest(def_path), freeze_sha256=digest(pins_path),
                frozen_clock_ports=len(frozen), matched_clock_ports=len(routed)-len(mismatches),
                aliases=aliases, missing=missing, mismatches=mismatches)


if __name__ == "__main__":
    report = audit(Path(sys.argv[1]), Path(sys.argv[2]))
    print(json.dumps(report, indent=2))
    sys.exit(bool(report["missing"] or report["mismatches"]))
