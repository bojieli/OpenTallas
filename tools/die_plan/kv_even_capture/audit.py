"""Check the logical endpoint mapping across the ea physical retiming.

Run with OpenROAD -python. The inserted input rank uses an inverting QN and an
inverter. This is a netlist connectivity audit, separate from sequential LEC.
"""
import collections
import functools
import json
import os

import odb


CLOCK_PORTS = {"clk", "clk_t1", "clk_t2", "clk_t3", "clk_c1", "clk_c2", "clk_c3", "clk_c4"}


def unary(master):
    return master.startswith(("BUF", "INV", "HB"))


def snapshot(filename, ingress):
    db = odb.dbDatabase.create()
    odb.read_db(db, filename)
    block = db.getChip().getBlock()
    drivers = {}
    endpoints = {}
    inventory = {}
    inputs = set()
    transparent = {}
    rank_clocks = {}
    guards = {}
    for port in block.getBTerms():
        name = port.getName()
        net = port.getNet().getName()
        if port.getIoType() == "INPUT":
            drivers[net] = ("port", name)
            inputs.add(name)
        elif port.getIoType() == "OUTPUT":
            endpoints[("port", name)] = net
    nonblock_area = 0
    for cell in block.getInsts():
        name = cell.getName()
        m = cell.getMaster()
        if not m.isBlock():
            nonblock_area += m.getWidth() * m.getHeight()
        master = m.getName()
        new_ff = ingress and name.startswith("ingress_ff_")
        lockup = ingress and name.startswith("rankhold_")
        if not (new_ff or lockup or unary(master)):
            inventory[name] = master
        pins = {}
        for pin in cell.getITerms():
            if pin.getSigType() in ("POWER", "GROUND"):
                continue
            term = pin.getMTerm().getName()
            net = pin.getNet()
            if net is None:
                if not (new_ff or lockup or unary(master)) and pin.getIoType() == "INPUT":
                    endpoints[(name, term)] = None
                continue
            net = net.getName()
            if pin.getIoType() == "OUTPUT":
                if net in drivers:
                    raise ValueError(f"multiple drivers at {net}")
                drivers[net] = (name, term)
            elif pin.getIoType() == "INPUT" and not (new_ff or lockup or unary(master)):
                endpoints[(name, term)] = net
            pins[term] = net
        if new_ff:
            assert master == "DFFHQNx1_ASAP7_75t_R"
            transparent[name] = (pins["D"], 1, 1)
            rank_clocks[name] = pins["CLK"]
        elif lockup:
            assert master == "DLLx1_ASAP7_75t_R"
            guards[name] = pins["D"], pins["CLK"]
            transparent[name] = (pins["D"], 0, 0)
        elif unary(master) and "A" in pins:
            transparent[name] = (pins["A"], int(master.startswith("INV")), 0)

    for name, (data, clock) in guards.items():
        launch, pin = drivers[data]
        seen = set()
        while launch in transparent and launch not in rank_clocks and launch not in guards:
            prev, inverted, registers = transparent[launch]
            if inverted or registers or launch in seen:
                raise ValueError(f"{name} has an invalid delay chain ahead of its data pin")
            seen.add(launch)
            launch, pin = drivers[prev]
        if pin != "QN" or rank_clocks.get(launch) != clock:
            raise ValueError(f"{name} must guard its own rising-edge launch register")

    @functools.lru_cache(None)
    def source(net):
        driver = drivers.get(net, ("undriven", net))
        if driver[0] in transparent:
            prev, inverted, registered = transparent[driver[0]]
            root, parity, ranks = source(prev)
            return root, parity ^ inverted, ranks + registered
        return driver, 0, 0

    clock_counts = collections.Counter()
    for instance, net in rank_clocks.items():
        (kind, name), parity, ranks = source(net)
        if kind != "port" or name not in CLOCK_PORTS or parity or ranks:
            raise ValueError(f"{instance} clock is not a positive-edge tile clock: {source(net)}")
        clock_counts[name] += 1

    area_um2 = nonblock_area / block.getDbUnitsPerMicron() ** 2
    return inventory, {end: source(net) for end, net in endpoints.items()}, inputs, area_um2, dict(clock_counts)


def main():
    ingress = os.environ["VARIANT"] == "ingress"
    requested_ranks = int(os.environ.get("EXPECTED_RANKS", "1" if ingress else "0"))
    assert requested_ranks in ({1, 2} if ingress else {0})
    before, sources, inputs, old_area, _ = snapshot("/work/input.odb", False)
    after, changed, _, area, clock_counts = snapshot("/work/cor.odb", ingress)
    mismatches = []
    classes = collections.Counter()
    data_inputs = inputs - CLOCK_PORTS
    for end in sources.keys() | changed.keys():
        root, parity, ranks = sources.get(end, (("missing", ""), 0, 0))
        delayed = ingress and root[0] == "port" and root[1] in data_inputs
        expected = root, parity, ranks + (requested_ranks if delayed else 0)
        if changed.get(end) != expected:
            mismatches.append((end, expected, changed.get(end)))
        classes["input rank" if delayed else "same cycle"] += 1
    summary = dict(original_cells=len(before), candidate_cells=len(after),
                   base_nonblock_area_um2=old_area, candidate_nonblock_area_um2=area,
                   added_area_um2=area - old_area, rank_flops_by_clock=clock_counts, inventory_equal=before == after, endpoints=dict(classes),
                   mismatches=len(mismatches), examples=sorted(mismatches)[:15])
    with open("/work/connectivity.json", "x") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary))
    if before != after or mismatches:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
