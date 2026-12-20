"""Write a separate S81 HEAD plan with the reviewed hd_tile M7 ID strap row.

Run from a checkout with Python 3, without a view store or CAD tools.

    python3 -I tools/die_plan/head_tile_straps.py physical/die_plan/s81_head/die_plan.json \
        --out physical/die_plan/s81_head/tile-clear.json

Keep the copy beside its source for relative references when generating a kit.
The parent must regenerate ID ties and the child must regenerate its pin geometry
together. This command neither binds macro views nor changes insertion latencies.
"""
import argparse
import copy
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_bays
import gen_phys
import schema


# The checked-in plan and the private measured-core variant generated identical
# io.tcl files. Keep the input's own view and timing settings in either case.
PLANS = {
    "3df5b735229c319faa821f07590f64d2c48ae7fc35714a040e8351e5b4a6a8ff",
    "02205af1292af06314fa326d725d077c70c18f6e2957a90a5498f1021656a279",
}
SPOTS = "e4f26b6011723fc8f2245e4666f6e25bb51f567aabb0befb1b9b8261f6290e00"
BEFORE = "471cc3c8fb9e708f275ae1b2fb3145efa556f77463bc4cc11abc7cb371d41c37"
AFTER = "26622e3b3faf652b24d9e47eef20440caa8b79d6014cf4871f388a568db8c935"
PITCH_NM = 2176
LIMIT_NM = 585000


def check(data, expected, label):
    digest = hashlib.sha256(data).hexdigest()
    if digest not in expected:
        raise ValueError(f"{label} differs from the reviewed geometry (sha256 {digest})")


def io_bytes(doc, path):
    # Plan construction can annotate its input. Never serialize those annotations.
    plan = schema.Plan(copy.deepcopy(doc), str(path))
    pins = gen_phys.type_pins(plan, "hd_tile")
    return gen_phys.io_tcl(plan, "hd_tile", pins).encode()


def clear(x, y, spots):
    # Open intersection of a 32 x 768 nm M7 pad grown by 1 um on each edge.
    return all(x + 1016 <= l or x - 1016 >= r or y + 1384 <= b or y - 1384 >= t
               for l, b, r, t in spots)


def shift(straps, spots):
    """Walk the original lattice in bit order, including the final strap_ten."""
    next_x = 0
    moves = []
    for strap in straps:
        for i, site in enumerate(strap["sites_um"]):
            old, y = (round(v * 1000) for v in site)
            x = max(old, next_x)
            while x < LIMIT_NM and not clear(x, y, spots):
                x += PITCH_NM
            if x >= LIMIT_NM:
                raise ValueError("no free position left in the reviewed strap row")
            if x != old:
                site[0] = x / 1000
                moves.append((f"{strap['name']}[{i}]", old, x))
            next_x = x + PITCH_NM
    return moves


def repair(path, out):
    raw = path.read_bytes()
    check(raw, PLANS, "HEAD plan")
    source = die_bays.spot_list("s81_head", "hd_tile")
    if source is None:
        raise ValueError("hd_tile clock reservations disabled or missing")
    data = source.read_bytes()
    check(data, {SPOTS}, "clock reservations")
    spots = [tuple(round(float(s) * 1000) for s in row.split())
             for row in data.splitlines()[1:]]
    doc = json.loads(raw)
    check(io_bytes(doc, path), {BEFORE}, "original io.tcl")
    moves = shift(doc["partition_types"]["hd_tile"]["id_straps"], spots)
    check(io_bytes(doc, path), {AFTER}, "repaired io.tcl")
    with out.open("x", encoding="utf-8") as f:
        f.write(json.dumps(doc, indent=2) + "\n")
    return moves


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--out", required=True, type=Path, help="new plan file, never overwritten")
    args = parser.parse_args()
    try:
        moves = repair(args.plan, args.out)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    for pin, old, new in moves:
        print(f"{pin}  x_nm {old} -> {new}")
    print(f"Wrote {args.out} with {len(moves)} moves. Regenerate the parent ties and child pins together.")


if __name__ == "__main__":
    main()
