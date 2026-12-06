"""Riders on packed data, resolved from the bound sink and traced to the source.

Each plan-cell type can declare riders[] with data={inst, port, bits}, source=
{port, bits} and sink={cell|inst, port, bits}. Slices are inclusive, LSB first.
The source is on the data's leaf. For a source-side output intercept, source
may specify {"intercept": true, "port": ...} to read the intercept cell.
A piecewise source can specify "ports" keyed by the data output port and
"group_width" in place of explicit source bits (one tag per data piece).
"""
from collections import defaultdict
from dataclasses import dataclass


class RiderError(ValueError):
    kind = "PLAN_RIDER_REF"


class RiderWidth(RiderError):
    kind = "PLAN_RIDER_WIDTH"


class RiderPath(RiderError):
    kind = "PLAN_RIDER_PATH"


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
class Rider:
    anchor: int
    data: range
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
        ds = [B.sinks[(ci, pn, i)] for i in indices]
        d = ds[0]
        if d[0] == "int":
            sci, spn, _, stage = d[1:5]
            if any(x[0] != "int" or x[1:3] != (sci, spn) or x[4] != stage for x in ds):
                raise RiderPath("local data bits do not share a driver and depth")
            sbits = [x[3] for x in ds]
            paths = []
        elif d[0] == "x":
            sp, sci, spn = d[1:4]
            if any(x[0] != "x" or x[1:4] != (sp, sci, spn) or x[5:] != d[5:] for x in ds):
                raise RiderPath("crossing data bits do not share a driver and landing depth")
            sbits = [x[4] for x in ds]
            paths = [trace(*B.bitpos[(sp, p, sci, spn, b)]) for b in sbits]
            chain = tuple(id(lane) for lane, _ in paths[0])
            if (any(tuple(id(lane) for lane, _ in path) != chain for path in paths)
                    or any(lane.get("unplanned") or lane.get("spine") for lane, _ in paths[0])):
                raise RiderPath("data bits do not share one packed lane path")
        else:
            raise RiderPath(f"data bit has no packed or local driver ({d[0]})")
        sp = B.cpart[sci]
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
        if not self.inputs.get(target, {}).keys().isdisjoint(dst):
            raise RiderError(f"{sink}: overlaps another rider")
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
            first = min(sbits)
            if size != len(sbits) or first % size or sorted(sbits) != list(range(first, first + size)):
                raise RiderPath(f"{spn} data bits are not a single complete {size}-bit source piece")
            lo = first // size * len(dst)
            src = span({"bits": [lo, lo + len(dst) - 1]}, w)
        else:
            src = span(source, w)
        if len(src) != len(dst):
            raise RiderWidth(f"source has {len(src)} bits, target slice has {len(dst)}")
        # A virtual output per data pin and source port preserves leaf-based lane
        # bookkeeping without changing the as-built ABI or creating a second route.
        vkey = (sci, spn, key)
        virt = self.ports[sp].get(vkey)
        if virt is None:
            virt = f"__rider_{spn}_{port}"
            self.ports[sp][vkey] = virt
            self.outputs[sp][(sci, virt)] = (key, w)
        for sb, db in zip(src, dst):
            rd = ("int", sci, virt, sb, d[4]) if not paths else self.append(p, d, paths[0], sci, virt, sb)
            self.inputs[target][db] = (ci, pn, len(self.groups[(ci, pn)]))
            self.groups[(ci, pn)].append(Rider(indices.start, indices, rd, target + (db,)))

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
        B.bitpos[bkey] = prev
        return ("x", d[1], ci, port, bit, *d[5:])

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
        return [self.wire(*bits[i]) for i in range(len(bits))]

    def wire(self, ci, pn, i):
        from bind import short_id
        return short_id(f"rider_{self.B.rel_of(ci)}_{pn}_{i}", 100)


def emit_inputs(B, attached, p, tn, ci, pn, e, lpd, rdo, expr, drv_w, decl, body, lis,
                core_gate_ports, core_reset_gate, bank_values):
    """Extend the data stage banks with the riders, keeping the consumer ABI."""
    from bind import core_input_latch_except_bits, short_id
    import bind_position_bank as PB

    c = B.F.cells[ci]
    depths = list(lpd or [0] * len(e))
    modes = list(rdo)
    for rider in attached:
        i = rider.anchor
        data = [B.sinks[(ci, pn, b)] for b in rider.data]
        anchor = data[0]
        label = f"{p} ({tn}) {B.rel_of(ci)}.{pn}[{rider.data.start}:{rider.data.stop - 1}]"
        exceptions = core_input_latch_except_bits(B.plan, tn, c.module, pn)
        if (any((depths[b], modes[b], b in exceptions, B.sinks[(ci, pn, b)][0])
                != (depths[i], modes[i], i in exceptions, anchor[0]) for b in rider.data)
                or any(x[0] == "x" and x[5:] != anchor[5:] or x[0] == "int" and x[4] != anchor[4] for x in data)):
            B.errors.append(f"PLAN_RIDER_PATH {label}: data bits have different landing, relay or pipe stages")
            return e + ["1'bx"] * len(attached), lpd, rdo
        for bank in ("isp", "r8sp"):
            specs = getattr(B, bank, {})
            if len({specs.get((ci, pn, b)) for b in rider.data}) != 1:
                B.errors.append(f"PLAN_RIDER_PATH {label}: data bits use different pad banks")
                return e + ["1'bx"] * len(attached), lpd, rdo
        if PB.extra(B, ci, pn):
            B.errors.append(f"PLAN_RIDER_PATH {label}: a position bank has no rider path")
            return e + ["1'bx"] * len(attached), lpd, rdo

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
