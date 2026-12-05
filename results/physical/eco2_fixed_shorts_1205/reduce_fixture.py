"""Build the small differential test from a post-ECO OpenROAD text DEF."""
import argparse
import re
from pathlib import Path


def read_records(def_path, section, names):
    records = {}
    active = False
    current = None
    with def_path.open() as src:
        for line in src:
            if not active:
                active = line.startswith(section + " ")
                continue
            if line.startswith("END " + section):
                break
            fields = line.lstrip().split(None, 2)
            if fields and fields[0] == "-":
                current = fields[1] if fields[1] in names else None
                if current:
                    records[current] = []
            if current:
                records[current].append(line.rstrip() + "\n")
    if names != records.keys():
        raise ValueError(f"{section} entries missing: {names - records.keys()}")
    return {name: "".join(lines) for name, lines in records.items()}


def serialize(section, records):
    return f"{section} {len(records)} ;\n" + "".join(records.values()) + f"END {section}\n"


def reduce_def(source, destination):
    names = set(
        "clknet_leaf_16_clk_t127 net1706 net107931 clknet_leaf_18_clk_t7 net103568 "
        "clknet_leaf_27_clk_t38 u_bound.u_r8b_strap_r8pad_u_xh0_a_d/net62258 "
        "clknet_leaf_31_clk_t33 u_bound.u_r8b_strap_r8pad_u_xh0_a_d/_6271_ "
        "clknet_leaf_6_clk_t33 net868".split()
    )
    nets = read_records(source, "NETS", names)
    instances, pins = set(), set()
    for entry in nets.values():
        for instance, pin in re.findall(r"\( (\S+) (\S+) \)", entry.split("+", 1)[0]):
            if instance == "PIN":
                pins.add(pin)
            else:
                instances.add(instance)
    components = read_records(source, "COMPONENTS", instances)
    terminals = read_records(source, "PINS", pins)
    with source.open() as src, destination.open("w") as out:
        for line in src:
            if line.startswith("COMPONENTS "):
                break
            if not line.startswith("ROW "):
                out.write(line.rstrip() + "\n")
        out.write(serialize("COMPONENTS", components))
        out.write(serialize("PINS", terminals))
        out.write(serialize("NETS", nets))
        out.write("END DESIGN\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("full_def", type=Path)
    parser.add_argument("output_def", type=Path)
    args = parser.parse_args()
    reduce_def(args.full_def, args.output_def)
