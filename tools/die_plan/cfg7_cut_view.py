"""Stage a private ot_s81_cfg7_seq LEF with the signed child's V4 cuts.

Only accepts the unmodified LEF and GDS pair from the S81-COREGDS receipt
for ODB 470743d7. The older 9de8cd81 cut overlay is a different build.
Generate from the original LEF so obsolete obstructions are removed.
This helper makes no changes to the parent selector or its source proofs.
"""
import argparse
import json
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pinned_v4_view import checked_bytes, stage_v4

MASTER = "ot_s81_cfg7_seq"
SOURCE = "4235896435c191d3f2152fd75ce65c898fb257e29ab42e97f06e3a9f3da61508"
GDS = "d655d144740d6bee97c4691cf3b6d906b13e79dde71dc6d7ce8c5773960a7aff"
CUTS = "f811115e8dc2b4b3525a6ef07a675b3baad7d6a6f51a2fb2a6a8cc33af885597"
VIEW = "1bf0c532046e9b65edcd1e492ff3ac4d4010035200b7dd61b0079f399b44450d"


def v4_cuts(layout):
    """Extract canonical integer-nm cut boxes from the signed 0.25 nm grid."""
    import klayout.db as k

    top = layout.top_cell()
    layer = layout.find_layer(45, 0)
    if top is None or top.name != MASTER or layout.dbu != 0.00025 or layer is None:
        raise ValueError("unexpected CFG7 top, grid or V4 layer")
    rects = []
    for polygon in k.Region(top.begin_shapes_rec(layer)).each():
        box = polygon.bbox()
        xy = (box.left, box.bottom, box.right, box.top)
        if not polygon.is_box() or any(v % 4 for v in xy):
            raise ValueError("non-rectangular or off-nm V4 cut")
        rects.append([v // 4 for v in xy])
    return json.dumps({"V4": sorted(rects)}, separators=(",", ":")).encode()


def stage(previous, gds, dest):
    """Check both original files, every extracted cut and the staged LEF."""
    data = checked_bytes(gds, GDS)
    checked_bytes(previous, SOURCE)
    import klayout.db as k

    layout = k.Layout()
    layout.read_bytes(data)
    with tempfile.TemporaryDirectory() as work:
        cuts = Path(work) / "cuts.json"
        cuts.write_bytes(v4_cuts(layout))
        return stage_v4(previous, cuts, dest, name=MASTER + ".lef", source_sha=SOURCE,
                        cuts_sha=CUTS, view_sha=VIEW, count=110)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("previous", "gds", "dest"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    print(stage(args.previous, args.gds, args.dest))
