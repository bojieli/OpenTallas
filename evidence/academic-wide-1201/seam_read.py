import collections
import hashlib
import json
import pathlib
import re
import sys
import odb

root = pathlib.Path(sys.argv[1])
sys.path.insert(0, str(root))
import tiles
import region_drt

ALL_LAYERS = tuple(f"M{i}" for i in range(1, 10))
d = odb.dbDatabase.create()
odb.read_db(d, str(root / "merged.odb"))
b = d.getChip().getBlock()
document = json.loads((root / "connectivity.json").read_text())


def wire_groups(net):
    via_group, previous_via = 0, None
    for layer, box, kind, _ in region_drt.wire_shapes(odb, net, ALL_LAYERS):
        group = None
        if kind == "via":
            center = ((box[0] + box[2]) // 2, (box[1] + box[3]) // 2)
            if center != previous_via:
                via_group += 1
                previous_via = center
            group = ("V", via_group)
        yield layer, box, group


def terminals(net):
    pins = [tiles.pin_boxes(it) for it in net.getITerms()]
    pins.extend(tiles.bterm_boxes(bt) for bt in net.getBTerms())
    return [pin for pin in pins if pin]


def all_opens():
    layout = json.loads((root / "tiles.json").read_text())
    xs, ys = layout["xs"], layout["ys"]
    finished = set(layout["tiles"]) - set(document["tiles_missing"])
    result = {}
    audited = 0
    for net in b.getNets():
        if not tiles.routable(net):
            continue
        pins = terminals(net)
        hit_tiles = {
            "t%d_%d"
            % tiles.tile_of(
                (shapes[0][1][0] + shapes[0][1][2]) // 2,
                (shapes[0][1][1] + shapes[0][1][3]) // 2,
                xs,
                ys,
            )
            for shapes in pins
        }
        if not hit_tiles <= finished:
            continue
        audited += 1
        components = tiles.components(list(wire_groups(net)), pins)
        if components > 1:
            name = net.getName()
            result[name] = dict(net=name, parts=components, tiles=sorted(hit_tiles))
    return audited, result


audited, opens = all_opens()
if (
    audited != document["stats"]["nets_checked"]
    or len(opens) != document["stats"]["open_nets"]
):
    raise ValueError(f"Connectivity audit mismatch: {audited} nets, {len(opens)} opens")


def pin(part, name):
    i = b.findInst(part)
    it = i.findITerm(name) if i is not None else None
    if it is None:
        return None
    shapes = [(layer, *coords) for layer, coords in tiles.pin_boxes(it)]
    return it.getNet(), shapes, str(it.getMTerm().getIoType())


def compare(src, output, dst, input_pin):
    a = pin(src, output)
    z = pin(dst, input_pin)
    if a is None or z is None or a[0] is None or z[0] is None:
        return {
            "status": "MISSING_BIND",
            "source_present": a is not None,
            "sink_present": z is not None,
        }
    net = a[0].getName()
    if net != z[0].getName():
        return {
            "status": "DIFFERENT_NETS",
            "source_net": net,
            "sink_net": z[0].getName(),
        }
    layers = set()
    for m, x, y, X, Y in a[1]:
        for n, u, v, U, V in z[1]:
            if m == n and max(x, u) <= min(X, U) and max(y, v) <= min(Y, V):
                layers.add(m)
    return dict(
        status=(
            "MERGE_OPEN"
            if net in opens
            else "DIRECT_ABUT"
            if layers
            else "WIRE_PRESENT"
            if a[0].getWire() is not None
            else "NO_DIRECT_CONTACT_OR_WIRE"
        ),
        net=net,
        layers=sorted(layers),
        directions=[a[2], z[2]],
        open=opens.get(net),
    )


scope = {}
for name, src, p_out, dst, p_in, width in [
    ("kd__0", "ctl", "lepk_o0", "lep0N", "lepk_i0", 1104),
    ("ku__0", "lep0N", "lepk_o0", "ctl", "lepk_i0", 1104),
    ("chE0_t__1", "turnE0a", "t_o", "turnE0b", "t_i", 566),
]:
    bits = [compare(src, f"{p_out}[{i}]", dst, f"{p_in}[{i}]") for i in range(width)]
    scope[name] = dict(
        physical_bits=width,
        statuses=collections.Counter(r["status"] for r in bits),
        layer_counts=collections.Counter(
            layer for row in bits for layer in row.get("layers", [])
        ),
        failures=[
            dict(bit=i, **r)
            for i, r in enumerate(bits)
            if r["status"] not in ("DIRECT_ABUT", "WIRE_PRESENT")
        ],
    )
companions = {}
for k, a, z in [
    ("forwarded_clk", "fclk_out_t_o", "fclk_in_t_i"),
    ("forwarded_start", "cland_fstart_out_t_o", "cland_fstart_in_t_i"),
    ("ready", "cland_up_ready_t_o", "cland_dn_ready_t_i"),
    ("fault", "cland_up_fault_t_o", "cland_dn_fault_t_i"),
]:
    companions[k] = compare("turnE0a", a, "turnE0b", z)


def trace_clock(net):
    path = []
    seen = set()
    while net is not None:
        name = net.getName()
        if name in seen:
            return path, "CYCLE"
        seen.add(name)
        drivers = [term for term in net.getITerms() if term.getIoType() == "OUTPUT"]
        path.append(
            dict(
                net=name,
                open=opens.get(name),
                has_wire=net.getWire() is not None,
                drivers=[it.getInst().getName() for it in drivers],
            )
        )
        if name == "root":
            roots = [
                term.getName()
                for term in net.getBTerms()
                if term.getIoType() == "INPUT"
            ]
            return path, "REACHES_ROOT" if roots == ["root"] else "MISSING_ROOT_PORT"
        if len(drivers) != 1:
            return path, "UNEXPECTED_DRIVER_COUNT"
        inputs = [
            it.getNet()
            for it in drivers[0].getInst().getITerms()
            if it.getIoType() == "INPUT"
            and it.getNet() is not None
            and it.getNet().getSigType() not in ("POWER", "GROUND")
        ]
        if len(inputs) != 1:
            return path, "UNEXPECTED_DRIVER_INPUT_COUNT"
        (net,) = inputs
    return path, "MISSING_NET"


def tap_boxes(tap):
    return [
        (box.getTechLayer().getName(), box.xMin(), box.yMin(), box.xMax(), box.yMax())
        for pin in tap.getBPins()
        for box in pin.getBoxes()
        if box.getTechLayer() is not None
    ]


def tap_shape_overlap(tap, abstract):
    if abstract is None:
        return []
    layers = set()
    for bpin in tap.getBPins():
        for box in bpin.getBoxes():
            layer = box.getTechLayer()
            if layer is None:
                continue
            for name, x, y, X, Y in abstract[1]:
                if (
                    layer.getName() == name
                    and max(box.xMin(), x) <= min(box.xMax(), X)
                    and max(box.yMin(), y) <= min(box.yMax(), Y)
                ):
                    layers.add(name)
    return sorted(layers)


clock_taps = {part: [] for part in ("ctl", "lep0N", "turnE0a", "turnE0b")}
for tap in b.getBTerms():
    match = re.fullmatch(r"t_(ctl|lep0N|turnE0[ab])__(clk(?:_t[0-9]+)?)", tap.getName())
    if match is None:
        continue
    part, pin_name = match.groups()
    abstract = pin(part, pin_name)
    net = tap.getNet()
    path, status = trace_clock(net)
    native_pins = terminals(net)
    native_components = tiles.components(list(wire_groups(net)), native_pins)
    physical_pin = (
        [(layer, (x, y, X, Y)) for layer, x, y, X, Y in abstract[1]]
        if abstract is not None
        else []
    )
    actual_components = tiles.components(
        list(wire_groups(net)), native_pins + [physical_pin]
    )
    clock_taps[part].append(
        dict(
            tap=tap.getName(),
            ancestry=status,
            overlapping_layers=tap_shape_overlap(tap, abstract),
            tap_boxes=tap_boxes(tap),
            abstract_boxes=abstract[1] if abstract is not None else [],
            provider_terminal_net=net.getName(),
            components_with_standin=native_components,
            components_with_partition_pin=actual_components,
            partition_pin_attached=bool(physical_pin)
            and actual_components == native_components,
            abstract_terminal_present=abstract is not None,
            abstract_net=abstract[0].getName()
            if abstract is not None and abstract[0] is not None
            else None,
            total_ancestry_nets=len(path),
            open_nets=[row["net"] for row in path if row["open"]],
            missing_wires=[row["net"] for row in path if not row["has_wire"]],
        )
    )
for taps in clock_taps.values():
    taps.sort(key=lambda tap: tap["tap"])


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(8 * 1024**2), b""):
            h.update(chunk)
    return h.hexdigest()


print(
    json.dumps(
        dict(
            parent_route=str(root),
            geometry_scope="Merged parent routing DB macro pin shapes only. Matches physical abstract rectangles and merged opens audit. Partition internals and merged-layout signoff remain separate.",
            odb_sha256=sha(root / "merged.odb"),
            connectivity_sha256=sha(root / "connectivity.json"),
            dbu=b.getDbUnitsPerMicron(),
            seams=scope,
            rehearsal_companions=companions,
            clock_taps=clock_taps,
            opens_audit=dict(
                nets_checked=audited,
                source_list_length=len(document["opens"]),
                family_counts=collections.Counter(
                    re.sub(r"[0-9].*$", "", name) for name in opens
                ),
                by_net=sorted(opens.values(), key=lambda row: row["net"]),
            ),
        ),
        indent=2,
    )
)
