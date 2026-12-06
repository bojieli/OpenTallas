"""Bind the original archived module name to the exact name in the QC parent."""
import json
from pathlib import Path
import re
import sys

source, destination = map(Path, sys.argv[1:3])
master = sys.argv[3]
stats = json.loads((source / "ilm.json").read_text())
original = stats["module"]
verilog = (source / "6_final.v").read_text()
spef = (source / "6_final.spef").read_text()
verilog, modules = re.subn(rf"(?m)^module {re.escape(original)} \(", f"module {master} (", verilog)
spef, designs = re.subn(rf'(?m)^\*DESIGN "{re.escape(original)}"$', f'*DESIGN "{master}"', spef)
if (modules, designs) != (1, 1):
    raise ValueError(f"Expected exactly one Verilog module and SPEF design of {original}")
stats["source_module"] = original
stats["module"] = master
for name, contents in (("6_final.v", verilog), ("6_final.spef", spef),
                       ("source_ilm.json", json.dumps(stats, indent=1) + "\n")):
    out = destination / name
    if out.is_file():
        if out.read_text() != contents:
            raise ValueError(f"Already rebound to other inputs: {out}")
    else:
        with out.open("x") as stream:
            stream.write(contents)
