"""Solve integer noninverting delay counts on t13 recovered-clock branches.

Start and end clock group labels come from the routed pair census. Results
predict only the dumped internal pairs incident on a recovered-clock group.
Actual ECO clocks and data must be checked again after routing and extraction.
"""
import argparse
import math
import re
from pathlib import Path


def clock_group(driver):
    match = re.search(r"(rck_r\d+(?:_regs)?|clk_t\d+)$", driver)
    return match.group(1) if match else driver


def instance(pin):
    return pin.rsplit("/", 1)[0]


def load_constraints(directory):
    constraints = {}
    for corner, mode, gate, step in [("TT", "max", -42, 21), ("FF", "min", 0, 16)]:
        sinks = {}
        with (directory / f"sinks_{corner}.tsv").open() as rows:
            for row in rows:
                pin, driver, *_ = row.rstrip().split("\t")
                sinks[instance(pin)] = clock_group(driver)
        with (directory / f"pairs_{corner}_{mode}.tsv").open() as rows:
            for row in rows:
                start, end, slack = row.rstrip().split("\t")[:3]
                if "/" not in start or "/" not in end:
                    continue
                launch = sinks.get(instance(start), "FIXED")
                capture = sinks.get(instance(end), "FIXED")
                if not (launch.startswith("rck_r") or capture.startswith("rck_r")):
                    continue
                source, dest = (launch, capture) if corner == "TT" else (capture, launch)
                key = (source, dest, gate, step)
                constraints[key] = min(float(slack), constraints.get(key, math.inf))
    if not constraints:
        raise ValueError("no recovered-clock constraints found")
    return constraints


def solve(constraints, margin):
    edges = [(source, dest, math.ceil((gate + margin - slack) / step))
             for (source, dest, gate, step), slack in constraints.items()]
    shifts = {node: 0 for source, dest, _ in edges for node in (source, dest)}
    for _ in shifts:
        changed = False
        for source, dest, count in edges:
            lower = shifts[source] + count
            if shifts[dest] < lower:
                shifts[dest] = lower
                changed = True
        if not changed:
            if shifts.get("FIXED", 0):
                raise ValueError("solution requires moving an unresolved clock group")
            return shifts
    raise ValueError("positive cycle in requested timing bounds")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("census", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--margin", type=float, default=12)
    args = parser.parse_args()
    shifts = solve(load_constraints(args.census), args.margin)
    with args.output.open("x") as out:
        for group, count in sorted(shifts.items()):
            if count == 0:
                continue
            target = f"clkbuf_0_{group}" if group.startswith(("rck_r", "clk_t")) else group
            cells = ",".join(["BUFx4_ASAP7_75t_R"] * count)
            out.write(f"CK\t{target}\tA\t{cells}\n")


if __name__ == "__main__":
    main()
