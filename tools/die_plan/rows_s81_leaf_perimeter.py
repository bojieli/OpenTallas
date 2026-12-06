#!/usr/bin/env python3
"""Generate an S81 leaf row with a full, grown feed-through perimeter."""

import argparse
import copy
import json
import math
from pathlib import Path
import re
import sys

TOOLS = Path(__file__).resolve().parent
if not (TOOLS / "schema.py").is_file():
    TOOLS = Path.cwd() / "tools/die_plan"
sys.path[:0] = [str(TOOLS), str(TOOLS.parents[1])]

import ft_band
import leaf_grow
import schema
from wire_pipe import reprice_lane

WIDTH_UM = 120.0


def rebase_landing_bands(leaf, before):
    """Keep fixed landing band rectangles the same distance from their face."""
    faces = {bus["name"]: bus["face"] for bus in leaf.get("buses") or ()}
    for slot in leaf.get("ft_slots") or ():
        faces[slot["name"] + "_i"] = slot.get("in_face", "W")
        faces[slot["name"] + "_o"] = slot.get("out_face", "E")
    width, height = leaf["outline_um"]
    shifts = {"E": (width - before[0], 0), "N": (0, height - before[1])}
    clock = leaf.get("clock") or {}
    for table in (clock.get("band_fixed_um"), (clock.get("landing_contract") or {}).get("bands")):
        for name, band in (table or {}).items():
            dx, dy = shifts.get(faces.get(name), (0, 0))
            if not isinstance(band, dict) or not (dx or dy):
                continue

            def translated(rect):
                return [round(value + offset, 6) for value, offset in zip(rect, (dx, dy, dx, dy))]

            if band.get("rect_um"):
                band["rect_um"] = translated(band["rect_um"])
            if band.get("rects_um"):
                band["rects_um"] = [translated(rect) for rect in band["rects_um"]]


def price_crossing_stations(base, candidate, path=None):
    """Add every inserted FT stage to each crossing lane's existing price."""
    added = {}
    for name, leaf in candidate["partition_types"].items():
        baseline = base["partition_types"].get(name, {})
        before = {slot["name"]: slot["stations"] for slot in baseline.get("ft_slots") or ()}
        for slot in leaf.get("ft_slots") or ():
            delta = slot["stations"] - before.get(slot["name"], slot["stations"])
            if delta:
                added[name, slot["name"]] = delta
    table = (candidate.get("latency") or {}).get("lanes") or {}
    if not added or not table:
        return {}
    plan = schema.Plan(candidate, path)
    priced = {}
    for lane, row in table.items():
        if lane not in plan.lanes:
            continue
        extra = sum(added.get((plan.parts[part]["type"], slot), 0)
                    for part, slot, _, _ in plan.lane_crossings(lane))
        if extra:
            reprice_lane(row, extra, 1)
            if "word_cycles" in row:
                row["word_cycles"] += extra
            priced[lane] = extra
    return priced


def apply(raw, types, width=WIDTH_UM, path=None):
    """Grow each side independently and emit explicit station sites."""
    if not math.isfinite(width) or width <= 2:
        raise ValueError("band width must be finite and greater than 2 um")
    names = [
        name
        for name, leaf in raw["partition_types"].items()
        if re.search(types, name) and leaf.get("ft_slots") and not leaf.get("hard")
    ]
    if not names:
        raise ValueError(f"no feed-through leaf matches {types!r}")
    candidate = copy.deepcopy(raw)
    report = {}
    intended_drops = []
    for name in names:
        leaf = candidate["partition_types"][name]
        before = leaf["outline_um"]
        mode = leaf_grow.FT_MODE[0]
        try:
            leaf_grow.FT_MODE[0] = True
            growth = ft_band.grow(leaf, width)
        finally:
            leaf_grow.FT_MODE[0] = mode
        if ft_band.usable_sides(leaf, width) != ft_band.SIDES:
            raise ValueError(f"{name}: insufficient perimeter depth after growth")
        rebase_landing_bands(leaf, before)
        leaf["ft_band"]["allow_long_hops"] = True
        report[name] = {"before_um": before, "outline_um": leaf["outline_um"], "growth_um": growth}
        if any(growth.values()):
            # Mirrored instances measure local face windows from their far edge.
            # Move the lower-left origin by the matching outline delta so their
            # existing parent pin windows retain the same tangential coordinates.
            dw, dh = (new - old for new, old in zip(leaf["outline_um"], before))
            for part in candidate.get("partitions", ()):
                if part["type"] != name:
                    continue
                orient = part.get("orient", "R0")
                x, y = part["origin_um"]
                part["origin_um"] = [
                    round(x - (dw if orient in ("MY", "R180") else 0), 4),
                    round(y - (dh if orient in ("MX", "R180") else 0), 4),
                ]
            anchored = ((leaf.get("clock") or {}).get("reset_tree_anchor") or {}).get("relays") or {}
            if anchored:
                # START and local-reset copies use plain relays, one stage
                # before the terminal reset cohort.
                reset = leaf.setdefault("reset", {})
                minimum = max(item["depth"] for item in anchored.values()) + 1
                reset["wavefront_min_depth"] = max(reset.get("wavefront_min_depth", 0), minimum)
                report[name]["reset_min_depth"] = reset["wavefront_min_depth"]
            for key in ("tap_offset", "tap_window"):
                per_port = ((candidate.get("clock") or {}).get(key) or {}).get("per_port_ps") or {}
                if name in per_port:
                    del per_port[name]
                    intended_drops.append(f"DROP clock.{key}.per_port_ps.{name}")
    leaf_grow.retap_plan(candidate, path, names)
    model = schema.Plan(candidate, path)
    for name in names:
        slots, ledger = ft_band.band_type(model, name, model.types[name])
        refused = [f"{row['slot']}: {row['reason']}" for row in ledger if row["form"] != "band"]
        if refused:
            raise ValueError(f"{name}: " + ", ".join(refused))
        leaf = candidate["partition_types"][name]
        leaf["ft_slots"] = slots
        del leaf["ft_band"]
        report[name]["slots"] = ledger
    prices = price_crossing_stations(raw, candidate, path)
    if prices:
        report["lane_cycles_added"] = prices
    if intended_drops:
        report["intended_drops"] = intended_drops
    return candidate, report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("report", type=Path)
    parser.add_argument("--types", required=True)
    parser.add_argument("--width", type=float, default=WIDTH_UM)
    args = parser.parse_args()
    candidate, report = apply(json.loads(args.plan.read_text()), args.types, args.width, args.plan)
    args.out.write_text(json.dumps(candidate, separators=(",", ":")) + "\n")
    args.report.write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
