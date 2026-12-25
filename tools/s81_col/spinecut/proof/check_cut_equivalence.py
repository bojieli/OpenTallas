#!/usr/bin/env python3
"""Compare every elaborated cell, parameter, port bit and net after tile extraction."""

from collections import defaultdict
from copy import deepcopy
import json
from pathlib import Path

TILE_PREFIX = "u_spine.u_bound."
import sys
_dup=json.loads(Path("dup.json").read_text())["duplicated"]
SHARED_OUTPUTS = {n: "q" for n in _dup}


def read_module(path):
    modules = json.loads(Path(path).read_text())["modules"]
    if len(modules) != 1:
        raise ValueError(f"{path} did not elaborate to one module")
    return next(iter(modules.values()))


def is_anon(name):
    return name.startswith("$") and not name.startswith("$flatten")


def cell_name(name, cell):
    if name.startswith("$flatten"):
        name = name[len("$flatten"):].replace(chr(92), "")
        if ".$" in name:   # internal cell of a flattened helper instance: instance prefix + cell type (yosys counters differ between runs)
            name = name[:name.index(".$")] + "." + cell["type"]
    if name.startswith(TILE_PREFIX):
        return name.removeprefix(TILE_PREFIX)
    return name


def graph(module, *, recomposed):
    cells = {}
    connected = defaultdict(set)
    by_terminal = defaultdict(set)
    raw_cells = module["cells"]
    replica_pairs = {}
    if recomposed:
        for name, output in SHARED_OUTPUTS.items():
            original = raw_cells[name]
            duplicate = raw_cells[TILE_PREFIX + name]
            if (original["type"], original["parameters"]) != (duplicate["type"], duplicate["parameters"]):
                raise ValueError(f"SPINE and tile copies of {name} differ")
            if len(original["connections"][output]) != len(duplicate["connections"][output]):
                raise ValueError(f"SPINE and tile copies of {name} use different output widths")
            replica_pairs[name] = original["connections"], duplicate["connections"], output

    def bind(terminal, net):
        connected[net].add(terminal)
        by_terminal[terminal].add(net)

    for port, obj in module["ports"].items():
        for index, net in enumerate(obj["bits"]):
            bind(("port", port, obj["direction"], index), net)
    plainname = {}
    for _n, _o in module.get("netnames", {}).items():
        if not _n.startswith("$") and "." not in _n and chr(92) not in _n:
            for _b in _o["bits"]:
                if isinstance(_b, int): plainname.setdefault(_b, _n)
    anon = []
    for name, cell in raw_cells.items():
        if cell["type"] == "$scopeinfo":
            continue
        if is_anon(name):
            anon.append((name, cell)); continue
        canonical = cell_name(name, cell)
        pins = cell["connections"]
        signature = cell["type"], cell["parameters"], {k: len(v) for k, v in pins.items()}
        if canonical in cells and (canonical not in SHARED_OUTPUTS or cells[canonical] != signature):
            raise ValueError(f"ambiguous cell identity {canonical}")
        cells[canonical] = signature
        for pin, values in pins.items():
            for index, net in enumerate(values):
                bind(("cell", canonical, pin, index), net)
    # anonymous (glue) cells: identified by the named terminals on the nets around them, not by their elaboration name
    import hashlib
    named = {k: set(v) for k, v in connected.items()}
    for name, cell in anon:
        sig = []
        for pin, values in sorted(cell["connections"].items()):
            for index, net in enumerate(values):
                sig.append((pin, index, sorted(map(str, named.get(net, ())))))
        _names = sorted({plainname[_b] for _vals in cell["connections"].values() for _b in _vals if isinstance(_b, int) and _b in plainname})
        if _names:   # anonymous glue cell: keyed by type + the sorted plain net names it touches (SECOND unchecked-name transformation)
            canonical = cell["type"] + ":N:" + ",".join(_names)
        else:
            canonical = cell["type"] + ":" + hashlib.sha256(repr(sig).encode()).hexdigest()[:12]
        pins = cell["connections"]
        if canonical in cells:
            raise ValueError(f"ambiguous glue cell {canonical}")
        cells[canonical] = cell["type"], cell["parameters"], {k: len(v) for k, v in pins.items()}
        for pin, values in pins.items():
            for index, net in enumerate(values):
                bind(("cell", canonical, pin, index), net)
    for net in tuple(connected):
        if isinstance(net, str):
            bind(("literal", net), net)

    # Replicated tails and CC retain one logical driver identity for their local fanouts.
    aliases = {}
    for term, nets in by_terminal.items():
        if len(nets) == 1:
            continue
        if term[0] != "cell" or term[1] not in SHARED_OUTPUTS or len(nets) != 2:
            raise ValueError(f"unexpected split terminal {term}")
        if SHARED_OUTPUTS[term[1]] != term[2]:
            continue
        if not all(isinstance(n, int) for n in nets):
            raise ValueError(f"unexpected literal on replicated output {term}")
        a, b = sorted(nets)
        if a in aliases or b in aliases or a in aliases.values() or b in aliases.values():
            raise ValueError("replica outputs are shared across different bit positions")
        aliases[b] = a
    def canonical_net(net):
        return aliases.get(net, net)

    for name, (original, duplicate, output) in replica_pairs.items():
        inputs = set(original) - {output}
        if inputs != set(duplicate) - {output}:
            raise ValueError(f"input pins differ on replicated {name}")
        for p in inputs:
            if [canonical_net(v) for v in original[p]] != [canonical_net(v) for v in duplicate[p]]:
                raise ValueError(f"input {name}.{p} differs on replicated {name}")

    components = defaultdict(set)
    for net, terminals in connected.items():
        components[aliases.get(net, net)].update(terminals)
    return cells, {frozenset(v) for v in components.values()}, len(by_terminal)


def check(before, after):
    ref_cells, ref_nets, count = graph(before, recomposed=False)
    dut_cells, dut_nets, dut_count = graph(after, recomposed=True)
    if ref_cells != dut_cells:
        raise ValueError(f"elaborated cell map changed ({len(ref_cells)} versus {len(dut_cells)})")
    if ref_nets != dut_nets:
        for missing in sorted(ref_nets - dut_nets, key=lambda x: (-len(x), sorted(x)))[:3]:
            print("changed net", len(missing), sorted(missing)[:12])
        raise ValueError(f"connected pin equivalence classes differ ({len(ref_nets - dut_nets)} missing, "
                         f"{len(dut_nets - ref_nets)} new)")
    return {"cells": len(ref_cells), "nets": len(ref_nets), "terminal_bits": count,
            "recomposed_terminal_bits": dut_count}


if __name__ == "__main__":
    before = read_module("original.json")
    after = read_module("recomposed.json")
    report = check(before, after)
    mutant = deepcopy(after)
    cand=[n for n,c in mutant["cells"].items() if n.startswith(TILE_PREFIX) and "i" in c["connections"] and len(c["connections"]["i"])>=2 and isinstance(c["connections"]["i"][0],int) and c["connections"]["i"][0]!=c["connections"]["i"][1]]
    print("mutating", cand[0])
    word = mutant["cells"][cand[0]]["connections"]["i"]
    word[0], word[1] = word[1], word[0]
    try:
        check(before, mutant)
    except ValueError:
        report["rejected_mutation"] = "swap bits 0 and 1 of input i at first spine relay with a 2+ bit input"
    else:
        raise ValueError("spine input permutation mutation was unobserved")
    print(json.dumps(report, indent=2))
    Path("cut-equivalence.json").write_text(json.dumps(report, indent=2) + "\n")
