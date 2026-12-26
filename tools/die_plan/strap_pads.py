#!/usr/bin/env python3
"""strap_pads.py -- PAD-RING 12-25 (KV-PV, COORD): landing pads whose depth is a parent-tied strap, so a new pad table needs no rebuild.

Opt-in per type: plan partition_types[T].strap_pads = [row, ...]; absent = nothing changes.  A row names bits of ONE in-bus, or
("source": "vport_W.out_v_hi" in place of "bus": the leaf's path inside the partition, without the bound module's u_) of one leaf output whose readers inside the partition have kept stages:
  {"bus": "i_vport_E_N_vo", "form": "ring", "bits": [[0, 511]], "lead": 1, "trail": 2, "pad": 40, "note": "..."}
  form "ring"       lead + ot_dp_dly_ram_cnt (SRAM ring, 4..130 cycles, 7-bit strap) + trail; range lead+trail+4 .. lead+trail+130.
                    A pad above 130 therefore needs lead + trail >= pad - 130 fixed stages, or a second ring in front:
  fixed_ring        4..130: one more ring of the same cell with this CONSTANT depth between lead and the strapped ring (its own macro).
                    The range becomes lead+trail+fixed_ring+4 .. +130 with the one strap, e.g. fixed_ring 60: 64 .. 190.
  form "registers"  ot_dp_dly_cnt of 7 kept stages with a 4-bit strap; range 0..7 (no trail).
  span              form registers only: the largest count of the strapped bank, 1..31, default 7 (above 15 the strap has 5 bits).
  lead              also with form registers (not on an out_bus row): fixed kept stages in front of the bank; range lead .. lead+span.
  bits              inclusive ranges of the bus; absent = all payload bits.
  pad               the wanted depth of listed bits that have NO table pad (a ring costs >= 4 cycles, so it is never added silently).
("out_bus": "o_vport_W_N_vqN" in place of "bus") moves a lane's pad to the SENDER: {"out_bus": "...", "form": "ring", "lead": 1, "trail": 1}.
The bank sits before the out-boundary register and carries the lane pad (table cycles minus boundary, stations, landing) that the receiver
would build, minus the receiver's own planned IN stations, which stay there.  The lane's table total is unchanged by the row; a new total
is a new tie value.  One strap strap_r8pad_out_<bus> per out bus, all payload bits, no pad / bits key.  The epoch bit does not pass the
bank: reset must be held, with the clock running, for at least the ring's depth.
("out_bus": "...", "form": "registers", "bits": [[lo, hi], ...]) with bits: one bank per row on those bits only, the others go straight
to the out-boundary register (QC gap registers 12-25: one bus, bit ranges with different depths).  The lane accounting is per bus and
does not see these rows: their strap strap_r8pad_out_<bus>__<n> is tied to the row's key pad (0..span, absent = 0) in every instance, and
whoever asks for a depth above 0 owns the arrival of these bits at the receiver (verify expects the lane's cycles plus the pad on them).
The form is always the row's, never picked from the pad: a new table cannot change the hardware, it can only change tie values or be
refused.  One GROUP = the listed bits of one row with the same source port and the same pad (in every instance of the type) = one strap
strap_r8pad_<bus>_<n> (bind.short_id form), n counted per bus in the order of the lowest bit.  The landed depth of a bit is its bound depth + its pad, as
before; bus_groups.json, bind_sinks.json and the tie-value audit see the tied value.
A source row replaces the kept stages (depth > 0) of every named reader; readers without stages stay as they are.  Its depth is the
table's (INNER:* members), so the key pad is refused there.  Readers in several hard cores get their own copy of the trail stages.
"""
import re

RING_MIN, RING_SPAN, RING_WM = 4, 126, 256
REGS_SPAN = 7
REGS_SPAN_MAX = 31
KEYS = {"bus", "source", "out_bus", "form", "bits", "span", "lead", "trail", "fixed_ring", "pad", "note", "sites_um"}


def rows_of(t):
    return (t or {}).get("strap_pads") or []


def has_ring(t):
    return any(r.get("form") == "ring" for r in rows_of(t))


def stem(row):
    """the name part of the row's straps and banks: the in-bus, or leaf__port of a source row"""
    if sum(k in row for k in ("bus", "source", "out_bus")) != 1:
        raise ValueError(f"strap_pads: a row names either bus or source or out_bus: {row}")
    if "out_bus" in row:
        return row["out_bus"]
    return row["bus"] if "bus" in row else inner_stem(*row["source"].rsplit(".", 1))


def inner_stem(leaf, port):
    return re.sub(r"\W", "_", f"{leaf}__{port}")


def bits_of(row, width):
    """the payload bits a row names; ValueError when a range is not inside the bus or names a bit twice"""
    out = []
    for lo, hi in row.get("bits") or [[0, width - 1]]:
        if not 0 <= lo <= hi < width:
            raise ValueError(f"strap_pads {stem(row)}: bits [{lo}, {hi}] outside the {width}-bit bus")
        out += range(lo, hi + 1)
    if len(set(out)) != len(out):
        raise ValueError(f"strap_pads {stem(row)}: a bit is named twice")
    return out


def base_span(row):
    """(smallest pad = fixed stages, largest strap count) of the row's hardware"""
    more = row.get("fixed_ring")
    if more is not None and (row["form"] != "ring" or not RING_MIN <= int(more) <= RING_MIN + RING_SPAN):
        raise ValueError(f"strap_pads {stem(row)}: fixed_ring {more} needs form ring and {RING_MIN}..{RING_MIN + RING_SPAN} cycles")
    if "span" in row and (row["form"] != "registers" or type(row["span"]) is not int or not 1 <= row["span"] <= REGS_SPAN_MAX):
        raise ValueError(f"strap_pads {stem(row)}: span {row['span']!r} needs form registers and 1..{REGS_SPAN_MAX}")
    if row["form"] == "ring":
        return int(row.get("lead", 0)) + int(row.get("trail", 0)) + int(more or 0) + RING_MIN, RING_SPAN
    if row["form"] == "registers":
        if row.get("trail"):
            raise ValueError(f"strap_pads {stem(row)}: trail belongs to form ring")
        if row.get("lead") and "out_bus" in row:
            raise ValueError(f"strap_pads {stem(row)}: lead is not possible on an out_bus row of form registers")
        return int(row.get("lead", 0)), int(row.get("span", REGS_SPAN))
    raise ValueError(f"strap_pads {stem(row)}: form {row['form']!r} is not ring or registers")


def annotate_out(B, lane_pad):
    """out_bus rows: the lane pad becomes source cycles of the lane (L["internal_source_ring_cycles"]), so the receiver builds only
    its own planned IN stations.  -> {(part, out bus): (pad, width, row)}; every refused row is a ValueError"""
    out = {}
    for part, pr in sorted(B.parts.items()):
        tn = pr.get("type")
        for row in rows_of(getattr(B, "types", {}).get(tn)):
            if "out_bus" not in row or "bits" in row:
                continue
            bus, (base, span) = stem(row), base_span(row)
            bad = sorted((set(row) - KEYS) | (set(row) & {"bits", "pad"}))
            if bad:
                raise ValueError(f"{tn} strap_pads: out_bus {bus}: keys {bad} are not allowed (the depth is the lane's table total)")
            links = [L for L in B.out_bus.get(part, []) if L.get("oname") == bus]
            if len(links) != 1 or not links[0].get("lane") or links[0].get("spine") or links[0].get("plan") or (part, bus) in out:
                raise ValueError(f"{tn} strap_pads: {part} needs exactly one plan lane and one row for out_bus {bus}")
            L = links[0]
            dst = B.types.get((B.parts.get(L.get("dst")) or {}).get("type")) or {}
            keep = max((len(e.get("regs_um") or []) for e in dst.get("internal_stations") or []
                        if e.get("conn") == f"bus:{L['iname']}" and not e.get("core")), default=0)
            pad = lane_pad(L) - keep
            if not base <= pad <= base + span:
                raise ValueError(f"{tn} strap_pads: lane {L['lane']} {part}.{bus}: {pad} cycles are left for the sender (table "
                                 f"{L.get('cycles')}, receiver stations {keep}), outside {base}..{base + span} of this {row['form']} form")
            L["internal_source_ring_cycles"] = pad
            out[(part, bus)] = (pad, L["width"], row)
    return out


def out_bit_sites(B, by_type, short_id):
    """out_bus rows with bits: -> ({(part, out bus): [(site, bits, count)]}, {type: {site: record}}); the count is the row's pad, 0 without"""
    hit, sites = {}, {}
    for tn, ps in sorted(by_type.items()):
        seq, named = {}, set()
        for row in rows_of(B.types.get(tn)):
            if "out_bus" not in row or "bits" not in row:
                continue
            bus, (base, span) = stem(row), base_span(row)
            bad, pad = sorted(set(row) - KEYS), row.get("pad", 0)
            if bad or row["form"] != "registers":
                raise ValueError(f"{tn} strap_pads: out_bus {bus} with bits takes form registers and no {bad or 'ring'}")
            if type(pad) is not int or not base <= pad <= base + span:
                raise ValueError(f"{tn} strap_pads: out_bus {bus} with bits: pad {pad!r} is outside {base}..{base + span}")
            widths = {p: [L["width"] for L in B.out_bus.get(p, []) if L.get("oname") == bus and not L.get("spine") and not L.get("plan")] for p in ps}
            if any(len(w) != 1 for w in widths.values()):
                raise ValueError(f"{tn} strap_pads: out_bus {bus} must exist once in every instance: {widths}")
            if any((p, bus) in getattr(B, "strap_out_pads", {}) for p in ps):
                raise ValueError(f"{tn} strap_pads: out_bus {bus} has a row for the whole bus and one with bits")
            js = bits_of(row, min(w[0] for w in widths.values()))
            if named & {(bus, j) for j in js}:
                raise ValueError(f"{tn} strap_pads: out_bus {bus}: a bit is named by two rows")
            named |= {(bus, j) for j in js}
            n = seq[bus] = seq.get(bus, -1) + 1
            site = short_id(f"strap_r8pad_out_{bus}__{n}", 80)
            if site in sites.get(tn, {}):
                raise ValueError(f"{tn} strap_pads: strap name {site} collides")
            sites.setdefault(tn, {})[site] = dict(
                kind="strap_pad", form="registers", bus=bus, inner=False, out=True, bits=js, width=len(js), source="", base=base, span=span,
                lead=0, trail=0, fixed_ring=0, pads={p: pad for p in ps}, counts={p: pad - base for p in ps}, used=[pad - base])
            for p in ps:
                hit.setdefault((p, bus), []).append((site, js, pad - base))
    return hit, sites


def out_bits_rtl(name, width, recs, src):
    """-> (decl, body, wire): the driven bus src with one bank per (site, record) of out_bit_sites(); other bits pass unchanged"""
    decl, body, by = [f"    wire [{width - 1}:0] obp_{name};"], [f"    assign obp_{name} = {src};"], {}
    for site, rec in recs:
        d, b, nb = bank_rtl(site, rec, sig=f"obp_{name}")
        decl += d
        body += b
        by.update({j: f"{nb}[{k}]" for k, j in enumerate(rec["bits"])})
    decl.append(f"    wire [{width - 1}:0] obq_{name};")
    body.append(f"    assign obq_{name} = {{" + ", ".join(by.get(j, f"obp_{name}[{j}]") for j in reversed(range(width))) + "};")
    return decl, body, f"obq_{name}"


def out_sites(B, by_type, short_id):
    """-> ({(part, out bus): (site, count)}, {type: {site: record}}) of the lanes annotate_out() took"""
    hit, sites = {}, {}
    for (part, bus), (pad, width, row) in sorted(getattr(B, "strap_out_pads", {}).items()):
        tn, (base, span) = B.parts[part]["type"], base_span(row)
        site = short_id(f"strap_r8pad_out_{bus}", 80)
        rec = sites.setdefault(tn, {}).setdefault(site, dict(
            kind="strap_pad", form=row["form"], bus=bus, inner=False, out=True, bits=list(range(width)), width=width, source="", base=base,
            span=span, lead=int(row.get("lead", 0)), trail=int(row.get("trail", 0)), fixed_ring=int(row.get("fixed_ring", 0)), pads={}, counts={}, used=[]))
        if rec["bus"] != bus:
            raise ValueError(f"{tn} strap_pads: strap name {site} collides")
        rec["width"] = max(rec["width"], width)              # split variants may use fewer bits: each emits its own width
        rec["bits"] = list(range(rec["width"]))
        rec["pads"][part], rec["counts"][part] = pad, pad - base
        rec["used"] = sorted(set(rec["counts"].values()))
        hit[(part, bus)] = (site, pad - base)
    return hit, sites


def plan_sites(B, by_type, short_id):
    """-> (bus bits {(ci, port, bit): (site, base, span, count)}, source bits (same form), {type: {site: record}},
    {(type, site): [(lane bit, (leaf, port, bit))]}); sets the wanted depth of unpadded bits in B.sinks.
    Every refused row, bit or pad is a ValueError: the bind stops, nothing keeps its old hardware silently."""
    hit, hin, sites, readers = {}, {}, {}, {}
    for tn, ps in sorted(by_type.items()):
        rows = [r for r in rows_of(B.types.get(tn)) if "out_bus" not in r]
        if not rows:
            continue
        lanes, uses = {}, {p: {} for p in ps}      # p -> (bus, bit) -> {(rel, port, i): (ci, d)}
        nested = {p: set() for p in ps}
        for p in ps:
            for L in B.in_bus[p]:
                lanes.setdefault(p, {})[L["iname"]] = L

            def nest(d):
                for x in d[1]:
                    if x and x[0] == "x":
                        L, j = B.bitpos[(x[1], p, x[2], x[3], x[4])]
                        nested[p].add((L["iname"], j))
                    elif x and x[0] == "int" and x[4]:
                        nested[p].add((inner_stem(B.rel_of(x[1]), x[2]), x[3]))
                    elif x and x[0] in ("or", "and"):
                        nest(x)
            for ci in B.members[p]:
                r = B.rel_of(ci)
                for pn, bits in B.F.cells[ci].ports.items():
                    if B.G.dirs[ci].get(pn) != "input":
                        lanes.setdefault(p, {})[r, pn] = dict(width=len(bits))
                for pn, bits in B.F.cells[ci].ports.items():
                    if B.G.dirs[ci].get(pn) != "input":
                        continue
                    for i in range(len(bits)):
                        d = B.sinks[(ci, pn, i)]
                        if d[0] in ("or", "and"):
                            nest(d)
                        if d[0] == "x":
                            L, j = B.bitpos[(d[1], p, d[2], d[3], d[4])]
                            uses[p].setdefault((L["iname"], j), {})[(r, pn, i)] = (ci, d)
                        elif d[0] == "int" and d[4]:
                            uses[p].setdefault((inner_stem(B.rel_of(d[1]), d[2]), d[3]), {})[(r, pn, i)] = (ci, d)
        named, seq = {}, {}
        for row in rows:
            unknown = set(row) - KEYS
            if unknown:
                raise ValueError(f"{tn} strap_pads: unknown keys {sorted(unknown)}")
            bus, (base, span) = stem(row), base_span(row)
            inner = "source" in row
            key = tuple(row["source"].rsplit(".", 1)) if inner else bus
            if inner and row.get("pad"):
                raise ValueError(f"{tn} strap_pads: {bus}: a source row takes its depth from the bind, not from pad")
            groups = {}
            for p in ps:
                L = lanes.get(p, {}).get(key)
                if L is None or L.get("spine"):
                    raise ValueError(f"{tn} strap_pads: {p} has no {'leaf output' if inner else 'in-bus'} {bus}")
            for j in bits_of(row, lanes[ps[0]][key]["width"]):
                k = (bus, j)
                if k in named:
                    raise ValueError(f"{tn} strap_pads: {bus}[{j}] is named by two rows")
                named[k] = row
                first = uses[ps[0]].get(k, {})
                if not first:
                    raise ValueError(f"{tn} strap_pads: {bus}[{j}] reaches no input of {ps[0]}")
                if any(k in nested[p] for p in ps):
                    raise ValueError(f"{tn} strap_pads: {bus}[{j}] ends in an or / and of several drivers")
                if any(set(uses[p].get(k, {})) != set(first) for p in ps):
                    raise ValueError(f"{tn} strap_pads: {bus}[{j}] has other readers in another instance")
                for u, (c0, d0) in first.items():
                    pads = []
                    for p in ps:
                        ci, d = uses[p][k][u]
                        if getattr(B, "die_bits", {}).get((ci, u[1], u[2])):
                            raise ValueError(f"{tn} strap_pads: {bus}[{j}] also owes die stages (land_pad_at_die)")
                        pad = d[4] if inner else d[7] if len(d) > 7 else 0
                        if not pad and row.get("pad"):
                            pad = int(row["pad"])
                            B.sinks[(ci, u[1], u[2])] = tuple(d[:7]) + (pad,)
                        if not base <= pad <= base + span:
                            raise ValueError(f"{tn} strap_pads: {p} {bus}[{j}] -> {u[0]}.{u[1]}[{u[2]}]: pad {pad} is outside "
                                             f"{base}..{base + span} of this {row['form']} form"
                                             + ("; a ring needs a wanted depth (key pad)" if not pad else ""))
                        pads.append(pad)
                    src = row["source"] if inner else f"{B.F.cells[d0[2]].path}.{d0[3]}"
                    groups.setdefault((src, tuple(pads)), []).append((j, u))
            for (src, pads), mem in sorted(groups.items(), key=lambda g: min(g[1])):
                n = seq[bus] = seq.get(bus, -1) + 1
                site = short_id(f"strap_r8pad_{bus}__{n}", 80)
                if site in sites.get(tn, {}):
                    raise ValueError(f"{tn} strap_pads: strap name {site} collides")
                js = sorted({j for j, _u in mem})
                counts = {p: v - base for p, v in zip(ps, pads)}
                sites.setdefault(tn, {})[site] = dict(
                    kind="strap_pad", form=row["form"], bus=bus, inner=inner, bits=js, width=len(js), source=src, base=base, span=span,
                    lead=int(row.get("lead", 0)), trail=int(row.get("trail", 0)), fixed_ring=int(row.get("fixed_ring", 0)), pads=dict(zip(ps, pads)), counts=counts,
                    used=sorted(set(counts.values())))
                readers[(tn, site)] = sorted(mem)
                for j, u in mem:
                    for p in ps:
                        (hin if inner else hit)[(uses[p][(bus, j)][u][0], u[1], u[2])] = (site, base, span, counts[p])
    return hit, hin, sites, readers


def bank_rtl(site, rec, sig=None, split=False, src=None):
    """-> (decl lines, body lines, output wire): one bank per site over the source bits; output bit k = rec['bits'][k].
    sig = driving wire (default <bus>_q); src = the whole driving expression, MSB first, instead of sig; split = the trail stages are the emitter's per-core copies, the output is the ring's"""
    W, nb = rec["width"], f"r8b_{site}"
    sig = sig or f"{rec['bus']}_q"
    src = src or "{" + ", ".join(f"{sig}[{j}]" for j in reversed(rec["bits"])) + "}"
    decl, body = [f"    wire [{W - 1}:0] {nb};"], []
    if rec["form"] == "registers":
        if rec.get("lead"):
            decl.append(f"    wire [{W - 1}:0] {nb}_i;")
            body.append(f"    ot_dp_dly #(.W({W}), .D({rec['lead']})) u_{nb}_f (.clk(clk), .d({src}), .q({nb}_i));  // strap_pads lead")
            src = f"{nb}_i"
        cw = f", .CW({int(rec['span']).bit_length()})" if int(rec["span"]).bit_length() > 4 else ""
        body.append(f"    ot_dp_dly_cnt #(.W({W}), .DMAX({rec['span']}){cw}) u_{nb} (.clk(clk), .strap_cnt({site}), .d({src}), "
                    f".q({nb}));  // strap_pads registers (pad = {str(rec['lead']) + ' + ' if rec.get('lead') else ''}{site})")
        return decl, body, nb
    decl += [f"    wire [{W - 1}:0] {nb}_i;", f"    wire [{W - 1}:0] {nb}_o;"] + ([f"    wire [{W - 1}:0] {nb}_x;"] if rec.get("fixed_ring") else [])
    if rec["lead"]:
        body.append(f"    ot_dp_dly #(.W({W}), .D({rec['lead']})) u_{nb}_f (.clk(clk), .d({src}), .q({nb}_i));  // strap_pads lead")
    else:
        body.append(f"    assign {nb}_i = {src};")
    for s in range((W + RING_WM - 1) // RING_WM):
        lo, hi = s * RING_WM, min(W, (s + 1) * RING_WM)
        if rec.get("fixed_ring"):
            body.append(f"    ot_dp_dly_ram_cnt #(.W({hi - lo})) u_{nb}_x{s} (.clk(clk), .strap_cnt(7'd{rec['fixed_ring'] - RING_MIN}), "
                        f".d({nb}_i[{hi - 1}:{lo}]), .q({nb}_x[{hi - 1}:{lo}]));  // strap_pads ring of {rec['bus']} (fixed {rec['fixed_ring']})")
        body.append(f"    ot_dp_dly_ram_cnt #(.W({hi - lo})) u_{nb}_s{s} (.clk(clk), .strap_cnt({site}), .d({nb}_{'x' if rec.get('fixed_ring') else 'i'}[{hi - 1}:{lo}]), "
                    f".q({nb}_o[{hi - 1}:{lo}]));  // strap_pads ring of {rec['bus']} (pad = {rec['base']} + {site})")
    if split:
        return [d for d in decl if d != f"    wire [{W - 1}:0] {nb};"], body, f"{nb}_o"
    if rec["trail"]:
        body.append(f"    ot_dp_dly #(.W({W}), .D({rec['trail']})) u_{nb}_t (.clk(clk), .d({nb}_o), .q({nb}));  // strap_pads trail")
    else:
        body.append(f"    assign {nb} = {nb}_o;")
    return decl, body, nb
