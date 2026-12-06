"""Inventory missing SPEF clock drivers and their visible top-level sinks."""
import json
import re
from collections import defaultdict
from pathlib import Path

root = Path(__file__).resolve().parent
source = root / "model"
log = (root / "TT/sta.log").read_text()
warnings = set(re.findall(
    r"Warning 1648: (\S+/stitch/\S+\.core\.spef) line (\d+), instance (\w+):Y not found\.",
    log,
))
if not warnings:
    raise ValueError("No missing-driver warnings found")
by_spef = defaultdict(set)
for path, line, driver in warnings:
    by_spef[Path(path)].add((int(line), driver))
missing = {}
for path, refs in by_spef.items():
    name = path.name.removesuffix(".core.spef")
    want = dict(refs)
    symbols = {}
    ends = {}
    with path.open() as file:
        net = None
        for line_number, line in enumerate(file, 1):
            if line.startswith("*D_NET "):
                net = line.split()[1]
            elif net is None and re.match(r"^\*\d+ ", line):
                key, value = line.split()
                symbols[key] = value
            if line_number in want:
                port = symbols[net]
                cells = re.findall(r"\*\d+:Y", line)
                if not any(symbols.get(x[:-2]) == want[line_number] for x in cells):
                    raise ValueError((path.name, line_number, line))
                ends[port] = want[line_number]
            if line_number >= max(want):
                break
    missing[name] = ends

wire_ports = defaultdict(list)
outputs = {}
connect = re.compile(r"\.(\w+)\((l_\w+)\[0\]\)")
with (source / "die_top_ctree.v").open() as file:
    for line in file:
        if not line.startswith("  "):
            continue
        match = re.match(r"^  (\w+) (\w+) \(", line)
        if match is None or not line.rstrip().endswith(");"):
            continue
        master, instance = match.groups()
        for port, wire in connect.findall(line):
            wire_ports[wire].append((instance, port))
            if master in missing and f"{port}[0]" in missing[master]:
                outputs[(instance, port)] = (master, wire)
targets = json.loads((root / "inherited/integrate/reset125/targets.json").read_text())
direct_matches = []
records = []
for (inst, port), (master, wire) in sorted(outputs.items()):
    sinks = [(receiver, pin) for receiver, pin in wire_ports[wire]
             if (receiver, pin) != (inst, port)]
    groups = sorted(
        group for group in targets for receiver, pin in sinks
        if group.startswith(f"{inst}->{receiver}/")
        and group.split("/", 1)[1] == pin.removeprefix("fclk_in_")
    )
    direct_matches.extend(groups)
    records.append(dict(master=master, instance=inst, port=port,
                        missing_cell=missing[master][f"{port}[0]"], sinks=sinks,
                        directly_matching_target_groups=groups))
print(json.dumps(dict(unique_warnings=len(warnings), drivers=records,
                      direct_matches=sorted(set(direct_matches))), indent=2))
