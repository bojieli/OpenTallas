"""Riders on packed data, resolved from the bound sink and traced to the source.

Each plan-cell type can declare riders[] with data={inst, port, bits}, source=
{port, bits} and sink={cell|inst, port, bits}. Slices are inclusive, LSB first.
The source is on the data's leaf. For a source-side output intercept, source
may specify {"intercept": true, "port": ...} to read the intercept cell.
A piecewise source can specify "ports" keyed by the data output port and
"group_width" in place of explicit source bits (one tag per data piece).
A row with "split": true carries a copy on each sub-route. All copies
must reach the sink at the same depth. For a PV front valid pair, a tagjoin
ANDs the arriving copies and reports any disagreement to bank_fault.
"""
from collections import defaultdict
from dataclasses import dataclass


TAGJOIN = "qkd_pv_el_tagjoin"


class RiderError(ValueError):
    kind = "PLAN_RIDER_REF"


class RiderWidth(RiderError):
    kind = "PLAN_RIDER_WIDTH"


class RiderPath(RiderError):
    kind = "PLAN_RIDER_PATH"


class RiderSplitDepth(RiderError):
    kind = "PLAN_RIDER_SPLIT_DEPTH"


def span(spec, width=None):
    bits = spec.get("bits", [0, width - 1] if width else None)
    if (not isinstance(bits, list) or len(bits) != 2
            or any(type(b) is not int for b in bits)
            or not 0 <= bits[0] <= bits[1] or (width is not None and bits[1] >= width)):
        raise RiderWidth(f"invalid slice {bits!r} for width {width}")
    return range(bits[0], bits[1] + 1)


def trace(lane, bit):
    """Ordered (lane, bit) pairs, following forwarding references back to the leaf."""
    result = []
    while True:
        result.append((lane, bit))
        item = lane["items"][bit]
        if item[0] != "fwd":
            return result[::-1]
        lane, bit = item[1:]


@dataclass
class Route:
    desc: tuple
    path: list
    depth: int
    data_bits: list
    source_bits: list


def route_groups(B, part, ci, port, bits, depths, modes, local_stations):
    """Group bits by their actual driver, packed route and sink stages."""
    from bind import bound_lane_depth, core_input_latch_except_bits, relay_depth_lockup_cycles, sv_id

    ptype = B.parts[part]["type"]
    exceptions = core_input_latch_except_bits(B.plan, ptype, B.F.cells[ci].module, port)
    lockup_cycles = relay_depth_lockup_cycles(B.plan, ptype, sv_id(B.rel_of(ci)), port)
    groups = {}
    for i in bits:
        d = B.sinks[(ci, port, i)]
        key = (ci, port, i)
        if d[0] == "int":
            sci, spn, sb = d[1:4]
            path = []
            pad = d[4] + local_stations.get(key, 0)
            bank = getattr(B, "isp", {}).get(key)
        elif d[0] == "x":
            sci, spn, sb = d[2:5]
            path = trace(*B.bitpos[(d[1], part, sci, spn, sb)])
            if any(L.get("unplanned") or L.get("spine") for L, _ in path):
                raise RiderPath("data uses an unplanned or reset-spine lane")
            pad = d[7] if len(d) > 7 else 0
            bank = getattr(B, "r8sp", {}).get(key)
        else:
            raise RiderPath(f"data bit {i} has no packed or local driver ({d[0]})")
        if bank is not None:
            _, base, _, count = bank
            pad = base + count
        local_depth = 0 if depths is None else depths[i]
        stages = (pad, bank, local_depth, modes[i], i in exceptions)
        route = (sci, spn, tuple(id(lane) for lane, _ in path), stages)
        if route not in groups:
            total = sum(bound_lane_depth(lane) for lane, _ in path) + pad + local_depth + modes[i] * lockup_cycles
            groups[route] = Route(d, path, total, [], [])
        groups[route].data_bits.append(i)
        groups[route].source_bits.append(sb)
    return groups


def check_depths(groups):
    depths = sorted({g.depth for g in groups.values()})
    if len(depths) > 1:
        raise RiderSplitDepth(f"split word has unequal sub-route depths {depths}")


@dataclass
class Rider:
    anchor: int
    data: tuple
    desc: tuple
    target: tuple


class Riders:
    def __init__(self, pc):
        self.pc = pc
        self.B = pc.B
        self.inputs = defaultdict(dict)
        self.complete = set()
        self.leaf_inputs = defaultdict(set)
        self.groups = defaultdict(list)
        self.outputs = defaultdict(dict)
        self.ports = defaultdict(dict)
        self.carried = {}
        self.tagjoins = {}

    def resolve(self):
        B, pc = self.B, self.pc
        active = {tn: t["riders"] for tn, t in pc.T.items() if "riders" in t}
        if not active:
            return
        parts = {p for p in B.parts if pc.ptype(p) in active}
        names = {p: defaultdict(set) for p in B.parts}
        from bind import sv_id
        for p, members in B.members.items():
            if p in names:
                for ci in members:
                    rel = B.rel_of(ci)
                    for n in {rel, sv_id(rel)}:
                        names[p][n].add(ci)
        for tn in sorted(active.keys() - {pc.ptype(p) for p in parts}):
            B.errors.append(f"PLAN_RIDER_REF {tn}: rider type has no partition")
        for p in sorted(parts):
            tn = pc.ptype(p)
            rows = active[tn]
            if not isinstance(rows, list):
                B.errors.append(f"PLAN_RIDER_REF {p} ({tn}): riders must be a list")
                continue
            for i, row in enumerate(rows):
                try:
                    self.add(p, row, names[p])
                except (RiderError, KeyError, TypeError, AttributeError) as exc:
                    B.errors.append(f"{getattr(exc, 'kind', RiderError.kind)} {p} ({tn}) riders[{i}]: {exc}")
        for (part, inst, port), bits in self.inputs.items():
            kind, name = inst
            w = self.target_width(part, kind, name, port)
            if set(bits) != set(range(w)):
                B.errors.append(f"PLAN_RIDER_WIDTH {part}.{name}.{port}: rider slices drive {sorted(bits)}, expected {w} bits")
            else:
                self.complete.add((part, inst, port))
                if kind == "inst":
                    self.leaf_inputs[name].add(port)
        if any(target in self.complete for joins in self.tagjoins.values() for target in joins):
            source = pc.tagjoin_source
            if source not in B.extra_lib:
                B.extra_lib.append(source)
        wired = defaultdict(set)
        for ports in self.outputs.values():
            for (kind, name, pin), _ in ports.values():
                if kind == "leaf":
                    wired[B.F.cells[name].path].add(pin)
        for variant in B.variants:
            pins = wired.get(variant["inst"])
            if pins:
                variant["open_new_outputs"] = [pin for pin in variant["open_new_outputs"] if pin not in pins]

    def declared_leaf_bits(self):
        """Reserve named open pins during the input audit. Resolution still
        checks each declaration against the selected data path and port width."""
        from bind import sv_id
        result = set()
        for part, members in self.B.members.items():
            rows = self.pc.T.get(self.pc.ptype(part), {}).get("riders")
            if not isinstance(rows, list):
                continue
            named = defaultdict(list)
            for ci in members:
                rel = self.B.rel_of(ci)
                for n in {rel, sv_id(rel)}:
                    named[n].append(ci)
            for row in rows:
                try:
                    s = row["sink"]
                    ci, = named[s["inst"]]
                    port = s["port"]
                    w = self.pc.leaf_port(part, ci, port, "input")
                    result.update((ci, port, b) for b in span(s, w))
                except (ValueError, KeyError, TypeError, AttributeError):
                    continue
        return result

    def target_width(self, p, kind, name, port):
        if kind == "cell":
            return self.pc.cell_port(self.pc.ptype(p), name, port, "input")
        return self.pc.leaf_port(p, name, port, "input")

    def add(self, p, row, names):
        B, pc = self.B, self.pc
        data, source, sink = (row[k] for k in ("data", "source", "sink"))
        matches = names.get(data["inst"], ())
        if len(matches) != 1:
            raise RiderError(f"data leaf {data['inst']!r} resolves to {len(matches)} leaves")
        ci = next(iter(matches))
        pn = data["port"]
        c = B.F.cells[ci]
        if c.dirs.get(pn) != "input" or pn not in c.ports:
            raise RiderError(f"{data['inst']}.{pn} is not a data input")
        indices = span(data, len(c.ports[pn]))
        split = row.get("split", False)
        if type(split) is not bool:
            raise RiderError("split must be a boolean")
        import bind_position_bank as PB
        if PB.extra(B, ci, pn):
            raise RiderPath("a position bank has no rider path")
        depths, modes = B.input_link_depths(ci, pn, pc.ptype(p))
        routes = route_groups(B, p, ci, pn, indices, depths, modes, {})
        if split:
            check_depths(routes)
        elif len(routes) != 1:
            raise RiderPath("data bits do not share one driver, packed path and sink stages")
        kind = "cell" if "cell" in sink else "inst"
        if kind == "cell":
            name = sink["cell"]
            pc.check_rider_cell_input(p, name, sink["port"])
        else:
            matches = names.get(sink["inst"], ())
            if len(matches) != 1:
                raise RiderError(f"target leaf {sink['inst']!r} resolves to {len(matches)} leaves")
            name = next(iter(matches))
            if sink["port"] in B.F.cells[name].ports:
                raise RiderError(f"target leaf input {sink['inst']}.{sink['port']} already exists in the data graph")
        target = (p, (kind, name), sink["port"])
        dst = span(sink, self.target_width(p, kind, name, sink["port"]))
        tagjoin = (len(routes) > 1 and kind == "cell" and sink["port"] in ("pvt2", "pet2")
                   and pc.T[pc.ptype(p)]["cells"][name]["module"] == "qkd_pv_el_front")
        if tagjoin:
            if len(dst) != 2 or dst.start % 2:
                raise RiderWidth(f"{name}.{sink['port']}: split tag needs an aligned two-bit slice")
            if len(routes) > 16:
                raise RiderPath(f"{name}.{sink['port']}: {len(routes)} sub-routes exceed tagjoin N=16")
            if pc.tagjoin_source is None:
                raise RiderError(f"{name}.{sink['port']}: no RTL defines {TAGJOIN}")
        if not self.inputs.get(target, {}).keys().isdisjoint(dst):
            raise RiderError(f"{sink}: overlaps another rider")
        # Resolve the source piece across all routes from each driver. Validate
        # every source before widening lanes or claiming any sink pins.
        driver_bits = defaultdict(list)
        for (sci, spn, _, _), route in routes.items():
            driver_bits[(sci, spn)].extend(route.source_bits)
        sources = {}
        for (sci, spn), sbits in driver_bits.items():
            sources[(sci, spn)] = self.source(source, sci, spn, sbits, dst, len(driver_bits) == 1)
        if "group_width" in source and len(indices) != source["group_width"]:
            raise RiderPath(f"sink is not a complete {source['group_width']}-bit piece")
        if tagjoin:
            self.tagjoins.setdefault((p, name), defaultdict(list))[target].append(dst.start)
        for (sci, spn, _, _), route in routes.items():
            port, key, w, src = sources[(sci, spn)]
            d, path, data_bits = route.desc, route.path, tuple(route.data_bits)
            sp = B.cpart[sci]
            vkey = (sci, spn, key)
            virt = self.ports[sp].setdefault(vkey, f"__rider_{spn}_{port}")
            self.outputs[sp][(sci, virt)] = (key, w)
            for sb, db in zip(src, dst):
                rd = ("int", sci, virt, sb, d[4]) if not path else self.append(p, d, path, sci, virt, sb)
                self.inputs[target].setdefault(db, []).append((ci, pn, len(self.groups[(ci, pn)])))
                self.groups[(ci, pn)].append(Rider(data_bits[0], data_bits, rd, target + (db,)))

    def source(self, source, sci, spn, sbits, dst, complete):
        B, pc = self.B, self.pc
        sp = B.cpart[sci]
        port = source["ports"][spn] if "ports" in source else source["port"]
        required = source.get("define")
        if required and required not in B.plan["partition_types"][pc.ptype(sp)].get("verilog_defines", []):
            raise RiderError(f"{B.F.cells[sci].path}.{port}: source type has no {required} define")
        if source.get("intercept"):
            ic = pc.intercept_row(sp, B.rel_of(sci), spn)
            if ic is None:
                raise RiderError(f"{B.rel_of(sci)}.{spn}: missing source intercept")
            key = ("cell", ic["cell"], port)
            w = pc.cell_port(pc.ptype(sp), ic["cell"], port, "output")
        else:
            key = ("leaf", sci, port)
            w = pc.leaf_port(sp, sci, port, "output")
        if "group_width" in source:
            size = source["group_width"]
            if type(size) is not int or size <= 0:
                raise RiderWidth("group_width must be a positive integer")
            first = min(sbits)
            group = first // size
            if any(b // size != group for b in sbits):
                raise RiderPath(f"{spn} data bits span multiple {size}-bit source pieces")
            if complete and (len(sbits) != size or sorted(sbits) != list(range(first, first + size))):
                raise RiderPath(f"{spn} data bits are not a single complete {size}-bit source piece")
            lo = first // size * len(dst)
            src = span({"bits": [lo, lo + len(dst) - 1]}, w)
        else:
            src = span(source, w)
        if len(src) != len(dst):
            raise RiderWidth(f"source has {len(src)} bits, target slice has {len(dst)}")
        return port, key, w, src

    def append(self, p, d, path, ci, port, bit):
        B = self.B
        prev = None
        for lane, anchor in path:
            key = (id(lane), ci, port, bit, None if prev is None else (id(prev[0]), prev[1]))
            if key not in self.carried:
                i = len(lane["items"])
                self.carried[key] = i
                lane.setdefault("rider_anchors", {})[i] = anchor
                lane["items"].append(("leaf", ci, port, bit) if prev is None else ("fwd", *prev))
                lane["width"] += 1
            prev = (lane, self.carried[key])
        bkey = (d[1], p, ci, port, bit)
        # Distinct copies can reach the same partition through different lanes.
        # Give each a receive-side key while sharing any common carried prefix.
        alias = port
        copy = 0
        while bkey in B.bitpos:
            lane, index = B.bitpos[bkey]
            if lane is prev[0] and index == prev[1]:
                break
            copy += 1
            alias = f"{port}$copy{copy}"
            bkey = (d[1], p, ci, alias, bit)
        B.bitpos[bkey] = prev
        return ("x", d[1], ci, alias, bit, *d[5:])

    def demand(self):
        """Demand at each original hop and FT slot, in data tracks (epoch is unchanged)."""
        rows = []
        plan_lanes = {l["id"]: l for l in self.B.plan.get("lanes", ())}
        ports = {p["id"]: p for p in self.B.plan.get("ports", ())}
        for lane in self.B.links:
            n = len(lane.get("rider_anchors", {}))
            if not n:
                continue
            lid = lane.get("lane")
            demand = lane["width"]
            hops = []
            for port in plan_lanes.get(lid, {}).get("ports", []):
                space = int(ports[port]["width"])
                hops.append(dict(port=port, track_demand=demand, planned_tracks=space,
                                 tracks_over_plan=max(0, demand - space)))
            rows.append(dict(lane=lid, src=lane["src"], dst=lane["dst"],
                             bus_out=lane["oname"], bus_in=lane["iname"], rider_bits=n,
                             track_demand=demand, hops=hops,
                             feedthroughs=[dict(part=h["part"], slot=h["slot"], track_demand=demand)
                                           for h in lane["ft"]]))
        return rows

    def input_wires(self, p, kind, name, port):
        target = (p, (kind, name), port)
        if target not in self.complete:
            return None
        bits = self.inputs[target]
        return [" & ".join(self.wire(*ref) for ref in bits[i]) for i in range(len(bits))]

    def emit_tagjoins(self, p, name, decl, body):
        """Emit a join per split valid pair in this front and collect its fault wires."""
        from bind import _concat

        inputs, faults = {}, []
        for target, starts in sorted(self.tagjoins.get((p, name), {}).items()):
            if target not in self.complete:
                continue
            port = target[2]
            bits = self.inputs[target]
            wires = self.input_wires(p, "cell", name, port)
            for lo in sorted(starts):
                stem = f"rider_join_{name}_{port}_{lo}"
                tags = [self.wire(*ref) for pair in zip(bits[lo], bits[lo + 1]) for ref in pair]
                decl.extend((f"    wire [1:0] {stem}_tag;", f"    wire {stem}_bad;"))
                body.append(f"    {TAGJOIN} #(.N({len(bits[lo])})) u_{stem} ("
                            f".tags({_concat(tags)}), .tag({stem}_tag), .bad({stem}_bad));")
                wires[lo:lo + 2] = [f"{stem}_tag[0]", f"{stem}_tag[1]"]
                faults.append(f"{stem}_bad")
            inputs[port] = wires
        return inputs, faults

    def wire(self, ci, pn, i):
        from bind import short_id
        return short_id(f"rider_{self.B.rel_of(ci)}_{pn}_{i}", 100)


def emit_inputs(B, attached, p, tn, ci, pn, e, lpd, rdo, expr, drv_w, decl, body, lis,
                core_gate_ports, core_reset_gate, bank_values):
    """Extend the data stage banks with the riders, keeping the consumer ABI."""
    from bind import short_id

    c = B.F.cells[ci]
    depths = list(lpd or [0] * len(e))
    modes = list(rdo)
    # Recheck the pieces against the final sink state, including stages created
    # during emit (such as local station chains).
    by_piece = defaultdict(dict)
    try:
        for rider in attached:
            copies = by_piece[rider.target[:-1]]
            if rider.data in copies:
                continue
            routes = route_groups(B, p, ci, pn, rider.data, depths, modes, getattr(B, "_rider_lis_depth", {}))
            if len(routes) != 1:
                check_depths(routes)
                raise RiderPath("data bits have different final routes or sink stages")
            copies[rider.data] = next(iter(routes.values()))
        for copies in by_piece.values():
            if len(copies) > 1:
                check_depths(copies)
    except RiderError as exc:
        B.errors.append(f"{exc.kind} {p} ({tn}) {B.rel_of(ci)}.{pn}: {exc}")
        return (e + ["1'bx"] * len(attached), depths + [0] * len(attached),
                modes + [0] * len(attached))

    result = list(e)
    for j, rider in enumerate(attached):
        i = rider.anchor
        anchor = B.sinks[(ci, pn, i)]
        d = rider.desc
        if (ci, pn, j) in bank_values:
            value = bank_values[(ci, pn, j)]
        elif d[0] == "int":
            value = f"{drv_w[(d[1], d[2])]}[{d[3]}]"
            delay = anchor[4]
            if (ci, pn, i) in lis:
                # The leaf-to-leaf station chain has already been attached to the data.
                delay += B._rider_lis_depth[(ci, pn, i)]
            if delay:
                nm = short_id(f"rdly_{B.rel_of(ci)}_{pn}_{j}", 100)
                decl.append(f"    wire {nm};")
                body.append(f"    ot_dp_dly #(.W(1), .D({delay})) u_{nm} (.clk(clk), .d({value}), .q({nm}));")
                value = nm
        else:
            value = expr(d[:5] + anchor[5:], ci, pn, len(e) + j)
        if pn in core_gate_ports.get(c.module, ()):
            value = core_reset_gate(value, c, B.rel_of(ci), pn)
        result.append(value)
    return result, depths + [depths[x.anchor] for x in attached], modes + [modes[x.anchor] for x in attached]
