#!/usr/bin/env python3
"""Reallocate the v7 north margin to the measured east-column south and join streets."""
import argparse
import copy
import json
from pathlib import Path

import rows_kv_pvreseat
import street_rule


def targets(tile):
    pitch = 4.32
    rise = 12 * pitch
    pairs = [c for c in tile["hard_cores"] if c["module"] == "kv3_pv_pair"]
    moves = {}
    for join in (c for c in tile["hard_cores"] if "pv_join" in c["module"]):
        x, y = join["origin_um"]
        width, height = join["outline_um"]
        col = [c for c in pairs if c["origin_um"][0] < x + width
               and x < c["origin_um"][0] + c["outline_um"][0]]
        below = max(c["origin_um"][1] + c["outline_um"][1] for c in col if c["origin_um"][1] < y)
        above = min(c["origin_um"][1] for c in col if c["origin_um"][1] > y)
        delta = rise if x > tile["outline_um"][0] / 2 else 0
        if delta:
            for c in col:
                cx, cy = c["origin_um"]
                moves[c["inst"]] = [cx, round(cy + delta, 4)]
        moves[join["inst"]] = [x, round(round((below + above - height) / (2 * pitch)) * pitch + delta, 4)]
    return moves, {}


def keep_interface(base, candidate):
    """Hold physical clock, reset and collector seam pins fixed during free-space remapping."""
    candidate["reset_spine_pins"] = copy.deepcopy(base["reset_spine_pins"])
    for key in ("clock", "reset"):
        candidate[key]["tap_um"] = list(base[key]["tap_um"])
    old = base["clock"]["landing_contract"]
    new = candidate["clock"]["landing_contract"]
    for key in ("pins", "collector_root_xy", "collector_children"):
        new[key] = copy.deepcopy(old[key])


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plan")
    ap.add_argument("output")
    ap.add_argument("report")
    ap.add_argument("--repo", default=".")
    args = ap.parse_args()
    free_remap = street_rule.free_remap

    def remap(base, candidate, *rest):
        free_remap(base, candidate, *rest)
        keep_interface(base, candidate)

    street_rule.free_remap = remap
    try:
        rc = rows_kv_pvreseat.main(
            [args.plan, args.output, args.report, "--repo", args.repo, "--jobs", "1", "--types", "kv3_pv_v7"],
            target_fn=targets,
        )
    finally:
        street_rule.free_remap = free_remap
    if rc:
        return rc
    row, = json.loads(Path(args.report).read_text())["rows"]
    if not row["applied"]:
        raise SystemExit(f"kv3_pv_v7 geometry reverted: {row['reason']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
