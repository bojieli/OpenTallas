#!/usr/bin/env python3
"""Build reviewable, zero-cycle relay-seat candidates from a pinned placed scan.

Run the kit geometry check with OT_PLACED_RELAY_EVIDENCE=1 to stamp
placed_scan_rows.json with the checkpoint and runtime pin. Use the matching kit
plan, bound wrapper, .kw_inputs.json and pin views. Each candidate is a separate apply_ops document: evaluate one at a
time against the recorded plan hash, then run placement, timing and route gates.
"""

import argparse
import json
import math
import re
import sys
from collections import ChainMap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "autopilot"))
import placed_scan as placed  # noqa: E402
import relay_seat_reach as relay  # noqa: E402
import ring_hop_census as ring  # noqa: E402
from adv_hop_gap import Pins  # noqa: E402


CONTROL = re.compile(r"(?:^|[:>._/])(?:clk|clock|rst|reset|arst|srst|xrl)(?:[._/]|n\b|_|\d|$)", re.I)
FLOP_SUFFIX = re.compile(r"\$_[A-Za-z0-9_]*$")


def cell_name(name):
    """Only the explicit bound prefix, hierarchy separator and cell suffix may vary."""
    clean = FLOP_SUFFIX.sub("", name.replace("\\", "")).replace("/", ".")
    return clean.removeprefix("u_bound.")


def pointer(token):
    return token.replace("~", "~0").replace("/", "~1")


def geometry_obstacles(geom, cells):
    outline, fixed, dffs = None, set(), set()
    with geom.open() as stream:
        for line in stream:
            fields = line.rstrip("\n").split("\t")
            if fields[0] == "D":
                outline = tuple(map(float, fields[1:]))
            elif fields[0] == "Q" and fields[2] in {"FIRM", "LOCKED", "COVER", "FIXED"}:
                fixed.add(fields[1])
            elif fields[0] == "C" and fields[2] == "S" and "DFF" in fields[3]:
                dffs.add(fields[1])
    return outline, fixed, dffs, [c[1:5] for c in cells.values() if c[0] == "M"]


def bank_identity(keys, ids, inverse_names):
    """Require a one-to-one exact flop match for every bit of the declared bank."""
    matched = {}
    for key in keys:
        possible = inverse_names.get(cell_name(key), [])
        if len(possible) != 1:
            return None
        cid = possible[0]
        if cid not in ids or cid in matched:
            return None
        matched[cid] = key
    return matched if ids == matched.keys() else None


def bank_boxes(cells, matched, sites, dx, dy):
    boxes = {}
    for cid, key in matched.items():
        c = cells[cid]
        x, y = [round(s + d, 3) for s, d in zip(sites[key], (dx, dy))]
        boxes[cid] = (x, y, x + c[3] - c[1], y + c[4] - c[2])
    return boxes


def overlap(box, other):
    return min(box[2], other[2]) - max(box[0], other[0]) > 1e-8 and min(box[3], other[3]) - max(box[1], other[1]) > 1e-8


def projected_max(cells, ports, links, boxes):
    moved = {cid: ("S", *box, cells[cid][5]) for cid, box in boxes.items()}
    # ChainMap avoids copying the often large geometry dictionary for each trial.
    projection = ChainMap(moved, cells)
    return max(ring.man(*placed.leg(projection, ports, source, end)) for source, end in links)


def pin_inputs(type_plan, bases):
    pins = Pins(None, None, None)
    pins.bases = bases
    inputs = {}
    for core in type_plan.get("hard_cores") or []:
        name = core.get("pins_file")
        if not name or name in inputs:
            continue
        path = next((Path(base) / name for base in bases if (Path(base) / name).is_file()), None)
        if path:
            inputs[name] = placed.sha256_file(path)
    return pins, inputs


def candidate_for(
    type_name, type_plan, report_row, group, links, design, graph, geometry, inverse_names,
):
    cells, ports, fixed, macro_boxes = geometry
    nodes = [cell_name(name).split(".", 1)[0] for name in group]
    source, end = nodes
    seats = type_plan.get("relay_sites") or {}
    if source == end or not any(node in graph["regs"] and node in graph["seats"] for node in nodes):
        return "NO_EXISTING_RELAY_ON_LEG", []
    if CONTROL.search(report_row["conn"]):
        return "CONTROL_PATH", []

    direct = [leg for leg in design["fixed_legs"]
              if leg[0].rsplit(".", 1)[0] == source and leg[1].rsplit(".", 1)[0] == end]
    if len(direct) != 1:
        return "NO_UNIQUE_FIXED_WRAPPER_LEG", []
    # Bind both ends. A normalized scan group alone cannot identify a placed bit or macro instance.
    banks = {}
    for index, node in enumerate(nodes):
        ids = {edge[index][1:] for edge in links if edge[index].startswith("i")}
        if node in graph["hard"]:
            if len(ids) != 1 or any(cells[cid][0] != "M" or cell_name(cells[cid][5]) != node for cid in ids):
                return "NO_UNIQUE_FIXED_WRAPPER_LEG", []
        elif node in graph["regs"] and node in graph["seats"]:
            keys = [key for key in seats if cell_name(key).split(".", 1)[0] == node]
            matched = bank_identity(keys, ids, inverse_names)
            if not matched:
                return "BANK_IDENTITY_UNPROVEN", []
            banks[node] = matched
        else:
            return "NO_UNIQUE_FIXED_WRAPPER_LEG", []

    options, reasons = [], set()
    for node, matched in banks.items():
        ids = set(matched)
        keys = set(matched.values())
        constraints = relay.constraints(graph, node, require_complete=True)
        if not constraints:
            reasons.add("INCOMPLETE_WRAPPER_NEIGHBORS")
            continue
        boxes = relay.core_boxes(type_plan) + macro_boxes + [cells[cid][1:5] for cid in fixed - ids if cid in cells]
        others = [xy for key, xy in seats.items() if key not in keys] + list(relay.station_sites(type_plan))

        def projected(dx, dy):
            trial = bank_boxes(cells, matched, seats, dx, dy)
            packed = list(trial.values())
            for index, box in enumerate(packed):
                if any(overlap(box, obstacle) for obstacle in boxes):
                    return False
                if any(overlap(box, other) for other in packed[:index]):
                    return False
            return projected_max(cells, ports, links, trial) <= relay.REACH

        before, result = relay.find_reseat(type_plan["outline_um"], [seats[k] for k in sorted(keys)],
                                           constraints, boxes, others, extra_check=projected)
        if result is None:
            reasons.add("NO_LEGAL_ZERO_CYCLE_SEAT")
            continue
        after, dx, dy = result
        trial = bank_boxes(cells, matched, seats, dx, dy)
        replacement = seats | {key: list(trial[cid][:2]) for cid, key in matched.items()}
        options.append({
            "relay": node, "cycles_added": 0, "matched_bits": len(matched), "placed_group": report_row["conn"],
            "wrapper_leg": direct[0][:2], "placed_before_um": round(projected_max(cells, ports, links, {}), 2),
            "projected_after_um": round(projected_max(cells, ports, links, trial), 2),
            "plan_before_um": round(before, 2), "plan_after_um": round(after, 2),
            "ops": [{"op": "replace", "path": f"/partition_types/{pointer(type_name)}/relay_sites",
                     "old": seats, "value": replacement}],
        })
    return ("CANDIDATE" if options else ",".join(sorted(reasons))), options


def build(args):
    if not re.fullmatch(r"[0-9a-f]{40}", args.source_commit):
        raise ValueError("--source-commit must be a full Git commit ID")
    payload = json.loads(args.rows.read_text())
    if payload["type"] != args.type:
        raise ValueError("placed rows do not match the requested exact type")
    input_names = ("plan", "geom", "rows", "wrapper", "checkpoint", "runtime_pin", "kit_inputs")
    inputs = {name: placed.sha256_file(getattr(args, name)) for name in input_names}
    for name in ("plan", "geom", "checkpoint", "runtime_pin"):
        if payload.get(f"{name}_sha256") != inputs[name]:
            raise ValueError(f"placed rows input hashes are absent or stale for {name}; regenerate from the exact kit")
    runtime = json.loads(args.runtime_pin.read_text())
    runtime_commit = runtime.get("sha", "")
    if not re.fullmatch(r"[0-9a-f]{40}", runtime_commit):
        raise ValueError("runtime pin is missing a full Git commit ID")
    kit = args.kit_inputs.resolve().parent
    if args.runtime_pin.resolve().parent != kit or not args.checkpoint.resolve().is_relative_to(kit):
        raise ValueError("inputs, runtime pin and checkpoint must belong to the same kit")
    relative_wrapper = args.wrapper.resolve().relative_to(kit).as_posix()
    manifest = json.loads(args.kit_inputs.read_text())
    if (manifest.get("schema") != "opentallas.kw_stage_resume.v1"
            or manifest.get("files", {}).get(relative_wrapper) != inputs["wrapper"]):
        raise ValueError("wrapper does not match the exact kit inputs manifest")
    limit, cycle, min_bits = payload["limit_um"], payload["cycle_um"], payload["min_bits"]
    if not (math.isfinite(cycle) and cycle >= limit == relay.REACH and isinstance(min_bits, int) and min_bits >= 1):
        raise ValueError(f"unsupported placed scan thresholds; plan reach is {relay.REACH:g} um")
    plan = json.loads(args.plan.read_text())
    type_plan = plan["partition_types"][args.type]
    row_defs = placed.plan_rows(args.plan, args.type)
    cells, ports, drivers = placed.load(args.geom)
    groups = [tuple(row["conn"].removeprefix("group:").split("->")) for row in payload["rows"]]
    witnesses = {group: [] for group in groups}
    stats = placed.scan(cells, ports, drivers, limit, cycle, witnesses=witnesses)
    if placed.derive_rows(placed.summarize(stats, row_defs, min_bits), limit) != payload["rows"]:
        raise ValueError("placed rows are not reproducible from the supplied exact inputs")
    report = {"schema_version": 1, "type": args.type, "source_commit": args.source_commit,
              "runtime_commit": runtime_commit, "inputs": inputs, "rows": [], "candidates": []}
    if not groups:
        return report

    outline, fixed, dffs, macro_boxes = geometry_obstacles(args.geom, cells)
    if outline is None or len(outline) != 4 or any(
        abs(a - b) > 1.0 for a, b in zip(outline, (0, 0, *type_plan["outline_um"]))
    ):
        raise ValueError("geometry is not in the plan type's local die frame")
    bases = list(args.pins_base) or [args.plan.parent]
    pins, pin_hashes = pin_inputs(type_plan, bases)
    report["inputs"]["pin_views"] = pin_hashes
    graph = {}
    design = ring.census(args.type, type_plan, args.wrapper, pins, graph)
    inverse_names = {}
    for cid in dffs:
        inverse_names.setdefault(cell_name(cells[cid][5]), []).append(cid)
    geometry = (cells, ports, fixed, macro_boxes)
    for row, group in zip(payload["rows"], groups):
        result, options = candidate_for(args.type, type_plan, row, group, witnesses[group],
                                        design, graph, geometry, inverse_names)
        report["rows"].append({"conn": row["conn"], "bits_over_reach": row["bits"], "disposition": result})
        report["candidates"].extend(options)
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("plan", "wrapper", "geom", "rows", "checkpoint", "runtime-pin", "kit-inputs", "out"):
        parser.add_argument(f"--{name}", type=Path, required=True)
    parser.add_argument("--pins-base", type=Path, action="append", default=[], help="pin search root, repeatable")
    parser.add_argument("--type", required=True)
    parser.add_argument("--source-commit", required=True, help="adopted design source revision from the attempt spec")
    args = parser.parse_args(argv)
    try:
        # A candidate report is immutable evidence. Exclusive creation avoids overwriting a prior verdict.
        report = build(args)
        with args.out.open("x") as stream:
            json.dump(report, stream, indent=2)
            stream.write("\n")
    except (ValueError, KeyError, OSError) as exc:
        parser.exit(2, f"placed relay candidate: {exc}\n")
    print(f"PLACED RELAY CANDIDATE type={args.type} candidates={len(report['candidates'])} rows={len(report['rows'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
