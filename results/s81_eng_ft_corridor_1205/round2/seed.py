"""Seed each FT0 unary chain along the line between its two legalized stations."""
import re

PATTERN = re.compile(r"^u_bound\.u_ft_ft0_o_(\d+)/q\[(\d+)\]\$_DFF")


def payload_key(inst):
    match = PATTERN.match(inst.getName().replace(chr(92), ""))
    if match and inst.getMaster().getName().startswith("DFF"):
        return tuple(map(int, match.groups()))
    return None


def spaced_locations(start, end, count):
    for index in range(1, count + 1):
        yield tuple(round(a + (b - a) * index / (count + 1))
                    for a, b in zip(start, end))


def trace(capture, expected):
    pin = capture.findITerm("D")
    reverse_chain = []
    visited = set()
    while True:
        net = pin.getNet()
        if not net or net.getId() in visited:
            raise ValueError(capture.getName())
        visited.add(net.getId())
        driver, = (t for t in net.getITerms()
                   if t.getIoType() == "OUTPUT" and t.getSigType() == "SIGNAL")
        source = driver.getInst()
        if payload_key(source) == expected:
            return source, list(reversed(reverse_chain))
        if not source.getMaster().getName().startswith(("BUF", "INV")):
            raise ValueError((capture.getName(), source.getName()))
        reverse_chain.append(source.getName())
        pin, = (t for t in source.getITerms()
                if t.getIoType() == "INPUT" and t.getSigType() == "SIGNAL")


def main():
    from openroad import Design, Tech
    tech = Tech()
    design = Design(tech)
    design.evalTclString("read_db input.odb")
    placements = {}
    paths = 0
    for inst in design.getBlock().getInsts():
        key = payload_key(inst)
        if key is None or key[0] == 0:
            continue
        source, cells = trace(inst, (key[0] - 1, key[1]))
        locations = spaced_locations(source.getLocation(), inst.getLocation(), len(cells))
        for name, xy in zip(cells, locations):
            if name in placements:
                raise ValueError(f"shared chain cell {name}")
            placements[name] = xy
        paths += 1
    if paths != 12312:
        raise ValueError(f"expected 12312 paths in FT0, traced {paths}")
    with open("seed.tcl", "w") as out:
        for name, (x, y) in placements.items():
            print("[$block findInst {" + name + "}] setLocation", x, y, file=out)
    print(f"Seeded {len(placements)} chain cells across {paths} FT0 paths")


if __name__ == "__main__":
    main()
