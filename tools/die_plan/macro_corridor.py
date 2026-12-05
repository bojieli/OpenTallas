#!/usr/bin/env python3
"""Form or verify a rectangular ASAP7 macro access corridor on M4 through M7.

Use the signed, zero-origin ORFS LEF, its ODB, and the matching core-gds
export and receipt. Repeat --window-nm X1 Y1 X2 Y2 for a union of windows.
Coordinates and output RECT vertices are on the 1 nm LEF grid. The generated
LEF header binds its source stream for the production merged-DRC gate.
"""
import argparse
import hashlib
import json
import re
from decimal import Decimal
from pathlib import Path

import klayout.db as db

# Extra keepout in addition to router OBS spacing. Twice the ASAP7 min space.
GUARD_NM = {"M4": 48, "M5": 48, "M6": 64, "M7": 64}
LAYER = re.compile(r"^[ \t]*LAYER (\w+) ;[ \t]*$", re.M)


def digest(path):
    with path.open("rb") as stream:
        h = hashlib.sha256()
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            h.update(chunk)
        return h.hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nm(value):
    n = Decimal(value) * 1000
    require(n == int(n), "LEF geometry is off the 1 nm grid")
    return int(n)


def parse_rect(line):
    fields = line.split()
    require(len(fields) == 6 and fields[0] == "RECT" and fields[-1] == ";",
            f"unsupported LEF shape: {line!r}")
    return tuple(nm(field) for field in fields[1:5])


def region(rectangles, scale):
    result = db.Region()
    for left, bottom, right, top in rectangles:
        require(left < right and bottom < top, "degenerate rectangle")
        result.insert(db.Box(left * scale, bottom * scale, right * scale, top * scale))
    return result.merged()


def verify_source(base, odb, gds, receipt):
    hashes = {key: digest(path) for key, path in
              (("view_lef_sha256", base), ("db_sha256", odb), ("gds_sha256", gds))}
    for key, value in hashes.items():
        require(receipt.get(key) == value, f"missing or mismatched {key}")
    require(receipt.get("empty_cells") == [], "receipt requires empty_cells = []")
    return hashes


def blocks(text):
    """Layer records in the single OBS section of an ORFS macro."""
    matches = list(LAYER.finditer(text))
    result = {}
    for i, match in enumerate(matches):
        name = match[1]
        require(name not in result, f"duplicate OBS layer {name}")
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        result[name] = (match.end(), end)
    return result


def form(base, odb, gds, receipt, layers, windows):
    hashes = verify_source(base, odb, gds, receipt)
    source = base.read_text()
    masters = re.findall(r"^MACRO (\S+)$", source, re.M)
    require(masters == [receipt.get("master")], "receipt/master mismatch")
    master = masters[0]
    require(not re.search(r"^\s*ORIGIN\s+(?!0 0 ;)", source, re.M), "unsupported nonzero origin")
    head, obs = source.split("  OBS\n")
    body, tail = obs.split("  END\n", 1)
    width, height = (nm(x) for x in re.findall(r"^\s*SIZE (\S+) BY (\S+) ;$", head, re.M)[0])
    layout = db.Layout()
    layout.read(str(gds))
    top = layout.top_cell()
    require(top is not None and top.name == master, "stream top/master mismatch")
    require(all(not c.is_empty() for c in layout.each_cell()), "stream contains empty cells")
    scale = round(.001 / layout.dbu)
    require(scale > 0 and abs(scale * layout.dbu - .001) < 1e-12, "incompatible GDS grid")
    outline = region([(0, 0, width, height)], scale)
    window = region(windows, scale)
    require(not window.is_empty() and (window - outline).is_empty(), "window outside macro")
    pins = {layer: [] for layer in layers}
    active = None
    for line in head.splitlines():
        fields = line.split()
        if fields[:1] == ["LAYER"]:
            active = fields[1]
        elif fields[:1] == ["END"]:
            active = None
        elif active in pins and fields:
            pins[active].append(parse_rect(line))
    stats = {}
    for layer in layers:
        require(layer in GUARD_NM, f"unsupported layer {layer}")
        start, end = blocks(body)[layer]
        original = region([parse_rect(s) for s in body[start:end].splitlines() if s.strip()], scale)
        metal = db.Region()
        for index in layout.layer_indexes():
            if layout.get_info(index).layer == int(layer[1:]) * 10:
                metal += db.Region(top.begin_shapes_rec(index))
        require(not metal.is_empty(), f"no real {layer} geometry")
        pin = region(pins[layer], scale)
        halo = GUARD_NM[layer] * scale
        # Only geometry within one guard of the aperture can contribute.
        near = metal & window.sized(halo)
        guard = (near.sized(halo) & window) - pin
        wanted = ((original - window) + guard).merged()
        rects = set()
        for poly in wanted.decompose_trapezoids_to_region().each():
            b = poly.bbox()
            rects.add((b.left // scale, b.bottom // scale,
                       -(-b.right // scale), -(-b.top // scale)))
        covered = region(rects, scale)
        require((wanted - covered).is_empty(), f"incomplete {layer} cover")
        require((covered & pin & window).is_empty(), f"new {layer} OBS blocks a pin")
        legacy = (((metal & window).sized(halo) & window) - pin)
        stats[layer] = dict(guard_nm=GUARD_NM[layer], rectangles=len(rects),
                            clip_first_missing_um2=(guard - legacy).area() * layout.dbu**2)
        rows = ["     RECT  " + " ".join(f"{v / 1000:.3f}" for v in rect) + " ;"
                for rect in sorted(rects)]
        body = body[:start] + "\n" + "\n".join(rows) + "\n" + body[end:]
    output = f"# OT_MACRO_CORRIDOR {hashes['gds_sha256']}\n" + head + "  OBS\n" + body + "  END\n" + tail
    return output.encode(), dict(master=master, **hashes, layers=stats, windows_nm=windows,
                                 corridor_lef_sha256=hashlib.sha256(output.encode()).hexdigest())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("form", "verify"))
    for arg in ("base", "odb", "gds", "receipt", "lef", "record"):
        parser.add_argument("--" + arg, type=Path, required=True)
    parser.add_argument("--layers", nargs="+", choices=GUARD_NM, required=True)
    parser.add_argument("--window-nm", nargs=4, type=int, action="append", required=True)
    args = parser.parse_args()
    require(len(set(args.layers)) == len(args.layers), "duplicate layer")
    output, record = form(args.base, args.odb, args.gds, json.loads(args.receipt.read_bytes()),
                          args.layers, args.window_nm)
    if args.action == "verify":
        require(args.lef.read_bytes() == output, "corridor LEF mismatch")
        require(json.loads(args.record.read_bytes()) == record, "corridor receipt mismatch")
    else:
        require(not args.lef.exists() and not args.record.exists(), "output already exists")
        with args.lef.open("xb") as stream:
            stream.write(output)
        with args.record.open("x") as stream:
            json.dump(record, stream, indent=2)
            stream.write("\n")


if __name__ == "__main__":
    main()
