"""Check physical partition clock attachment without changing the routed OpenDB.

Run with OpenROAD's Python interpreter. The second argument is the matching
stock die_region_drt tools directory. JSON output is written to stdout.
"""

import collections
import json
import pathlib
import re
import sys

import odb

sys.path.insert(0, sys.argv[2])
import region_drt
import tiles

DIE_TAP = re.compile(r"t_(.+)__(clk(?:_[tc][0-9]+)?)")
LAYERS = tuple(f"M{i}" for i in range(1, 10))


def wire_groups(net):
    group, previous_via = 0, None
    for layer, box, kind, _ in region_drt.wire_shapes(odb, net, LAYERS):
        tag = None
        if kind == "via":
            center = (box[0] + box[2]) // 2, (box[1] + box[3]) // 2
            if center != previous_via:
                group += 1
                previous_via = center
            tag = ("V", group)
        yield layer, box, tag


def classify(tap, partition_pin):
    net = tap.getNet()
    if net is None:
        return "MISSING_PROVIDER_NET"
    if partition_pin is None:
        return "MISSING_PARTITION_TERMINAL"
    clock_boxes = tiles.pin_boxes(partition_pin)
    if not clock_boxes:
        return "MISSING_PARTITION_GEOMETRY"
    native = [tiles.bterm_boxes(term) for term in net.getBTerms()]
    native.extend(tiles.pin_boxes(term) for term in net.getITerms())
    # Re-add the ITerm only once when it is already on this logical net.
    already_bound = partition_pin.getNet() is not None
    if already_bound and partition_pin.getNet().getName() != net.getName():
        return "DIFFERENT_LOGICAL_NET"
    shapes = list(wire_groups(net))
    if tiles.components(shapes, [p for p in native if p]) != 1:
        return "PROVIDER_OPEN"
    if already_bound:
        return "BOUND_AND_ATTACHED"
    components = tiles.components(shapes, [p for p in native if p] + [clock_boxes])
    return "ATTACHED_IN_METAL_ONLY" if components == 1 else "MISSING_PHYSICAL_DROP"


def main():
    db = odb.dbDatabase.create()
    source = pathlib.Path(sys.argv[1])
    odb.read_db(db, str(source))
    block = db.getChip().getBlock()
    by_type = collections.defaultdict(collections.Counter)
    by_part = collections.defaultdict(collections.Counter)
    total = collections.Counter()
    failures = []
    core_clock_taps = {}
    for tap in block.getBTerms():
        match = DIE_TAP.fullmatch(tap.getName())
        if match is None:
            continue
        part, pin = match.groups()
        inst = block.findInst(part)
        master = inst.getMaster().getName() if inst is not None else "<missing>"
        terminal = inst.findITerm(pin) if inst is not None else None
        status = classify(tap, terminal)
        if "_c" in pin:
            core_clock_taps[tap.getName()] = status
        total[status] += 1
        by_type[master][status] += 1
        by_part[part][status] += 1
        if status not in ("BOUND_AND_ATTACHED", "ATTACHED_IN_METAL_ONLY"):
            failures.append({"tap": tap.getName(), "type": master, "status": status})
    if not total:
        raise ValueError("No stock partition clock stand-in names found")
    print(
        json.dumps(
            dict(
                source=str(source),
                status=total,
                by_type=by_type,
                by_partition=by_part,
                core_clock_taps=core_clock_taps,
                failures=sorted(failures, key=lambda row: row["tap"]),
            ),
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
