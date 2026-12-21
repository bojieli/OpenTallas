"""Stage the CL574 CFIFO access repair using its signed child-only GDS window.

The parent duplicated the existing child via at local (262416,68784) nm.
Expose only the original 24 x 84 nm st[0] M5 port. Keep all hidden metal
as OBS. Check coverage for every signal and PG rectangle and continuity
of each signal via the real child. This is a local access check only.
"""
import argparse
import hashlib
from pathlib import Path
import re

MASTER = "dsfd_cfifo_crs4"
SOURCE = "a560f389ac00d081015eb9b81bf5533f731603826603e036ef853c31dd057a20"
WINDOW = "b3793528a4250b9ebe5c8e8844a2a52505a6ba6edbb722e7461cd6db487d593d"
EXPECTED = "ac00801b92c07a1ed4dafd09f0c99d2900a95175b43c7c933e2ad52479011b69"
TARGET = "st[0]"
PG = {"VDD", "VSS"}
OBS = """      LAYER M4 ;
        RECT  262.405 68.784 262.691 68.808 ;
      LAYER M5 ;
        RECT  262.416 63.109 262.440 68.819 ;
        RECT  262.656 68.773 262.680 69.036 ;
"""


def checked(data, digest, what):
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"unexpected SHA-256 for {what}")
    return data


def pins(text):
    groups = dict(re.findall(r"^  PIN (\S+)\n(.*?)^  END \1$", text.split("\n  OBS\n")[0], re.S | re.M))
    if len(groups) != 2364 or not PG.issubset(groups):
        raise ValueError("incomplete pin inventory")
    return groups


def regions(text):
    import klayout.db as k

    out = {}
    for line in text.splitlines():
        words = line.split()
        if not words:
            continue
        if words[0] == "LAYER":
            layer = int(words[1][1:]) * 10
        if words[0] == "RECT":
            x, y, u, v = (round(float(t)*1000) for t in words[1:5])
            # Window 42 is MX at x=1296108, y=448692 nm with height 69120.
            box = k.Box((1296108+x)*4, (517812-v)*4, (1296108+u)*4, (517812-y)*4)
            out.setdefault(layer, k.Region()).insert(box)
    if not out or set(out) - {40, 50}:
        raise ValueError("unexpected pin geometry")
    return out


def connected(layout, pieces):
    """Flood only contiguous metal and overlapping intervening cuts."""
    import klayout.db as k

    if sum(region.merged().count() for region in pieces.values()) == 1:
        return True
    box = k.Box()
    for region in pieces.values():
        box += region.bbox()
    box = box.enlarged(2000)
    metals = {}
    for layer in (30, 35, 40, 45, 50):
        shapes = layout.top_cell().shapes(layout.layer(layer, 0))
        metal = k.Region([s.polygon for s in shapes.each_touching(box)]) & k.Region(box)
        metals[layer] = metal.merged()
    found = {layer: k.Region() for layer in metals}
    first = next(iter(pieces))
    found[first] = k.Region(next(pieces[first].each()))
    for _ in range(12):
        for layer, metal in metals.items():
            for z in (layer-5, layer, layer+5):
                if z in found:
                    found[layer] = (found[layer] + metal.overlapping(found[z])).merged()
        if all((r - found[i]).is_empty() for i, r in pieces.items()):
            return True
    return False


def verify(layout, source, result):
    import klayout.db as k

    if layout.dbu != .00025 or layout.top_cell().bbox() != k.Box(5184432, 1794768, 6307632, 2071248):
        raise ValueError("not the CL574 mirrored CFIFO window")
    before, after = pins(source), pins(result)
    if before.keys() != after.keys() or {n for n in before if before[n] != after[n]} != {TARGET}:
        raise ValueError("unrelated terminal changed")
    exported = {n: regions(s) for n, s in before.items()}
    port, held = regions(after[TARGET]), regions(OBS)
    for layer in (40, 50):
        access = port.get(layer, k.Region())
        if not (access & held[layer]).is_empty() or not ((access + held[layer]) ^ exported[TARGET][layer]).is_empty():
            raise ValueError("pin and OBS no longer partition st[0]")
        real = k.Region(layout.top_cell().begin_shapes_rec(layout.layer(layer, 0)))
        claims = k.Region()
        for shapes in exported.values():
            if layer in shapes:
                claims += shapes[layer]
        if not (claims - real).is_empty():
            raise ValueError("exported contact is unsupported")
    for name, shapes in exported.items():
        if name not in PG and not connected(layout, shapes):
            raise ValueError(f"disconnected access rectangles on {name}")


def stage(previous, window, dest):
    source = checked(previous.read_bytes(), SOURCE, previous).decode()
    stream = checked(window.read_bytes(), WINDOW, window)
    import klayout.db as k

    layout = k.Layout()
    layout.read_bytes(stream)
    old = pins(source)[TARGET]
    new = old.split("      LAYER M4 ;")[0] + "    END\n"
    result = source.replace(old, new, 1).replace("\n  OBS\n", "\n  OBS\n" + OBS, 1)
    data = checked(result.encode(), EXPECTED, "staged LEF")
    verify(layout, source, result)
    dest.mkdir(exist_ok=False)
    output = dest / EXPECTED / (MASTER + ".lef")
    output.parent.mkdir()
    with output.open("xb") as f:
        f.write(data)
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("previous", "window", "dest"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    print(stage(args.previous, args.window, args.dest))
