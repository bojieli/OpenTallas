"""Measure the best possible rigid Y translation of the HEAD east rs0 boundary flops.

Omit macro/pin arcs. A failed register-only subset suffices to disprove a fix
on this frozen placement. The offset is continuous and unconstrained.
"""
import argparse
import collections
import hashlib
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "autopilot"))
import placed_scan


class BoundaryWitnesses(collections.defaultdict):
    def __init__(self, boundary):
        super().__init__(list)
        self.boundary = boundary

    def __contains__(self, pair):
        return pair.count(self.boundary) == 1


def collect(path, boundary, piece):
    cells, pins, drivers = placed_scan.load(path)
    groups = BoundaryWitnesses(boundary)
    placed_scan.scan(cells, pins, drivers, 405, 580, groups)
    arcs = []
    for (launch, capture), witnesses in groups.items():
        for source, end in witnesses:
            if not all(k.startswith("i") and cells[k[1:]][0] == "S" for k in (source, end)):
                continue
            moving, fixed = (source, end) if launch == boundary else (end, source)
            x, y = placed_scan.position(cells, pins, moving)
            fx, fy = placed_scan.position(cells, pins, fixed)
            arcs.append((abs(x - fx), fy - y, piece, cells[moving[1:]][5], cells[fixed[1:]][5]))
    if not arcs:
        raise ValueError(f"No matching sequential arcs for {piece} {boundary}")
    return arcs


def solve(arcs):
    # max_i(dx_i + abs(offset - dy_i)) is the maximum of two lines.
    low = max(arcs, key=lambda a: a[0] + a[1])
    high = max(arcs, key=lambda a: a[0] - a[1])
    offset = ((low[0] + low[1]) - (high[0] - high[1])) / 2
    def measure(shift):
        lengths = [dx + abs(shift - dy) for dx, dy, *_ in arcs]
        return dict(max_um=round(max(lengths), 4),
                    over_405=sum(d > 405.000001 for d in lengths),
                    over_580=sum(d > 580.000001 for d in lengths))
    return dict(arcs=len(arcs), baseline=measure(0), minimax_offset_um=round(offset, 4),
                translated=measure(offset), limiting_arcs=[low, high])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("r_geom", type=Path)
    parser.add_argument("h_geom", type=Path)
    args = parser.parse_args()
    pieces = {}
    hashes = {}
    for piece, boundary, path in [("R", "u_bin_i_rs0_p", args.r_geom),
                                  ("H", "u_bout_o_rs0_p", args.h_geom)]:
        pieces[piece] = collect(path, boundary, piece)
        hashes[piece] = hashlib.sha256(path.read_bytes()).hexdigest()
    result = {p: solve(arcs) for p, arcs in pieces.items()}
    result["joint"] = solve(pieces["R"] + pieces["H"])
    print(json.dumps(dict(geometry_sha256=hashes, result=result), indent=2))


if __name__ == "__main__":
    main()
