"""Wire planned early-core clocks into the actual kit-only bound leaf pins.

The source bind remains unchanged. Each declared clock input has a real child
clock consumer before synthesis, preserving the planned ABI without keep cells.
"""
import re

def rtl_wired(receipt):
    """True when wire() changed the bound source (a private kit copy is needed)."""
    return any(r.get("mode", "rtl") == "rtl" for r in receipt)


# DIE-QC-68/TYPES 11-04 (QC CB kit_rtl "core clock clk_c0: expected one bound leaf u_t22, got 0", 17 types): the QC bind
# flattens the as-built tile c16_E0_0.u_t_2_2 to the native leaf `qfd_tile_nk_rp2_romleaf_rr u_u_t_2_2`, with its 38
# clock-entry ports all on clk, while the plan places the A0 hard core `u_t22` = qfd_tile_nk_a0c.  The core module is that
# native body with the entries as internal nets of one `ck` (rtl/physical/a0_core/qfd_tile_nk_a0c.sv): same data ports,
# same cycles.  In the private kit copy only (the source bind stays immutable) the native leaf becomes the planned core,
# so a kit can never build around the native tile.  Exact master pairs only; anything else fails closed.
NATIVE_CORE_BODY = {"qfd_tile_nk_a0c": "qfd_tile_nk_rp2_romleaf_rr", "qfd_tile_nl_a0c": "qfd_tile_nl_rp2_romleaf_rr"}


def swap_native_cores(bound, hard_cores):
    """-> (bound, receipt): each planned A0 core u_t<r><c> replaces its native bound leaf u_u_t_<r>_<c> (see above)."""
    bound, receipt = swap_ahub_boundary(bound, hard_cores)
    for core in hard_cores or []:
        master, inst = core.get("module"), core.get("inst", "")
        name = re.fullmatch(r"u_t(\d)(\d)", inst)
        if master not in NATIVE_CORE_BODY or not name:
            continue
        leaf = f"u_u_t_{name.group(1)}_{name.group(2)}"
        heads = list(re.finditer(r"^([ \t]+)(\w+)[ \t]+" + leaf + r"[ \t]*\(", bound, re.M))
        if len(heads) != 1:
            raise ValueError(f"core {inst}: expected one native leaf {leaf}, got {len(heads)}")
        head = heads[0]
        if head.group(2) != NATIVE_CORE_BODY[master]:
            raise ValueError(f"core {inst} ({master}): native leaf {leaf} is {head.group(2)}, "
                             f"expected {NATIVE_CORE_BODY[master]}")
        end = bound.find("\n    );", head.end())
        if end < 0:
            raise ValueError(f"core {inst}: unclosed native leaf {leaf}")
        body = bound[head.end():end]
        clocks = re.findall(r"^[ \t]*\.(ck\w*)\(([^()]*)\),?[ \t]*$", body, re.M)
        nets = {net.strip() for _, net in clocks}
        if "ck" not in {pin for pin, _ in clocks} or len(nets) != 1:
            raise ValueError(f"core {inst}: native clock entries of {leaf} are not one net: {sorted(nets)}")
        body = re.sub(r"^[ \t]*\.ck_\w+\([^()]*\),?[ \t]*\n", "", body, flags=re.M)
        bound = bound[:head.start()] + f"{head.group(1)}{master} {inst} (" + body + bound[end:]
        receipt.append(dict(inst=inst, module=master, native_leaf=leaf, native_module=head.group(2),
                            clock_entries_merged=len(clocks), clock_net=nets.pop(), cycles_changed=0))
    return bound, receipt


def _sv_id(s):
    s = re.sub(r"[^A-Za-z0-9_]", "_", s)
    s = re.sub(r"_+", "_", s).strip("_")
    return s if s and not s[0].isdigit() else "n" + s


def equal_stage_chains(bound, inst, port, names, nets):
    """ASTK-MERGE-1122 (kv3_hub_Eo/Wo astk reset reach): the bind gave every native pin of a merged core port its own
    relay_depth chain (u_y_xd_<inst>_<pin>_0_<s> -> lp_<inst>_<pin>_0).  The chains are one net when each pin's
    connection is its chain output, all chains have the same stage count and the same first-stage input.  -> the net of
    the port's own pin (else the first pin), or None (anything else stays an error)."""
    sid, depth, src, out = _sv_id(inst), None, None, {}
    for name in names:
        lp = f"lp_{sid}_{_sv_id(name)}_0"
        got = [n for n in nets if re.fullmatch(re.escape(lp) + r"(?:\[0\])?", n)]
        stages = re.findall(r"\bu_y_xd_" + re.escape(sid + "_" + _sv_id(name)) + r"_0_(\d+)\s*\(\s*\.clk\([^()]*\),\s*\.d\(([^()]*)\)", bound)
        if len(got) != 1 or not stages:
            return None
        first = [d.strip() for s_, d in stages if s_ == "0"]
        if len(first) != 1 or (depth is not None and len(stages) != depth) or (src is not None and first[0] != src):
            return None
        depth, src, out[name] = len(stages), first[0], got[0]
    if set(out.values()) != set(nets):
        return None
    return out.get(port) or out[names[0]]


def adapt_core_ports(bound, hard_cores):
    """-> (bound, receipt): a plan core with native_port_adapter has a different port form from the leaves the bind
    wired (DIE-KV-69 11-04, kv3_astk).  In the private kit copy, each merge group becomes one connection, which must
    be one net already, and each tie names a core input.  Same cycles; anything else fails closed."""
    receipt = []
    for core in hard_cores or []:
        spec = core.get("native_port_adapter")
        if not spec:
            continue
        inst, master = "u_" + core["inst"], core["module"]
        heads = list(re.finditer(r"^([ \t]+)" + re.escape(master) + r"(?:[ \t]+#\([^\n]*\))?[ \t]+" + re.escape(inst) + r"[ \t]*\(", bound, re.M))
        if len(heads) != 1:
            raise ValueError(f"core {core['inst']}: expected one {master} {inst}, got {len(heads)}")
        head = heads[0]
        end = bound.find("\n" + head.group(1) + ");", head.end())
        if end < 0:
            raise ValueError(f"core {core['inst']}: unclosed instance")
        body = bound[head.end():end]
        rows = []
        for port, names in spec.get("merge", {}).items():
            nets = set()
            for name in names:
                body, n = re.subn(r"^[ \t]*\." + name + r"\(([^()]*)\),?[ \t]*\n?",
                                  lambda m: nets.add(m.group(1).strip()) or "", body, flags=re.M)
                if n != 1:
                    raise ValueError(f"core {core['inst']}: merge pin {name} found {n} times")
            if len(nets) != 1:
                net = equal_stage_chains(bound, core["inst"], port, names, nets)
                if net is None:
                    raise ValueError(f"core {core['inst']}: {port} merge group is not one net: {sorted(nets)}")
                nets = {net}
            rows.append((port, nets.pop()))
        for port, value in spec.get("tie", {}).items():
            if re.search(r"\." + port + r"\(", body):
                raise ValueError(f"core {core['inst']}: tie {port} is already connected")
            rows.append((port, value))
        # Explicit dead consumer bits may be omitted by a physical child. The
        # native producer remains intact; only this opted-in connection narrows.
        slices = []
        for port, rule in spec.get("slice", {}).items():
            if not isinstance(rule, dict) or set(rule) != {"msb", "lsb", "source_width", "evidence"}:
                raise ValueError(f"core {core['inst']}: slice {port} needs exact bounds, source width and evidence")
            hi, lo, width = rule["msb"], rule["lsb"], rule["source_width"]
            if (any(type(v) is not int for v in (hi, lo, width)) or
                    not width > hi >= lo >= 0 or not isinstance(rule["evidence"], str) or not rule["evidence"].strip()):
                raise ValueError(f"core {core['inst']}: invalid slice {port}: {rule}")
            matches = list(re.finditer(r"^[ \t]*\." + re.escape(port) + r"\(([^()]*)\),?[ \t]*(?:\n|$)", body, re.M))
            if len(matches) != 1:
                raise ValueError(f"core {core['inst']}: slice pin {port} found {len(matches)} times")
            match = matches[0]
            source = match.group(1).strip()
            net_match = re.fullmatch(r"([A-Za-z_$][A-Za-z0-9_$]*)(?:\[(\d+):(\d+)\])?", source)
            if not net_match or (net_match.group(2) is not None and
                    (int(net_match.group(2)), int(net_match.group(3))) != (width - 1, 0)):
                raise ValueError(f"core {core['inst']}: slice {port} requires a simple net or exact [{width-1}:0] selection: {source}")
            net = net_match.group(1)
            # Limit declarations to this actual containing module. Reject a
            # parameterized, ascending or inconsistent range rather than guess.
            starts = list(re.finditer(r"^\s*module\b", bound[:head.start()], re.M))
            if not starts:
                raise ValueError(f"core {core['inst']}: slice {port} has no containing module")
            scope = bound[starts[-1].start():head.start()]
            declared = []
            for decl in re.finditer(r"\b(?:wire|logic|reg)\s+(?:signed\s+)?\[\s*(\d+)\s*:\s*(\d+)\s*\]\s*([^;]+);", scope):
                names = [v.strip() for v in decl.group(3).split(",")]
                if net in names:
                    declared.append((int(decl.group(1)), int(decl.group(2))))
            if not declared or set(declared) != {(width - 1, 0)}:
                raise ValueError(f"core {core['inst']}: slice {port} native {net} needs [{width-1}:0], found {declared}")
            body = body[:match.start()] + body[match.end():]
            rows.append((port, f"{net}[{hi}:{lo}]"))
            slices.append(dict(port=port, net=net, source_width=width, msb=hi, lsb=lo, evidence=rule["evidence"]))
        body = body.rstrip().rstrip(",")
        add = ",\n".join(f"{head.group(1)}    .{p}({v})" for p, v in rows)
        bound = bound[:head.end()] + body + ",\n" + add + bound[end:]
        receipt.append(dict(inst=core["inst"], module=master, ports=[p for p, _ in rows], cycles_changed=0, **({"slices": slices} if slices else {})))
    return bound, receipt


# DIE-HBM-90-TNAME 11-07 (class (h): HBM q_su00/10/20/30 (+pv1) and q_hub_ne kit_rtl "core clock clk_c0: expected one
# u_u_su_Q0_pretree.clk_ctl connection" / "clk_c6: expected one u_u_hb_vms_Q_q0.clk connection"): the plan tap names the
# clock pin of the PLAN master (ot_hbm_su_static_pgslice_lg__pretree.clk_ctl, hfd_hgi_vms_glue_nw_t.clk), but the bind of
# record keeps the NATIVE body as the leaf (ot_hnx_su_pretree__rst .pretree_clk(clk); hfd_hgi_vms_static_SE_glue
# .clk_hub(clk) .clk_replay(clk) .clk_ring({clk, clk})).  The plan master is wiring around that body with ONE clock (the
# vms tile tops merge clk_hub/clk_ring/clk_replay into clk, hfd_hgi_vms_glue_tiles.sv; the pretree wrapper wires clk_ctl to
# the body's one clock), so on the native leaf the plan pin is the set of the leaf's clock entries.  Taken only when
# (1) the leaf master is not a plan master of that core, (2) the leaf has no connection of the plan pin, (3) the plan taps
# no other pin of that core, (4) every clock-named pin of the leaf is connected only to the type clock net, and at least
# one is.  Anything else fails closed as before.  Same clock net, same cycles.
CLOCK_PIN_RE = re.compile(r"(?:^|_)(?:clk|ck)(?:_|$|\d)")


def native_clock_entries(body, clock_net):
    """-> [(match, pin)] of the clock-named connections of a native leaf body; each must be on `clock_net` only."""
    out, other = [], []
    for m in re.finditer(r"(\.(\w+)\s*\()([^()]*)(\))", body):
        pin, expr = m.group(2), m.group(3).strip()
        if not CLOCK_PIN_RE.search(pin):
            continue
        nets = [x.strip() for x in expr.strip("{}").split(",")] if expr.startswith("{") and expr.endswith("}") else [expr]
        if expr and all(n == clock_net for n in nets):
            out.append((m, pin))
        else:
            other.append(f"{pin}({expr})")
    if other:
        raise ValueError(f"native clock pins not on {clock_net}: {other[:4]}")
    return out


def wire(bound, module, rows, leaf_id=None, core_masters=None, clock_net="clk"):
    """leaf_id: the binder's own leaf-instance naming (bind.py passes short_id("u_" + inst, 90)).  DIE-HBM-90-ISTA 11-07
    (HBM q_hub_nw kit_rtl "core clock clk_c1: expected one bound leaf u_hb_coll_Q_ring_ag__q0, got 0"): the bind emits
    the plan core u_hb_coll_Q_ring_ag__q0 as leaf u_u_hb_coll_Q_ring_ag_q0 (sv_id folds "__" to "_"), so neither the plan
    name nor u_<plan name> is in the bound text.  That exact name is one more candidate; one match is still required.
    core_masters: {row instance: {plan module, physical_master}} (bind.py) enables the native clock entries rule above."""
    ports = {}
    receipt = []
    consumers = set()
    merged_done = set()                          # (instance, pin) wired by a MERGED_BUS_1108 base-name rewrite
    for port, physical_inst, pin, _early, _insertion in rows:
        if (physical_inst, pin) in merged_done:
            continue
        # LP_STAR_1104 (KW6-CLASS, S81 *_LP__t* kit_rtl): a plan tap `<inst>` with no pin takes every clock pin of the
        # core (gen_phys.core_tap_rows, clock_taps.tcl `port inst *`).  No single RTL connection names that, so the kit
        # source keeps the bind's clock connections and clock_taps.tcl hangs the pins on the wrapper port, as for a
        # nested leaf below.
        if pin == "*":
            receipt.append(dict(port=port, instance=physical_inst, pin=pin, previous_net=None, mode="physical_tap"))
            continue
        # The plan wrapper owns u_bound. Physical specialization may name it;
        # otherwise the binder's native leaf instances have their standard u_ prefix.
        candidates = ([physical_inst[len("u_bound."):]] if physical_inst.startswith("u_bound.")
                      else [physical_inst, "u_" + physical_inst])
        if leaf_id and "." not in physical_inst and leaf_id(physical_inst) not in candidates:
            candidates.append(leaf_id(physical_inst))
        if all("." in c for c in candidates):
            # NESTED_LEAF_1101 (FLOW-21, KIT-WAVE-14: S81 kit_rtl failed on every type whose core clock reaches a leaf
            # inside a bound child, e.g. u_r2.u_e10 / u_lf.u_ve.u_m).  The pin sits in a child module shared with other
            # instances, so the kit source keeps the bind's own clock connection (as before 66c713ed6); the planned
            # early-core tap stays a wrapper port that clock_taps.tcl hangs the pin on, as for every kit before.
            receipt.append(dict(port=port, instance=physical_inst, pin=pin, previous_net=None, mode="physical_tap"))
            continue
        found = []
        for local in candidates:
            if "." in local:
                continue
            pat = re.compile(r"^[ \t]+(\w+)(?:[ \t]+#\([^\n]*\))?[ \t]+" +
                             re.escape(local) + r"[ \t]*\(", re.M)
            found.extend((local, h) for h in pat.finditer(bound))
        if len(found) != 1:
            raise ValueError(f"core clock {port}: expected one bound leaf {physical_inst}, got {len(found)}")
        local, h = found[0]
        body_start = h.end()
        depth, body_end = 1, body_start
        while depth and body_end < len(bound):
            if bound[body_end] == "(":
                depth += 1
            elif bound[body_end] == ")":
                depth -= 1
            body_end += 1
        if depth:
            raise ValueError(f"core clock {port}: unclosed instance {local}")
        body_end -= 1
        original_body = bound[body_start:body_end]
        conn = re.compile(r"(\." + re.escape(pin) + r"\s*\()([^()]+)(\))")
        matches = list(conn.finditer(original_body))
        # BIT0_PIN_1106 (KV-SLGLAND-1, kv3_pv*/kv3_hgi*/kv3_hg* early core taps): a hard core whose clock port is a
        # one-bit bus names its LEF/lib pin `<base>[0]` (kv3_pv_pair s1__clk, bit_width 1), and that is what the plan
        # tap and clock_taps.tcl use, but the bound RTL connects the port by its base name (`.s1__clk(clk)`).  With no
        # `.<base>[0](` connection, the one `.<base>(` connection is the consumer.  Fails closed when the plan also taps
        # another bit of that base on this instance (then the port is wider and a base-name swap would move every bit).
        bit0 = re.fullmatch(r"(\w+)\[(\d+)\]", pin)
        if bit0 and bit0.group(2) != "0" and not any(r[0] == port and r[1] == physical_inst and r[2] == f"{bit0.group(1)}[0]"
                                                     for r in rows):
            bit0 = None                          # bit k > 0 alone: no base-name rule (MERGED_BUS_1108 needs bit 0 on the port)
        if not matches and bit0:
            base = bit0.group(1)
            other = [r for r in rows if r[1] == physical_inst and r[2] != pin and re.fullmatch(re.escape(base) + r"\[\d+\]", r[2])]
            # MERGED_BUS_1108 (DIE-HBM-92-GEN 11-08, HBM q_b100..q_b103 / q_b101_nw kit_rtl: the merged tap clk_c0 of
            # u_hb_idx__s_Q_r0c0_k0h1 takes clk_pair[0] AND clk_pair[1] of ot_hbm_idx_score_hcol_h1, bound as
            # `.clk_pair({clk, clk})`).  When every planned bit of the base is on this SAME port, the bits are exactly
            # 0..n-1 and the bound connection is n copies of the clock net only ({clk, clk} / {n{clk}}), each copy moves to
            # the port: every bit keeps its own consumer pin on one net, nothing else changes.  PER_BIT_PORT_1125 (KV-OWN-HUB-R2,
            # kv3_hub_C R6 kit_rtl "clk_c0: u_ahub.ck has more than one planned bit"): the qkd_ahub ck7 view has seven ck pins
            # tapped on seven ports clk_c0, clk_c2..clk_c7 (core_tap_rows), bound `.ck({7{clk}})` by swap_ahub_boundary; then
            # bit b takes its own port, `.ck({clk_c7, .., clk_c0})` (msb first): one consumer pin per tap port, same clock
            # domain, no cycles.  Any other shape (a gap, a bit tapped twice, a non-clock term) still refuses.
            if other:
                bits = sorted([int(bit0.group(2))] + [int(re.fullmatch(re.escape(base) + r"\[(\d+)\]", r[2]).group(1)) for r in other])
                bm = list(re.compile(r"(\." + re.escape(base) + r"\s*\()([^()]+)(\))").finditer(original_body))
                cn = re.escape(clock_net)
                expr = bm[0].group(2).strip() if len(bm) == 1 else ""
                rep_n = re.fullmatch(r"\{\s*(\d+)\s*\{\s*" + cn + r"\s*\}\s*\}", expr)
                n = (int(rep_n.group(1)) if rep_n else
                     len(expr[1:-1].split(",")) if re.fullmatch(r"\{\s*" + cn + r"(?:\s*,\s*" + cn + r")*\s*\}", expr) else 0)
                bitport = {int(bit0.group(2)): port}
                bitport.update({int(re.fullmatch(re.escape(base) + r"\[(\d+)\]", r[2]).group(1)): r[0] for r in other})
                if not (bits == list(range(len(bits))) and n == len(bits)):
                    raise ValueError(f"core clock {port}: {local}.{base} has more than one planned bit, base-name wiring refused")
                if any((local, f"{base}[{b}]") in consumers for b in bits):
                    raise ValueError(f"core clock {port}: duplicate consumer {local}.{base}")
                if any(p in ports and ports[p] != "input" for p in bitport.values()):
                    raise ValueError(f"core clock {port}: conflicting port")
                for p in bitport.values():
                    ports[p] = "input"
                m = bm[0]
                if len(set(bitport.values())) == 1:
                    new = re.sub(r"\b" + cn + r"\b", port, m.group(2))
                    rule = "merged_bus_base"
                else:
                    new = "{" + ", ".join(bitport[b] for b in reversed(bits)) + "}"
                    rule = "per_bit_port"
                body = original_body[:m.start(2)] + new + original_body[m.end(2):]
                bound = bound[:body_start] + body + bound[body_end:]
                for b in bits:
                    consumers.add((local, f"{base}[{b}]"))
                    merged_done.add((physical_inst, f"{base}[{b}]"))
                    receipt.append(dict(port=bitport[b], instance=local, pin=f"{base}[{b}]", previous_net=expr, mode="rtl",
                                        rule=rule))
                continue
            conn = re.compile(r"(\." + re.escape(base) + r"\s*\()([^()]+)(\))")
            matches = list(conn.finditer(original_body))
        masters = (core_masters or {}).get(physical_inst)
        if not matches and masters and h.group(1) not in masters:
            others = {r[2] for r in rows if r[1] == physical_inst and r[2] != pin}
            if others:
                raise ValueError(f"core clock {port}: {local} ({h.group(1)}) is the native body of {sorted(masters)} and "
                                 f"the plan taps more than one pin of it {sorted(others | {pin})}: no native mapping")
            try:
                entries = native_clock_entries(original_body, clock_net)
            except ValueError as exc:
                raise ValueError(f"core clock {port}: {local} ({h.group(1)}): {exc}") from exc
            if not entries:
                raise ValueError(f"core clock {port}: expected one {local}.{pin} connection")
            if any((local, p) in consumers for _m, p in entries):
                raise ValueError(f"core clock {port}: duplicate consumer {local}")
            if port in ports and ports[port] != "input":
                raise ValueError(f"core clock {port}: conflicting port")
            ports[port] = "input"
            body = original_body
            for m, p in reversed(entries):
                new = re.sub(r"\b" + re.escape(clock_net) + r"\b", port, m.group(3))
                body = body[:m.start(3)] + new + body[m.end(3):]
                consumers.add((local, p))
            bound = bound[:body_start] + body + bound[body_end:]
            receipt.extend(dict(port=port, instance=local, pin=p, previous_net=m.group(3).strip(), mode="rtl",
                                plan_pin=pin, native_master=h.group(1), plan_masters=sorted(masters),
                                rule="native_clock_entries") for m, p in entries)
            continue
        if len(matches) != 1:
            raise ValueError(f"core clock {port}: expected one {local}.{pin} connection")
        if (local, pin) in consumers:
            raise ValueError(f"core clock {port}: duplicate consumer {local}.{pin}")
        consumers.add((local, pin))
        prior = matches[0].group(2).strip()
        if port in ports and ports[port] != "input":
            raise ValueError(f"core clock {port}: conflicting port")
        ports[port] = "input"
        body = conn.sub(lambda m: m.group(1) + port + m.group(3), original_body, count=1)
        bound = bound[:body_start] + body + bound[body_end:]
        receipt.append(dict(port=port, instance=local, pin=pin, previous_net=prior, mode="rtl"))
    if ports:
        header = re.compile(r"(\bmodule\s+" + re.escape(module) + r"\s*(?:#\(.*?\)\s*)?\(\n)", re.S)
        if len(list(header.finditer(bound))) != 1:
            raise ValueError(f"core clocks: ambiguous header for {module}")
        declarations = "".join(f"    input wire {p},  // planned early-core clock\n" for p in ports
                               if not re.search(r"^\s*input\s+(?:wire\s+)?" + re.escape(p) + r"\s*[,)]", bound, re.M))
        bound = header.sub(lambda m: m.group(1) + declarations, bound, count=1)
    return bound, receipt


def swap_ahub_boundary(bound, hard_cores):
    """Opt-in exact native AHUB -> its already signed ck7/35-bit hard boundary.

    qkd_ahub_ck7_r27: the view bakes AP_OFS / FR_OFS in, so the bound table must be exactly its build table.
    qkd_ahub_ck7_strap (KV-AHUB-RH1 11-21): the view has strap_ofs_ap[31:0] / strap_ofs_fr[7:0] ID-strap inputs; the
    bound table is read and tied to them here (constants at the parent, OWNER 10-25 option B), any 8-bit table.
    KV-HG 12-25: qkd_ahub_static_dw_st already has the two strap ports, fed by the boot fields of hub_C: strap view only, the
    connections stay as they are and nothing is tied.

    The parent's plan already projects am[35:2],am[0]; bit 1 is not exposed.
    All seven ck pins belong to the same core domain. No state or cycle changes.
    """
    receipt = []
    for core in hard_cores or []:
        adapter = core.get("native_boundary_adapter")
        if adapter not in AHUB_ADAPTERS:
            continue
        if core.get("module") != "qkd_ahub" or core.get("inst") != "ahub":
            raise ValueError("AHUB boundary adapter requires qkd_ahub ahub")
        pat = re.compile(r"^([ \t]+)qkd_ahub_static_dw(_st)?[ \t]+#\(([^\n]*)\)[ \t]+u_ahub[ \t]*\(", re.M)
        heads = list(pat.finditer(bound))
        if len(heads) != 1:
            raise ValueError(f"AHUB boundary: expected one native u_ahub, got {len(heads)}")
        head = heads[0]
        params = dict(re.findall(r"\.(\w+)\(([^()]*)\)", head.group(3)))
        booted = head.group(2) is not None
        params = {k: re.sub(r"[\s_]", "", v).lower() for k, v in params.items()}
        ties = []
        if booted:
            if adapter != "qkd_ahub_ck7_strap" or params != {"Z_IN_STRIDE": "4"}:
                raise ValueError(f"AHUB boundary: qkd_ahub_static_dw_st needs the strap view and only Z_IN_STRIDE 4: {adapter} {params}")
        elif adapter == "qkd_ahub_ck7_r27":
            expected = {"AP_OFS": "64'hffe0ffdfffdfffdf", "FR_OFS": "-7", "Z_IN_STRIDE": "4"}
            if params != expected:
                raise ValueError(f"AHUB boundary: native parameter signature changed: {params}")
        else:
            # KV-AHUB-RH1 11-21 (COORD hub_C AP_OFS ruling): the strap view carries the die offsets as ID-strap pins tied
            # here, at the hub_C parent, to the bound table; the table may move with the plan, the hard structure may not.
            if set(params) != {"AP_OFS", "FR_OFS", "Z_IN_STRIDE"} or params["Z_IN_STRIDE"] != "4":
                raise ValueError(f"AHUB boundary: strap view needs AP_OFS, FR_OFS and Z_IN_STRIDE 4: {params}")
            sap, sfr = ahub_strap_values(params["AP_OFS"], params["FR_OFS"])
            ties = [("strap_ofs_ap", f"32'h{sap:08x}"), ("strap_ofs_fr", f"8'h{sfr:02x}")]
        end = bound.find("\n" + head.group(1) + ");", head.end())
        if end < 0:
            raise ValueError("AHUB boundary: unclosed native instance")
        body = bound[head.end():end]
        clocks = re.findall(r"\.ck\(([^()]*)\)", body)
        if len(clocks) != 1 or not re.fullmatch(r"[A-Za-z_$][\w$]*", clocks[0].strip()):
            raise ValueError("AHUB boundary: expected one simple native ck net")
        clock = clocks[0].strip()
        body = re.sub(r"\.ck\([^()]*\)", ".ck({7{" + clock + "}})", body, count=1)
        projections = {}
        for pin in ("am0", "am1", "am2", "am3"):
            values = re.findall(r"\." + pin + r"\(([^()]*)\)", body)
            if len(values) != 1 or not re.fullmatch(r"[A-Za-z_$][\w$]*", values[0].strip()):
                raise ValueError(f"AHUB boundary: expected one whole bus for {pin}")
            net = values[0].strip()
            body = re.sub(r"\." + pin + r"\([^()]*\)", "." + pin + "({" + net + "[35:2], " + net + "[0]})", body, count=1)
            projections[pin] = dict(native=net, kept_bits="35:2,0", unexposed_bit=1)
        if booted:
            for pin in ("strap_ofs_ap", "strap_ofs_fr"):
                got = re.findall(r"\." + pin + r"\(([^()]*)\)", body)
                if len(got) != 1 or not re.search(r"[A-Za-z_]", re.sub(r"\d*'[hbd][0-9a-fA-F_]+", "", got[0])):
                    raise ValueError(f"AHUB boundary: {pin} of qkd_ahub_static_dw_st is not driven by boot fields: {got}")
        if ties:
            if re.search(r"\.strap_ofs_", body):
                raise ValueError("AHUB boundary: native instance already connects strap_ofs_*")
            body = body.rstrip() + ",\n" + ",\n".join(f"{head.group(1)}    .{p}({v})" for p, v in ties)
        bound = bound[:head.start()] + head.group(1) + "qkd_ahub u_ahub (" + body + bound[end:]
        receipt.append(dict(inst="ahub", module="qkd_ahub", native_leaf="u_ahub", native_module="qkd_ahub_static_dw" + ("_st" if booted else ""),
                            adapter=adapter, native_params=params, clock_net=clock, clock_copies=7,
                            am_projection=projections, cycles_changed=0,
                            tieoffs=[dict(pin=p, value=v, kind="id_strap") for p, v in ties]))
    return bound, receipt


AHUB_ADAPTERS = ("qkd_ahub_ck7_r27", "qkd_ahub_ck7_strap")


def ahub_strap_values(ap, fr):
    """bound AP_OFS (64'h literal, 4 x 16-bit two's complement) / FR_OFS (integer text) -> (strap_ofs_ap, strap_ofs_fr)
    ints: strap_ofs_ap[8 s +: 8] = AP_OFS_s, strap_ofs_fr = FR_OFS.  Every value must fit 8-bit two's complement (the
    strap view sign-extends), else the view cannot carry the table: fail closed."""
    m = re.fullmatch(r"64'h([0-9a-f]{1,16})", ap) or re.fullmatch(r"64'b([01]{1,64})", ap)
    if not m or not re.fullmatch(r"-?\d+", fr):
        raise ValueError(f"AHUB boundary: strap view needs literal AP_OFS 64'h.. / integer FR_OFS, got {ap} / {fr}")
    a, f = int(m.group(1), 2 if ap.startswith("64'b") else 16), int(fr)
    sap = 0
    for s in range(4):
        v = (a >> (16 * s)) & 0xFFFF
        v = v - 0x10000 if v & 0x8000 else v
        if not -128 <= v <= 127:
            raise ValueError(f"AHUB boundary: AP_OFS stack {s} = {v} does not fit the 8-bit strap")
        sap |= (v & 0xFF) << (8 * s)
    if not -128 <= f <= 127:
        raise ValueError(f"AHUB boundary: FR_OFS {f} does not fit the 8-bit strap")
    return sap, f & 0xFF
