"""Inspect a flat snapshot saved *after* pin_access in a separate process.

OT_AP_ODB=pa.odb OT_AP_JSON=ap.json openroad -threads 1 -no_init -exit -python macro_ap_catalog.py

The Tcl/Python bindings can expose getPinAccess() as an opaque SWIG pointer.
On a disposable in-memory database only, remove one access index per master
and difference the AP IDs. This recovers the MPin catalogs used by each
instance's getPinAccessIdx(). Never write the scratch database or attach this
probe to an active router. The source ODB is opened for reading only.

This is catalog coverage. It does not check freshness of pin_access, chosen
APs, neighbor conflicts, DRC or routed continuity. AP points are reported as
stored, before instance placement translation. No signoff gate consumes this.
"""
import hashlib
import json
import os
from collections import defaultdict
from pathlib import Path


def _master_id(master):
    return master.getLib().getId(), master.getId()


def _snapshot(block, masters):
    rows = {}
    for ap in block.getAccessPoints():
        pin = ap.getMPin()
        if not pin or not pin.getMaster().isBlock():
            continue
        mid = _master_id(pin.getMaster())
        if mid not in masters:
            continue
        if ap.getId() in rows or not ap.getLayer() or ap.getLayer().getRoutingLevel() <= 0:
            raise ValueError("duplicate AP ID or non-routing macro access point")
        rows[ap.getId()] = (mid, pin.getId(), ap.getLayer().getName(), *ap.getPoint())
    return rows


def _consume(block, masters, indices):
    """Only called on a private ODB. Save plain values, never SWIG AP handles."""
    before = _snapshot(block, masters)
    todo = {mid: sorted(keys) for mid, keys in indices.items()}
    catalog = defaultdict(list)
    while any(todo.values()):
        active = {mid: keys.pop() for mid, keys in todo.items() if keys}
        for mid, index in active.items():
            for term in masters[mid].getMTerms():
                for pin in term.getMPins():
                    pin.clearPinAccess(index)
        after = _snapshot(block, masters)
        if any(before.get(key) != value for key, value in after.items()):
            raise ValueError("AP added or changed during inspection")
        for key, (mid, pin_id, layer, x, y) in before.items():
            if key not in after:
                if mid not in active:
                    raise ValueError("unexpected AP removal on another master")
                catalog[mid, active[mid], pin_id].append([key, layer, x, y])
        before = after
    return catalog, len(before)


def _inspect_private_copy(block):
    masters, instances = {}, {}
    indices = defaultdict(set)
    for inst in block.getInsts():
        master = inst.getMaster()
        if not master.isBlock():
            continue
        mid = _master_id(master)
        index = inst.getPinAccessIdx()
        name = inst.getName()
        if name in instances or not 0 <= index < 2**31:
            raise ValueError(f"duplicate instance or missing AP index for {name}")
        masters[mid] = master
        indices[mid].add(index)
        instances[name] = inst
    if not instances:
        raise ValueError("no macro instances")
    catalog, unused = _consume(block, masters, indices)
    report = {}
    for name, inst in sorted(instances.items()):
        master = inst.getMaster()
        mid = _master_id(master)
        index = inst.getPinAccessIdx()
        terminals = {}
        for iterm in inst.getITerms():
            net = iterm.getNet()
            if not net or str(iterm.getSigType()) in ("POWER", "GROUND"):
                continue
            term = iterm.getMTerm()
            pins = {p.getId(): sorted(catalog.get((mid, index, p.getId()), []))
                    for p in term.getMPins()}
            if not pins or term.getName() in terminals:
                raise ValueError(f"duplicate or shapeless terminal {name}/{term.getName()}")
            terminals[term.getName()] = dict(net=net.getName(), ports=pins)
        if not terminals:
            raise ValueError(f"no connected non-PG terms for {name}")
        missing = [t for t, data in terminals.items() if not any(data['ports'].values())]
        empty = sum(not aps for data in terminals.values() for aps in data['ports'].values())
        report[name] = dict(master=master.getName(), library=master.getLib().getName(),
                            index=index, orient=str(inst.getOrient()), location=inst.getLocation(),
                            terminal_count=len(terminals), missing_terminals=sorted(missing),
                            empty_ports=empty, terminals=terminals)
    return dict(schema="macro_ap_catalog.v1", dbu_per_micron=block.getDbUnitsPerMicron(),
                point_fields=["id", "layer", "raw_x", "raw_y"], instances=report,
                unused_macro_points=unused,
                missing_terminals=sum(len(r["missing_terminals"]) for r in report.values()),
                empty_ports=sum(r["empty_ports"] for r in report.values()))


def _sha(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    import odb
    source = Path(os.environ["OT_AP_ODB"])
    dst = Path(os.environ["OT_AP_JSON"])
    sha = _sha(source)
    db = odb.dbDatabase.create()
    odb.read_db(db, str(source))
    result = _inspect_private_copy(db.getChip().getBlock())
    if sha != _sha(source):
        raise ValueError("input ODB changed during inspection")
    with dst.open("x") as stream:
        json.dump(dict(result, odb_sha256=sha), stream, sort_keys=True)
        stream.write("\n")
    print("MACRO_AP_CATALOG", sha, "instances", len(result["instances"]),
          "missing_terminals", result["missing_terminals"], "empty_ports", result["empty_ports"])
    if result["missing_terminals"] or result["empty_ports"]:
        raise ValueError("incomplete macro access catalog, see the JSON report")


if __name__ == "__main__":
    main()
