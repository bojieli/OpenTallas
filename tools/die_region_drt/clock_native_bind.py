"""Bind stock die-tree leaves to real partition clock ITerms before detailed route."""

import argparse
import json
from pathlib import Path

import tiles


def native_leaf_bindings(block, tap_rows):
    """Resolve the exact tree port, flat partition instance, and native terminal."""
    matches = []
    seen_ports, seen_pins = set(), set()
    for row in tap_rows:
        if row.get("die_owned"):
            continue
        port, part, pin = row["port"], row["part"], row["tap"]
        if port in seen_ports or (part, pin) in seen_pins:
            raise ValueError(
                f"Duplicate provider or partition clock terminal: {port} {part}/{pin}"
            )
        seen_ports.add(port)
        seen_pins.add((part, pin))
        standin = block.findBTerm(port)
        inst = block.findInst(part)
        native = inst.findITerm(pin) if inst is not None else None
        if standin is None or native is None:
            raise ValueError(
                f"Provider or partition clock terminal is absent for {port} {part}/{pin}"
            )
        net = standin.getNet()
        if net is None or native.getIoType() != "INPUT":
            raise ValueError(
                f"Missing provider net or non-input partition clock terminal: {port}"
            )
        if native.getNet() is not None and native.getNet().getName() != net.getName():
            raise ValueError(f"Existing foreign binding on {part}/{pin}")
        boxes = tiles.pin_boxes(native)
        if not boxes or any(layer != "M7" for layer, _ in boxes):
            raise ValueError(f"Expected an M7 native partition clock pin: {part}/{pin}")
        matches.append((standin, native, net, boxes))
    return matches


def bind_native_m7(odb, block, tap_rows, grid_dbu):
    """Install actual ITerms and M7 access guides under the existing M8/M9 spine guides.

    The native pin is a real router target. DRT chooses an access point and a
    technology via using the database's tracks, OBS and power geometry.
    """
    matches = native_leaf_bindings(block, tap_rows)
    m7 = block.getDataBase().getTech().findLayer("M7")
    limit = block.getDieArea()
    bindings = []
    for standin, native, net, boxes in matches:
        bindings.append(
            dict(
                port=standin.getName(),
                net=net.getName(),
                part=native.getInst().getName(),
                pin=native.getMTerm().getName(),
                native_boxes=boxes,
            )
        )
        native.connect(net)
        odb.dbBTerm_destroy(standin)
        # Include one routing cell around the physical pin. Lands may be
        # phase-shifted from the former M8 stand-in to avoid power tracks.
        # Existing M8/M9 guides and all clock cell placements stay in place.
        for _, (x0, y0, x1, y1) in boxes:
            a = max(limit.xMin(), x0 - grid_dbu)
            b = max(limit.yMin(), y0 - grid_dbu)
            c = min(limit.xMax(), x1 + grid_dbu)
            d = min(limit.yMax(), y1 + grid_dbu)
            odb.dbGuide_create(net, m7, m7, odb.Rect(a, b, c, d), False)
    return bindings


def main():
    import odb

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkpoint", required=True, type=Path)
    parser.add_argument(
        "--clock-tree",
        required=True,
        type=Path,
        help="exact matching kit clock/tree.json",
    )
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument(
        "--bindings",
        required=True,
        type=Path,
        help="terminal map for the post-merge audit",
    )
    parser.add_argument("--gcell-um", type=float, default=1.35)
    parser.add_argument(
        "--port",
        action="append",
        help="optional exact stand-in port names for a scoped experiment",
    )
    args = parser.parse_args()
    if args.output.exists() or args.bindings.exists():
        parser.error("choose fresh output and bindings paths")
    if args.gcell_um <= 0:
        parser.error("--gcell-um must be positive")
    db = odb.dbDatabase.create()
    odb.read_db(db, str(args.checkpoint))
    block = db.getChip().getBlock()
    rows = json.loads(args.clock_tree.read_text())["taps"]
    if args.port:
        ports = set(args.port)
        rows = [
            row for row in rows if row["port"] in ports and not row.get("die_owned")
        ]
        missing = ports - {row["port"] for row in rows}
        if missing:
            parser.error(
                f"partition tap port absent from this tree: {', '.join(sorted(missing))}"
            )
    grid_dbu = round(args.gcell_um * block.getDbUnitsPerMicron())
    bindings = bind_native_m7(odb, block, rows, grid_dbu)
    if not bindings:
        raise ValueError("no partition clock terminals selected")
    temporary = args.output.with_name(args.output.name + ".tmp")
    if temporary.exists():
        parser.error(f"temporary output already exists: {temporary}")
    odb.write_db(db, str(temporary))
    temporary.rename(args.output)
    args.bindings.write_text(json.dumps(bindings, indent=2) + "\n")
    print(f"OT_NATIVE_CLOCK_BINDINGS {len(bindings)}")


if __name__ == "__main__":
    main()
