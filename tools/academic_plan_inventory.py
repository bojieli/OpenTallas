#!/usr/bin/env python3
"""Reproduce the four-die hierarchy and data-interface inventory from pinned plans."""
import argparse
import hashlib
import json
import statistics
from collections import Counter
from pathlib import Path

DIES = ("s81", "s81_head", "qwen_compute", "qwen_kvsys")


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def inventory(plan):
    types = plan["partition_types"]
    placements = {entry["name"]: entry["type"] for entry in plan["partitions"]}
    placement_counts = Counter(placements.values())
    direct_child_counts = {kind: len(row.get("hard_cores", [])) for kind, row in types.items()}
    lane_by_port = {}
    for lane in plan["lanes"]:
        for port in lane["ports"]:
            lane_by_port.setdefault(port, []).append(lane["id"])
    data_rows = []
    for row in plan["ports"]:
        if row.get("kind") != "data":
            continue
        source, sink = row["src"], row["dst"]
        if source["part"] not in placements or sink["part"] not in placements:
            continue
        data_rows.append(
            {
                "id": row["id"],
                "width_bits": row["width"],
                "source": source,
                "source_type": placements[source["part"]],
                "sink": sink,
                "sink_type": placements[sink["part"]],
                "lanes": sorted(lane_by_port.get(row["id"], [])),
            }
        )
    data_rows.sort(key=lambda row: (-row["width_bits"], row["id"]))
    types_summary = {
        kind: {"placements": count, "direct_children_per_placement": direct_child_counts[kind]}
        for kind, count in sorted(placement_counts.items())
    }
    width_histogram = Counter(row["width_bits"] for row in data_rows)
    return {
        "period_ps": plan["die"]["period_ps"],
        "outline_um": plan["die"]["outline_um"],
        "partition_placements": len(placements),
        "partition_type_definitions": len(types),
        "partition_types_used": len(placement_counts),
        "direct_hard_core_placements": sum(
            count * direct_child_counts[kind] for kind, count in placement_counts.items()
        ),
        "planned_logical_lanes": len(plan["lanes"]),
        "planned_port_rows": len(plan["ports"]),
        "internal_data_port_rows": len(data_rows),
        "median_internal_data_row_bits": statistics.median(width_histogram.elements()),
        "max_internal_data_row_bits": data_rows[0]["width_bits"],
        "widest_internal_data_rows": data_rows[:12],
        "internal_data_width_histogram": dict(sorted(width_histogram.items())),
        "types": types_summary,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kit_wave", type=Path, help="pinned kit_wave.json bytes")
    parser.add_argument("plans", type=Path, help="directory with one <die>.json for each die")
    args = parser.parse_args()
    wave_bytes = args.kit_wave.read_bytes()
    wave = json.loads(wave_bytes)["dies"]
    result = {"kit_wave_sha256": sha256(wave_bytes), "dies": {}}
    for die in DIES:
        record = wave[die]
        plan_bytes = (args.plans / f"{die}.json").read_bytes()
        digest = sha256(plan_bytes)
        if digest != record["plan_sha256"]:
            parser.error(f"{die} plan hash {digest} != wave hash {record['plan_sha256']}")
        plan = json.loads(plan_bytes)
        if plan["die"]["name"] != die:
            parser.error(f"{die} plan declares die {plan['die']['name']}")
        result["dies"][die] = {
            "event": record["event"],
            "plan_sha256": digest,
            "plan_path": record["plan"],
            **inventory(plan),
        }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
