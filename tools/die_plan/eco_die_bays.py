"""Recreate die_bays.tcl clock/relay routing reservations for one fresh hold ECO.

Use the original block's die_bays.tsv and its SHA from the input manifest.
  python3 eco_die_bays.py die_bays.tsv EXPECTED_SHA256 M11 /new/blocks
  OT_HEI_BLOCK_DIR=/new/blocks ... openroad -exit post_route_drv/hold_eco_internal_route.tcl
Use a fresh route, without OT_HEI_GRT_IN. The intermediate hei_grt.odb still contains
temporary obstructions. Keep this checkpoint for the comparison. Mount this directory
read-only, then run the following with the original map and matching digest.
  BAYS_BASE=6_final.odb BAYS_GRT=hei_grt.odb BAYS_ODB=hei_routed.odb BAYS_TSV=die_bays.tsv \
    BAYS_SHA256=EXPECTED_SHA256 BAYS_TOP=M11 BAYS_OUT=check.json \
    openroad -no_init -exit -python eco_die_bays.py
Require exit 0, ECO_BAYS_RESTORED and the fresh die_bays.py PASS receipt.
This does not replace DRC, the spot-list gate or other route-binding checks.
"""
from collections import Counter, defaultdict
import argparse
import hashlib
import os
from pathlib import Path
import re
import sys


def nm(value):
    if not re.fullmatch(r"-?(0|[1-9][0-9]*)\.[0-9]{3}", value):
        raise ValueError(f"expected um to 1 nm precision, got {value!r}")
    return int(value.replace(".", ""))


def reservations(path, digest, top):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError("die_bays.tsv digest mismatch")
    if top not in ("M9", "M10", "M11"):
        raise ValueError("expected die_bays.tcl clock ceiling M9, M10 or M11")
    # Match die_bays.read_tsv's LF records. str.splitlines() would also
    # split e.g. a vertical tab and the final content gate would skip a bay.
    records = raw.replace(b"\r\n", b"\n")
    if re.search(rb"[^\t\n -~]", records):
        raise ValueError("unexpected bay file control or non-ASCII byte")
    lines = records.decode("ascii").removesuffix("\n").split("\n")
    if not lines or lines[0] != "x0_um\ty0_um\tx1_um\ty1_um\ttop_layer\tkind":
        raise ValueError("bad die_bays.tsv header")
    layers = defaultdict(list)
    for row in lines[1:]:
        a, b, c, d, layer, kind = row.split("\t")
        x, y, xx, yy = map(nm, (a, b, c, d))
        if x >= xx or y >= yy:
            raise ValueError("empty reservation")
        if kind == "clock" and layer == top:
            if (xx - x, yy - y) != (3240, 810):
                raise ValueError("unexpected clock bay dimensions")
            for level in (1, 2):
                for offset in (0, 270, 540):
                    layers[level].append((x, y + offset + 45, xx, y + offset + 225))
            for level in range(3, int(top[1:]) + 1):
                layers[level].append((x, y, xx, yy))
        elif kind == "relay" and layer == "M2":
            # The TSV already includes both 45 nm insets on relay rows.
            for level in (1, 2):
                layers[level].append((x, y, xx, yy))
        else:
            # die_clock also lists skipped tap collisions. There is no
            # one-to-one reconstruction of those rows from this file alone.
            raise ValueError(f"unsupported bay or ceiling {kind} {layer}")
    if not layers:
        raise ValueError("empty bay list")
    return dict(layers)


def emit(layers, directory):
    directory = Path(directory)
    directory.mkdir()
    for level, rects in layers.items():
        with (directory / f"block_M{level}.tsv").open("x") as f:
            for rect in rects:
                print(*(f"{v/1000:.3f}" for v in rect), file=f)


def inventory(block):
    def box(obj):
        rect = obj.getBBox()
        return (obj.getId(), rect.xMin(), rect.yMin(), rect.xMax(), rect.yMax())

    if block.getDbUnitsPerMicron() != 1000:
        raise ValueError("expected 1000 DBU per micron")
    obs = sorted((o.getBBox().getTechLayer().getName(), *box(o)) for o in block.getObstructions())
    return block.getName(), obs, sorted(map(box, block.getBlockages()))


def snapshot(odb, path):
    db = odb.dbDatabase.create()
    try:
        odb.read_db(db, path)
        return inventory(db.getChip().getBlock())
    finally:
        odb.dbDatabase.destroy(db)


def verify_checkpoint(before, grt, layers):
    if before[0] != grt[0] or before[2] != grt[2]:
        raise ValueError("checkpoint block identity or placement blockages changed")
    # A pad keepout may also be active at GRT. Count new shapes only,
    # including multiplicity when an existing OBS occupies the same area.
    if Counter(before[1]) - Counter(grt[1]):
        raise ValueError("checkpoint lost a base obstruction")
    added = Counter(grt[1]) - Counter(before[1])
    actual = Counter((layer, *box) for layer, _, *box in added.elements())
    expected = Counter((f"M{level}", *box) for level, boxes in layers.items() for box in boxes)
    if expected - actual:
        raise ValueError("missing temporary bay obstructions in GRT checkpoint")


def check(env):
    import odb
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import die_bays

    layers = reservations(env["BAYS_TSV"], env["BAYS_SHA256"], env["BAYS_TOP"])
    base, final = env["BAYS_BASE"], env["BAYS_ODB"]
    if os.path.samefile(base, final) or Path(env["BAYS_OUT"]).exists():
        raise ValueError("need separate final ODB and a new output path")
    before = snapshot(odb, base)
    verify_checkpoint(before, snapshot(odb, env["BAYS_GRT"]), layers)
    if before != snapshot(odb, final):
        raise ValueError("block identity, routing obstructions or placement blockages changed")
    print("ECO_BAYS_RESTORED", before[0], len(before[1]), len(before[2]), flush=True)
    del before
    die_bays.check(env)


if __name__ == "__main__":
    if "BAYS_BASE" in os.environ:
        check(os.environ)
    else:
        p = argparse.ArgumentParser(description=__doc__)
        p.add_argument("tsv")
        p.add_argument("sha256")
        p.add_argument("top")
        p.add_argument("directory")
        args = p.parse_args()
        emit(reservations(args.tsv, args.sha256, args.top), args.directory)
