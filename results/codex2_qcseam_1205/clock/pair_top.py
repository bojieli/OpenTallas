"""Build a named parent cluster, retaining available forwarded clock drivers transitively."""
import json
from pathlib import Path
import re
import sys
source, output, *endpoints = sys.argv[1:]
text = Path(source).read_text()
blocks = {m[2]: m[0] for m in re.finditer(r"^    (\S+) (\S+) \(\n.*?\n    \);", text, re.M | re.S)}
drivers = {}
for instance, block in blocks.items():
    for pin, net in re.findall(r"\.(fclk_out\w*)\(([^)]*)\)", block):
        if net in drivers:
            raise ValueError(f"{net} has two forward-clock drivers")
        drivers[net] = instance
members = set(endpoints)
todo = list(members)
omitted = {}
while todo:
    instance = todo.pop()
    block = blocks[instance]
    for pin, net in re.findall(r"\.(fclk_in\w*)\(([^)]*)\)", block):
        if net == "clk" or net not in drivers:
            omitted[f"{instance}/{pin}"] = net
            blocks[instance] = blocks[instance].replace(f".{pin}({net})", f".{pin}()")
        elif drivers[net] not in members:
            members.add(drivers[net])
            todo.append(drivers[net])
body = [blocks[i] for i in sorted(members)]
used = {n for b in body for n in re.findall(r"\.[^(\s]+\(([^)]*)\)", b)}
wires = [s for s in text.splitlines() if s.startswith("    wire ") and s.split()[-1].rstrip(";") in used]
dest = Path(output)
dest.write_text("\n".join([text[:text.index("\n    wire ")], *wires, *body, "endmodule", ""]))
dest.with_suffix(".coverage.json").write_text(json.dumps(dict(members=sorted(members), missing_forward_clock=omitted), indent=2)+"\n")
