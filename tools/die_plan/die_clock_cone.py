"""Extract a loaded clock cone from die_clock.py structural Verilog and SPEF."""
import argparse
import json
from pathlib import Path
import re

CELL = re.compile(r"  (\w+) (\w+) \(\.A\((\w+)\)(?:, \.Y\((\w+)\))?\);\n")
PORT = re.compile(r"^  output (\w+);$", re.M)
INST = re.compile(r"^    \S+ (\w+) \(\n(.*?)\n    \);", re.M | re.S)


def extract(tree, top, out):
    source = (tree / "ctree.v").read_text()
    outputs = set(PORT.findall(source))
    selected = set()
    for inst, body in INST.findall(top.read_text()):
        for pin in re.findall(r"\.(\w+)\(clk\)", body):
            tap = f"t_{inst}__{pin}"
            if tap in outputs:
                selected.add(tap)
            else:
                raise ValueError(f"missing tree output {tap}")
    if not selected:
        raise ValueError("no matching tap outputs")
    drivers = {}
    for line in source.splitlines(keepends=True):
        if line.startswith("  ") and not line.lstrip().startswith(("wire ", "output ", "input ")):
            cell = CELL.fullmatch(line)
            if not cell:
                raise ValueError(f"unexpected clock cell: {line}")
            if cell[4]:
                if cell[4] in drivers:
                    raise ValueError(f"multiply driven net {cell[4]}")
                drivers[cell[4]] = cell[3]
    nets = {"root"}
    for net in selected:
        visited = set()
        while net not in nets:
            if net in visited:
                raise ValueError(f"cycle on {net}")
            visited.add(net)
            net = drivers[net]
        nets.update(visited)
    out.mkdir(parents=True, exist_ok=False)
    with (out / "ctree.v").open("w") as v:
        v.write("module die_ctree (root, " + ", ".join(sorted(selected)) + ");\n  input root;\n")
        for p in sorted(selected):
            v.write(f"  output {p};\n")
        for w in sorted(nets - selected - {"root"}):
            v.write(f"  wire {w};\n")
        paths = loads = 0
        for cell in CELL.finditer(source):
            if cell[3] in nets:
                if cell[4] in nets:
                    v.write(cell[0])
                    paths += 1
                else:
                    v.write(f"  {cell[1]} {cell[2]} (.A({cell[3]}));\n")
                    loads += 1
        v.write("endmodule\n")
    seen = set()
    keep = True
    with (tree / "ctree.spef").open() as src, (out / "ctree.spef").open("w") as dest:
        for line in src:
            if line.startswith("*D_NET "):
                net = line.split()[1]
                keep = net in nets
                if keep:
                    seen.add(net)
            if keep:
                dest.write(line)
    if seen != nets:
        raise ValueError(f"missing SPEF nets {sorted(nets-seen)[:10]}")
    print(json.dumps(dict(taps=len(selected), path_cells=paths, side_loads=loads, nets=len(nets))))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("tree", "top", "out"):
        p.add_argument(name, type=Path)
    extract(**vars(p.parse_args()))
