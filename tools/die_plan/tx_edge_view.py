#!/usr/bin/env python3
"""Build a private S81 selector TX access view from a pinned signed child and LEF.

The BK6 short scan flagged four same-net routes ending on broad M5 BPin
rectangles. The signed child's dbWire reaches the 24 x 84 nm north strip
on each pin. Keep that strip accessible and reserve the rest of the broad
rectangle as OBS. This changes no other pin, PG shape or cut. The result
requires fresh parent routing and signoff before any deployment.

Run with --odb 6_final.odb --lef dsdv_idx_tx_n32.lef --out candidate.lef.
There is no map activation, publication or update to an existing view.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile

SIGNED_ODB = "5cf8b78f6ea476b00d8589ca31ef2979e4a801d4b3e4bcb3219bd7612ddbb2b4"
INPUT_LEF = "171c210542597a3115c9595f516ab51797fee25a3813c1b2ebfc2c468a105973"
OUTPUT_LEF = "a54beeed4830a33486ded4a032720d3bff9f314e3d8d7f68f13dcb78117f4dc7"

# Signed dbBPin rectangles in local nanometres. Each pair is (broad, tip).
PINS = {
    "vi[215]": ((239856, 559525, 240840, 561539), (240816, 561516, 240840, 561600)),
    "vo[139]": ((465936, 559717, 466824, 561539), (465936, 561516, 465960, 561600)),
    "vo[199]": ((525984, 559525, 526968, 561539), (526944, 561516, 526968, 561600)),
    "vo[45]": ((370272, 559669, 371064, 561539), (370272, 561516, 370296, 561600)),
}


def remainder(broad, tip):
    """Partition broad minus tip with no unreserved area or double coverage."""
    a, b, c, d = broad
    x, y, u, v = tip
    if not (b < y < d < v and a <= x < u <= c and c - a > u - x):
        raise ValueError("unexpected TX strip intersection")
    if a == x:
        side = u, y, c, d
    elif c == u:
        side = a, y, x, d
    else:
        raise ValueError("expected a corner intersection")
    return (a, b, c, y), side


def _rect(box, fixed=False):
    coords = [f"{n // 1000}.{n % 1000:03}" for n in box]
    if not fixed:
        coords = [s.rstrip("0").rstrip(".") for s in coords]
    return "RECT  " + " ".join(coords) + " ;\n"


def _transform(text):
    """The caller pins the exact LEF grammar and all unaffected bytes."""
    obs = []
    for pin, (broad, tip) in PINS.items():
        head = f"  PIN {pin}\n    DIRECTION INPUT ;\n    USE SIGNAL ;\n    PORT\n      LAYER M5 ;\n"
        start = text.index(head)
        end = text.index(f"    END\n  END {pin}\n", start)
        body = text[start:end]
        remove = "        " + _rect(broad)
        if body.count(remove) != 1 or body.count("        " + _rect(tip)) != 1:
            raise ValueError(f"unexpected TX pin geometry for {pin}")
        text = text[:start] + body.replace(remove, "") + text[end:]
        obs.extend(remainder(broad, tip))
    pos = text.index("  END\nEND dsdv_idx_tx_n32\nEND LIBRARY\n")
    added = "    LAYER M5 ;\n" + "".join("     " + _rect(r, fixed=True) for r in obs)
    return text[:pos] + added + text[pos:]


def build(odb, lef, out):
    source = hashlib.sha256()
    with odb.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            source.update(chunk)
    if source.hexdigest() != SIGNED_ODB:
        raise ValueError("signed TX database SHA256 mismatch")
    raw = lef.read_bytes()
    if hashlib.sha256(raw).hexdigest() != INPUT_LEF:
        raise ValueError("input TX LEF SHA256 mismatch")
    result = _transform(raw.decode("ascii")).encode("ascii")
    if hashlib.sha256(result).hexdigest() != OUTPUT_LEF:
        raise ValueError("candidate TX LEF SHA256 mismatch")
    with tempfile.TemporaryDirectory(dir=out.parent) as directory:
        tmp = Path(directory) / "view.lef"
        tmp.write_bytes(result)
        os.link(tmp, out)
    return dict(odb_sha256=SIGNED_ODB, input_sha256=INPUT_LEF, output_sha256=OUTPUT_LEF,
                pins=list(PINS), added_obstructions=8, do_not_count=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("--odb", "--lef", "--out"):
        parser.add_argument(arg, type=Path, required=True)
    print(json.dumps(build(**vars(parser.parse_args())), sort_keys=True))
