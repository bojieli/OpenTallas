"""Restore separate physical clock nets when a routed port and net share a name."""
import argparse
from collections import Counter
from contextlib import contextmanager
import json
from pathlib import Path
import re
import subprocess


@contextmanager
def read_zstd(path):
    with subprocess.Popen(["zstdcat", str(path)], stdout=subprocess.PIPE, text=True) as proc:
        yield proc.stdout
        if proc.wait():
            raise ValueError(f"Cannot decompress {path}")


def def_bindings(path, names):
    """Read both the real BTerm binding and the pre-buffer driver's net binding."""
    pins, internal = {}, {}
    pattern = re.compile(r"^\s*- (\S+) (.*)$")
    with read_zstd(path) as lines:
        for line in lines:
            match = pattern.match(line)
            if not match or match[1] not in names:
                continue
            port, rest = match.groups()
            if rest.startswith("+ NET "):
                pins[port] = rest.split()[2]
            elif re.search(rf"\( {re.escape(names[port])} Y \)", rest):
                if "( PIN " in rest:
                    raise ValueError(f"Internal clock net also has physical pin {port}")
                internal[port] = True
    if set(pins) != set(names) or set(internal) != set(names):
        raise ValueError(f"DEF provenance missing: pins={pins}, internal={internal}")
    if any(port == net or not net.startswith("ot_fwb_n_") for port, net in pins.items()):
        raise ValueError(f"Unexpected physical output binding {pins}")
    return pins


def normalize_verilog(src, dst, bindings, renamed):
    aliases, cell_pins = Counter(), Counter()
    names = "|".join(map(re.escape, bindings))
    port_alias = re.compile(rf"^\s*assign ({names})\s*=\s*(\w+)\s*;\s*$")
    pin_ref = re.compile(rf"\(\s*({names})\s*\)")
    with src.open() as before, dst.open("x") as after:
        for line in before:
            match = port_alias.match(line)
            if match:
                port, output = match.groups()
                if output != bindings[port]:
                    raise ValueError(f"DEF/Verilog output mismatch for {port}: {output}")
                aliases[port] += 1
            elif "." in line and "(" in line:
                def patch(match):
                    port = match[1]
                    cell_pins[port] += 1
                    return f"({renamed[port]})"
                line = pin_ref.sub(patch, line)
            if line.strip() == "endmodule":
                for net in renamed.values():
                    after.write(f"  wire {net};\n")
            after.write(line)
    if dict(aliases) != dict.fromkeys(bindings, 1) or dict(cell_pins) != dict.fromkeys(bindings, 2):
        raise ValueError(f"Unexpected alias or cell pin counts {aliases} {cell_pins}")


def normalize_spef(src, dst, renamed):
    changed = Counter()
    in_map = False
    with read_zstd(src) as before, dst.open("x") as after:
        for line in before:
            if line.startswith("*NAME_MAP"):
                in_map = True
            elif line.startswith(("*PORTS", "*D_NET")):
                in_map = False
            elif in_map and line.startswith("*") and line[1:2].isdigit():
                fields = line.split()
                if len(fields) == 2 and fields[1] in renamed:
                    name = fields[1]
                    line = f"{fields[0]} {renamed[name]}\n"
                    changed[name] += 1
            after.write(line)
    if dict(changed) != dict.fromkeys(renamed, 1):
        raise ValueError(f"Unexpected SPEF name-map counts {changed}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("audit", type=Path)
    parser.add_argument("master")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    drivers = {
        row["port"] + "[0]": row["missing_cell"]
        for row in json.loads(args.audit.read_text())["drivers"]
        if row["master"] == args.master
    }
    if not drivers:
        raise ValueError(f"No routed input bindings for {args.master}")
    bindings = def_bindings(args.input / "6_final.def.zst", drivers)
    renamed = {port: f"ot_physical_internal_{port.removesuffix('[0]')}" for port in drivers}
    args.output.mkdir()
    normalize_verilog(args.input / "6_final.v", args.output / "6_final.v", bindings, renamed)
    normalize_spef(args.input / "6_final.spef.zst", args.output / "6_final.spef", renamed)
    print(json.dumps({"master": args.master, "port_nets": bindings, "renamed": renamed}, indent=2))


if __name__ == "__main__":
    main()
