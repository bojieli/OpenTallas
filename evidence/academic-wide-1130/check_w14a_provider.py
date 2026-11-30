#!/usr/bin/env python3
"""Inventory landed HEAD turn-pair root taps, forwarded wiring, and provider output names."""
import argparse
import hashlib
import json
import pathlib
import re


def document(path):
    content = path.read_bytes()
    return content.decode(), {
        "path": str(path),
        "sha256": hashlib.sha256(content).hexdigest(),
    }


def instance(top, name):
    match = re.search(rf"(?ms)^\s*ot_s81hd_turn_[ab]\s+{name}\s*\((.*?)\);", top)
    if match is None:
        raise ValueError(f"landed top has no {name} instance")
    return dict(re.findall(r"(?m)^\s*\.(\w+)\(([^()]*)\),?\s*$", match[1]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--landed-top", type=pathlib.Path, required=True)
    parser.add_argument("--provider", type=pathlib.Path, required=True)
    parser.add_argument("--launch-netlist", type=pathlib.Path, required=True)
    args = parser.parse_args()

    top, top_info = document(args.landed_top)
    provider, provider_info = document(args.provider)
    launch_netlist, launch_view = document(args.launch_netlist)
    launch, capture = [instance(top, name) for name in ("turnE0a", "turnE0b")]
    edges = [
        ("t_o", "t_i"), ("fclk_out_t_o", "fclk_in_t_i"),
        ("cland_fstart_out_t_o", "cland_fstart_in_t_i"),
        ("cland_up_ready_t_o", "cland_dn_ready_t_i"),
        ("cland_up_fault_t_o", "cland_dn_fault_t_i"),
    ]
    shared = {}
    for source, sink in edges:
        if launch[source] != capture[sink]:
            raise ValueError(f"landed top breaks {source} -> {sink}")
        shared[f"{source} -> {sink}"] = launch[source]
    payload = re.search(rf"(?m)^\s*wire\s+\[(\d+):(\d+)\]\s+{re.escape(launch['t_o'])}\b", top)
    if payload is None:
        raise ValueError("landed top does not declare full data+epoch width")
    provider_info["module"] = re.search(r"(?m)^module\s+(\w+)", provider).group(1)
    providers = set(re.findall(r"(?m)^\s*output\s+(t_turnE0[ab]__clk(?:_t\d+)?);", provider))
    endpoints = {}
    for name, pins in [("turnE0a", launch), ("turnE0b", capture)]:
        required = {p for p in pins if re.fullmatch(r"clk(?:_t\d+)?", p)}
        present = {p.split("__", 1)[1] for p in providers if p.startswith(f"t_{name}__")}
        endpoints[name] = {
            "required": sorted(required),
            "present": sorted(present),
            "missing": sorted(required - present),
            "extra": sorted(present - required),
        }
    missing_loads = {}
    for root in endpoints["turnE0a"]["missing"]:
        missing_loads[root] = re.findall(
            rf"(?m)^\s*(\S+\s+\S+)\s+\(\.\w+\({re.escape(root)}\)", launch_netlist
        )
    report = {
        "landed_top": top_info,
        "provider": provider_info,
        "launch_view": launch_view,
        "physical_data_and_epoch_bits": abs(int(payload[1]) - int(payload[2])) + 1,
        "shared_wires": shared,
        "endpoints": endpoints,
        "launch_missing_root_direct_instances": missing_loads,
        "coverage_only": True,
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
