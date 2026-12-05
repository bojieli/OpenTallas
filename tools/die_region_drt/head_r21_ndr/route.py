"""Re-route two R21 stitched clock nets, preserving their vias and lower layers.

Run in the evidence directory containing merged.def and shapes.txt.tag.
The patch manifest pairs each replaced rectangle with its source net.
"""
from collections import Counter
from pathlib import Path
import hashlib
import json
import re

CLOCK = "ck_n1345"
RELAY = "ck_rn1345_0"
RULE = "OT_AQ_120_1000"
# All coordinates in 1 nm DBU. Access legs terminate at original via centers.
PATHS = {
    CLOCK: [
        ("M8", [(8928480, 8474200), (8974816, 8474200)]),
        ("M8", [(8979872, 8472600), (8979872, 8473480),
                (8999136, 8473480), (8999136, 8472520)]),
    ],
    RELAY: [
        ("M8", [(8985568, 8472200), (8985568, 8471320),
                (9081560, 8471320), (9081560, 8472200)]),
        ("M9", [(9081560, 8472200), (9081560, 8478520)]),
        ("M8", [(9081560, 8478520), (9082848, 8478520)]),
    ],
}


def segments(net):
    for layer, points in PATHS[net]:
        for (x, y), (xx, yy) in zip(points, points[1:]):
            assert (x == xx) != (y == yy)
            yield layer, x, y, xx, yy


def patch(source):
    assert source.count("NONDEFAULTRULES 1 ;") == 1
    original = re.search(r"    - OT_DIECK_NDR\n.*?\n    ;", source, re.S)[0]
    rule = original.replace("OT_DIECK_NDR\n", RULE + "\n")
    assert rule.count("WIDTH 80 SPACING 160") == 2
    rule = rule.replace("WIDTH 80 SPACING 160", "WIDTH 120 SPACING 1000")
    source = source.replace("NONDEFAULTRULES 1 ;", "NONDEFAULTRULES 2 ;").replace(original, original + "\n" + rule)
    for name in PATHS:
        match = re.search(r"^    - " + name + r" .*? ;$", source, re.M | re.S)
        body = match[0].removesuffix(" ;")
        lines = body.splitlines()
        assert lines[0].endswith("+ NONDEFAULTRULE OT_DIECK_NDR")
        lines[0] = lines[0].replace("OT_DIECK_NDR", RULE)
        kept = []
        dropped = 0
        for line in lines:
            if re.fullmatch(r"      NEW M[89] \( [\d* ]+ \) \( [\d* ]+ \)", line):
                dropped += 1
            else:
                kept.append(line)
        assert dropped == {CLOCK: 8, RELAY: 11}[name], (name, dropped)
        for layer, x, y, xx, yy in segments(name):
            kept.append(f"      NEW {layer} ( {x} {y} 60 ) ( {xx} {yy} 60 )")
        source = source[:match.start()] + "\n".join(kept) + " ;" + source[match.end():]
    return source


def main():
    source = Path("merged.def").read_bytes()
    digest = hashlib.sha256(source).hexdigest()
    assert digest == "88938de1e21607b3cf3b39fe27fddc8af01810685b81765e33b78631d16b2e59", digest
    candidate = patch(source.decode())
    Path("candidate.def").write_text(candidate)
    removed = []
    cuts = set()
    for line in Path("shapes.txt.tag").open():
        layer, *coords, kind, ndr, name = line.split()
        if name not in PATHS:
            continue
        box = tuple(map(int, coords))
        if layer in ("M8", "M9") and kind == "wire":
            assert ndr == "1"
            removed.append([name, layer, *box])
        if layer in ("V7", "V8") and kind == "via":
            x, y, xx, yy = box
            cuts.add((name, (x + xx) // 2, (y + yy) // 2))
    counts = Counter(row[0] for row in removed)
    assert counts == {CLOCK: 8, RELAY: 11}, counts
    added = []
    for name, paths in PATHS.items():
        for layer, points in paths:
            assert all((name, *p) in cuts for p in (points[0], points[-1]))
        for layer, x, y, xx, yy in segments(name):
            added.append([name, layer, min(x, xx)-60, min(y, yy)-60,
                          max(x, xx)+60, max(y, yy)+60])
    Path("patch.json").write_text(json.dumps(dict(removed=removed, added=added), indent=2))


if __name__ == "__main__":
    main()
