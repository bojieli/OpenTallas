"""KV-TYPES-5 11-08 (COORD 10:0x kv3_phy@7R): opt-in partition_types[].reset.port_relays for a DELIVERED-reset wrapper.

A native hard wrapper takes the delivered reset (bind.py `wire rst_n = arst_n;`): every flop of the wrapper has its
reset pin on the arst_n port net, so a face register far from the reset port is timed (recovery) over the whole hop
(kv3_phy: arst_n at the die spine tap (842.4, 760.32) -> u_bin_i_host_hbm_rst_n at the N face, about 1.09 mm of
buffered wire, recovery TT -64 ps).  A row

    {"name": "hrst", "depth": 2, "sinks": ["u_bin_i_host_hbm_rst_n"]}

emits `depth` synchronous reset relays (ot_dp_rrelay u_prl_<name>_<j>, the cell the landing reset copies already use)
from rst_n and moves only the named ot_dp_st sinks' rst_n pins onto the last relay.  Those sinks then assert and release
`depth` clocks later than the rest of the wrapper; nothing else changes (no port, clock, data path or lane cycle).  The
plan places the relays with relay_sites keys u_prl_<name>_<j>/q (kit_istations FIRM sites).  Use it only where the
later release is not observable at the wrapper outputs.  kv3_phy: the sink is the host-reset face register; its data q
has no reset and its epoch eq is read by nothing (u_lpad eq -> i_host_hbm_rst_n_eq, unused), so only that unread epoch
moves (up to `depth` cycles at each reset edge); the bench
(physical/die_plan/qwen_kvsys/plan_of_record/phy_pi_1108/bench) proves every wrapper output cycle-identical and shows
a relay on an OBSERVED epoch (u_bout, depth 6) is caught.
Fail closed: the wrapper must carry the delivered-reset alias, every sink must be one emitted ot_dp_st whose rst_n is
connected to rst_n, names must be new and unique.
CBC-RULES-1119 (COORD r713 rule 4, reset relay tree <= 32 per leaf): depth up to MAX_DEPTH (16; a 4.3-mm hard wrapper such as
S81 phy__t1 needs 11 hops of <= 405 um from its reset tap), and ot_dp_ste banks are sinks like ot_dp_st.  bank_reset_delta.py
writes the rows (one equal-depth chain per bank group) and raises the hard type's reset.depth by the same D.
apply_bank_taps(): reset.bank_taps for a type WITH a generated reset tree (`wire rst_n = rst_n_t<k>;`): each row
{"tap": i, "sinks": [ot_dp_st/ste insts]} re-points those banks' rst_n pins from the leaf tap to the tree tap rst_n_t<i>
nearest them.  reset_tree pads every tap to the same depth K, so the release cycle is unchanged: 0 cycles, 0 flops; only
the far banks stop hanging off one leaf (S81 serdes__t12: 17 banks over 2.9 mm on rst_n_t11).
"""
import re

import reset_consumers as RC


class PortRelayError(ValueError):
    pass


_ID = re.compile(r"^[A-Za-z_][A-Za-z_0-9]*$")
DELIVERED = re.compile(r"(?m)^[ \t]*wire[ \t]+rst_n[ \t]*=[ \t]*arst_n[ \t]*;")
LEAF = re.compile(r"(?m)^[ \t]*wire[ \t]+rst_n[ \t]*=[ \t]*rst_n_t(\d+)[ \t]*;")
MAX_DEPTH = 16
BANKS = ("ot_dp_st", "ot_dp_ste")


def relay_names(row):
    """flop instance names of a row, launch side first"""
    return [f"u_prl_{row['name']}_{j}" for j in range(int(row["depth"]))]


def apply(text, rows):
    """(RTL, receipts); an empty list leaves the bytes untouched"""
    if not rows:
        return text, []
    if not isinstance(rows, list):
        raise PortRelayError("port_relays must be a list")
    if len(DELIVERED.findall(text)) != 1:
        raise PortRelayError("port_relays needs exactly one delivered-reset alias `wire rst_n = arst_n;`")
    calls = RC._calls(text)
    names, sinks_seen, receipts, patches, add = set(), set(), [], [], []
    for row in rows:
        if not isinstance(row, dict) or set(row) != {"name", "depth", "sinks"}:
            raise PortRelayError(f"row needs exactly name, depth, sinks: {row}")
        name, depth, sinks = row["name"], row["depth"], row["sinks"]
        if not isinstance(name, str) or not _ID.fullmatch(name) or name in names:
            raise PortRelayError(f"bad or duplicate relay name {name!r}")
        names.add(name)
        if isinstance(depth, bool) or not isinstance(depth, int) or not 1 <= depth <= MAX_DEPTH:
            raise PortRelayError(f"{name}: depth must be an integer 1..{MAX_DEPTH}")
        if not isinstance(sinks, list) or not sinks:
            raise PortRelayError(f"{name}: sinks must be a non-empty list")
        insts = relay_names(row)
        for i in insts + [f"prl_{name}_{j}" for j in range(depth)]:
            if re.search(rf"\b{re.escape(i)}\b", text):
                raise PortRelayError(f"{name}: identifier {i} already exists in the emitted RTL")
        q_last = f"prl_{name}_{depth - 1}"
        for s in sinks:
            if not isinstance(s, str) or s in sinks_seen:
                raise PortRelayError(f"{name}: bad or duplicate sink {s!r}")
            sinks_seen.add(s)
            c = calls.get(s)
            if c is None or c["module"] not in BANKS:
                raise PortRelayError(f"{name}: sink {s} is not an emitted ot_dp_st")
            net, lo, hi = c["ports"].get("rst_n", (None, 0, 0))
            if net != "rst_n":
                raise PortRelayError(f"{name}: sink {s}.rst_n is {net!r}, not the delivered rst_n")
            patches.append((lo, hi, q_last))
            # FAM-S81-MISC 11-21 (phy__t1 attempt_6, place PLACE-SETUP-STOP): a bank epoch input .ea(rst_n) is the raw delivered
            # reset, so arst_n reached u_bout_hbmrd_o* eq.D over 4.3 mm with no register (setup -2,585 ps).  The bank releases on
            # its relay edge, so its epoch source takes the SAME relay q: eq loads 1 on the same edge as before (0 added cycles).
            ea_net, ea_lo, ea_hi = c["ports"].get("ea", (None, 0, 0))
            if ea_net == "rst_n":
                patches.append((ea_lo, ea_hi, q_last))
        prev = "rst_n"
        for j, i in enumerate(insts):
            q = f"prl_{name}_{j}"
            add.append(f"    wire {q};")
            add.append(f"    (* keep = \"true\" *) ot_dp_rrelay {i} (.clk(clk), .d({prev}), .q({q}));  "
                       f"// reset.port_relays {name}: synchronous reset relay {j + 1}/{depth}")
            prev = q
        receipts.append(dict(name=name, depth=depth, relays=insts, sinks=list(sinks), reset=q_last))
    for lo, hi, q in sorted(patches, reverse=True):
        text = text[:lo] + text[lo:hi].replace("rst_n", q) + text[hi:]
    m = DELIVERED.search(text)
    text = text[:m.end()] + "\n" + "\n".join(add) + text[m.end():]
    return text, receipts


def apply_bank_taps(text, rows):
    """reset.bank_taps -> (RTL, receipts): bank rst_n pins re-pointed from the leaf tap to an equal-depth tree tap.
    Fail closed: one generated-tree leaf alias, every tap net declared, every sink an emitted bank on rst_n, no sink twice."""
    if not rows:
        return text, []
    if not isinstance(rows, list):
        raise PortRelayError("bank_taps must be a list")
    leaf = LEAF.findall(text)
    if len(leaf) != 1:
        raise PortRelayError("bank_taps needs exactly one generated reset-tree leaf alias `wire rst_n = rst_n_t<k>;`")
    calls = RC._calls(text)
    seen, patches, receipts = set(), [], []
    for row in rows:
        if not isinstance(row, dict) or set(row) != {"tap", "sinks"}:
            raise PortRelayError(f"bank_taps row needs exactly tap, sinks: {row}")
        tap, sinks = row["tap"], row["sinks"]
        if isinstance(tap, bool) or not isinstance(tap, int) or tap < 0:
            raise PortRelayError(f"bank_taps: bad tap {tap!r}")
        net = f"rst_n_t{tap}"
        if not re.search(rf"\bwire\s+{net}\s*;", text):
            raise PortRelayError(f"bank_taps: reset tap net {net} is not declared in the emitted RTL")
        if not isinstance(sinks, list) or not sinks:
            raise PortRelayError(f"bank_taps tap {tap}: sinks must be a non-empty list")
        for s in sinks:
            if not isinstance(s, str) or s in seen:
                raise PortRelayError(f"bank_taps: bad or duplicate sink {s!r}")
            seen.add(s)
            c = calls.get(s)
            if c is None or c["module"] not in BANKS:
                raise PortRelayError(f"bank_taps: sink {s} is not an emitted ot_dp_st")
            pn, lo, hi = c["ports"].get("rst_n", (None, 0, 0))
            if pn != "rst_n":
                raise PortRelayError(f"bank_taps: sink {s}.rst_n is {pn!r}, not the leaf rst_n")
            if int(leaf[0]) != tap:
                patches.append((lo, hi, net))
        receipts.append(dict(tap=tap, reset=net, sinks=list(sinks), leaf=f"rst_n_t{leaf[0]}"))
    for lo, hi, net in sorted(patches, reverse=True):
        text = text[:lo] + text[lo:hi].replace("rst_n", net) + text[hi:]
    return text, receipts


# RESET-RELAY-GEN-1530 (FABLE-CLOSURE-1515 lever 1, form R): a soft sub-instance's reset pin on a far tree tap.
TREE_NET = re.compile(r"^(?:rst_n|rst_n_t(\d+))$")
TREE_CELLS = ("ot_dp_rrelay", "ot_dp_rgate", "ot_dp_rsync")


def apply_inst_taps(text, rows):
    """reset.inst_taps -> (RTL, receipts): any emitted instance's reset port moved from the generated tree net it is on
    (the leaf alias rst_n or a tap rst_n_t<j>) to the equal-depth tap rst_n_t<i> nearest its PLACED reset sinks
    (reset_leg_plan.py).  Every tap of the tree has the same depth K, so release is unchanged: 0 cycles, 0 flops.
    Row {"tap": i, "sinks": [inst, ...], "port": "rst_n" (default)}.  Fail closed: one generated-tree leaf alias, tap net
    declared, sink an emitted instance (not a tree relay) whose port is exactly a tree net, no (sink, port) twice.
    A sink already on rst_n_t<i> is left alone and counted "bound" (kit-rtl re-applies the rows idempotently)."""
    if not rows:
        return text, []
    if not isinstance(rows, list):
        raise PortRelayError("inst_taps must be a list")
    leaf = LEAF.findall(text)
    if len(leaf) != 1:
        raise PortRelayError("inst_taps needs exactly one generated reset-tree leaf alias `wire rst_n = rst_n_t<k>;`")
    calls = RC._calls(text)
    seen, patches, receipts = set(), [], []
    for row in rows:
        if not isinstance(row, dict) or not {"tap", "sinks"} <= set(row) or set(row) - {"tap", "sinks", "port"}:
            raise PortRelayError(f"inst_taps row needs tap, sinks (port optional): {row}")
        tap, sinks, port = row["tap"], row["sinks"], row.get("port", "rst_n")
        if isinstance(tap, bool) or not isinstance(tap, int) or tap < 0:
            raise PortRelayError(f"inst_taps: bad tap {tap!r}")
        if not isinstance(port, str) or not _ID.match(port):
            raise PortRelayError(f"inst_taps tap {tap}: bad port {port!r}")
        net = f"rst_n_t{tap}"
        if not re.search(rf"\bwire\s+{net}\s*;", text):
            raise PortRelayError(f"inst_taps: reset tap net {net} is not declared in the emitted RTL")
        if not isinstance(sinks, list) or not sinks:
            raise PortRelayError(f"inst_taps tap {tap}: sinks must be a non-empty list")
        moved, bound = [], []
        for s in sinks:
            if not isinstance(s, str) or (s, port) in seen:
                raise PortRelayError(f"inst_taps: bad or duplicate sink {s!r}.{port}")
            seen.add((s, port))
            c = calls.get(s)
            if c is None:
                raise PortRelayError(f"inst_taps: sink {s} is not an emitted instance")
            if c["module"].startswith(TREE_CELLS):
                raise PortRelayError(f"inst_taps: sink {s} is a reset-tree relay ({c['module']})")
            pn, lo, hi = c["ports"].get(port, (None, 0, 0))
            m = TREE_NET.match(pn or "")
            if not m:
                raise PortRelayError(f"inst_taps: sink {s}.{port} is {pn!r}, not a generated reset-tree net")
            cur = int(m.group(1)) if m.group(1) is not None else int(leaf[0])
            if cur == tap:
                bound.append(s)
                continue
            patches.append((lo, hi, net))
            moved.append(s)
        receipts.append(dict(tap=tap, reset=net, port=port, sinks=list(sinks), moved=moved, bound=bound,
                             leaf=f"rst_n_t{leaf[0]}", cycles_added=0))
    for lo, hi, net in sorted(patches, reverse=True):
        text = text[:lo] + net + text[hi:]
    return text, receipts


# KV-RESET 12-06 (COORD "tapped reset release tree"): a LANE-DELIVERED reset (a data-lane bit that reset logic of many
# sub-instances consumes, e.g. kv3_pc `i_host_hbm_rst_n_q[0]` -> hbm_rst_n / hrst_n ports of u_hsl* / u_prg_* / u_lrg_*)
# was ONE net: 52 repeaters, 10 AND2 reset gates over x 108..1137 um, south group ~1200 um from the source (recovery
# -190 ps after CTS; no plan knob).  reset.lane_trees realises an EQUAL-DEPTH tree of ot_dp_rrelay stages on that net.
LANE_MAX_FANOUT = 8
LANE_MAX_NODES = 4096


def lane_names(row):
    """relay instance names of a lane tree row, in node order (parents first)"""
    return [f"u_lrt_{row['name']}_{n['id']}" for n in row["nodes"]]


def _lane_depths(row):
    """-> ({id: depth}, {id: children}); depth of a node = relay stages from the lane net (first relay = 1)"""
    nodes = row["nodes"]
    ids = [n["id"] for n in nodes]
    depth, kids = {}, {i: [] for i in ids}
    for n in nodes:
        p = n["parent"]
        if p is None:
            depth[n["id"]] = 1
        else:
            if p not in depth:
                raise PortRelayError(f"{row['name']}: node {n['id']} parent {p!r} is not an earlier node")
            depth[n["id"]] = depth[p] + 1
            kids[p].append(n["id"])
    return depth, kids


def apply_lane_trees(text, rows):
    """reset.lane_trees -> (RTL, receipts).  Row {"name", "net", "nodes": [{"id", "parent": null|id, "sinks": [[inst, port]..]}]}
    nodes parents first; a node with sinks is a LEAF and has no children; a node without sinks has >= 1 child (pad / tap).
    The row's nodes become ot_dp_rrelay u_lrt_<name>_<id> (d = parent q or the lane net, q = lrt_<name>_<id>); every sink port
    (currently exactly the lane net) is re-pointed to its leaf relay.  EQUAL DEPTH is enforced here: every leaf is at the same
    stage count D, so every moved consumer asserts / releases exactly D clocks after the lane net (consumers not named keep
    the lane net, D = 0).  Fail closed: net declared once, names new, unique sinks, instance emitted, port == net, fan-out
    <= LANE_MAX_FANOUT, no empty row.  An empty list leaves the bytes untouched."""
    if not rows:
        return text, []
    if not isinstance(rows, list):
        raise PortRelayError("lane_trees must be a list")
    calls = RC._calls(text)
    names, seen, receipts, patches, add = set(), set(), [], [], []
    for row in rows:
        if not isinstance(row, dict) or set(row) != {"name", "net", "nodes"}:
            raise PortRelayError(f"lane_trees row needs exactly name, net, nodes: {row}")
        name, net, nodes = row["name"], row["net"], row["nodes"]
        if not isinstance(name, str) or not _ID.fullmatch(name) or name in names:
            raise PortRelayError(f"bad or duplicate lane tree name {name!r}")
        names.add(name)
        m = re.fullmatch(r"([A-Za-z_]\w*)(\[\d+\])?", net) if isinstance(net, str) else None
        if not m:
            raise PortRelayError(f"{name}: net must be an identifier or one bit select, got {net!r}")
        base = m.group(1)
        decl = list(re.finditer(rf"(?m)^[ \t]*wire\b[^;\n]*\b{re.escape(base)}\b[^;\n]*;[^\n]*$", text))
        if len(decl) != 1:
            raise PortRelayError(f"{name}: lane net {base} must be declared exactly once as a wire")
        if not isinstance(nodes, list) or not nodes or len(nodes) > LANE_MAX_NODES:
            raise PortRelayError(f"{name}: nodes must be a non-empty list (<= {LANE_MAX_NODES})")
        ids = set()
        for n in nodes:
            if not isinstance(n, dict) or set(n) != {"id", "parent", "sinks"}:
                raise PortRelayError(f"{name}: node needs exactly id, parent, sinks: {n}")
            if not isinstance(n["id"], str) or not _ID.fullmatch(n["id"]) or n["id"] in ids:
                raise PortRelayError(f"{name}: bad or duplicate node id {n['id']!r}")
            ids.add(n["id"])
            if not isinstance(n["sinks"], list):
                raise PortRelayError(f"{name}: node {n['id']} sinks must be a list")
        depth, kids = _lane_depths(row)
        insts = lane_names(row)
        for n, i in zip(nodes, insts):
            q = f"lrt_{name}_{n['id']}"
            for ident in (i, q):
                if re.search(rf"\b{re.escape(ident)}\b", text):
                    raise PortRelayError(f"{name}: identifier {ident} already exists in the emitted RTL")
            if len(kids[n["id"]]) + len(n["sinks"]) > LANE_MAX_FANOUT:
                raise PortRelayError(f"{name}: node {n['id']} fan-out {len(kids[n['id']]) + len(n['sinks'])} > {LANE_MAX_FANOUT}")
            if n["sinks"] and kids[n["id"]]:
                raise PortRelayError(f"{name}: node {n['id']} has sinks and children (a leaf has no children)")
            if not n["sinks"] and not kids[n["id"]]:
                raise PortRelayError(f"{name}: node {n['id']} has neither sinks nor children")
        leaf_depths = {depth[n["id"]] for n in nodes if n["sinks"]}
        if len(leaf_depths) != 1:
            raise PortRelayError(f"{name}: unequal leaf depths {sorted(leaf_depths)}: consumers would release on different edges")
        D = leaf_depths.pop()
        moved = 0
        p0 = len(patches)
        for n in nodes:
            q = f"lrt_{name}_{n['id']}"
            for s in n["sinks"]:
                if not isinstance(s, list) or len(s) != 2 or not all(isinstance(x, str) for x in s):
                    raise PortRelayError(f"{name}: sink must be [instance, port]: {s!r}")
                if tuple(s) in seen:
                    raise PortRelayError(f"{name}: bad or duplicate sink {s!r}")
                seen.add(tuple(s))
                c = calls.get(s[0])
                if c is None:
                    raise PortRelayError(f"{name}: sink {s[0]} is not an emitted instance")
                if c["module"].startswith(TREE_CELLS):
                    raise PortRelayError(f"{name}: sink {s[0]} is a reset-tree relay ({c['module']})")
                pn, lo, hi = c["ports"].get(s[1], (None, 0, 0))
                if pn != net:
                    raise PortRelayError(f"{name}: sink {s[0]}.{s[1]} is {pn!r}, not the lane net {net!r}")
                patches.append((lo, hi, q))
                moved += 1
        first_use = min([lo for lo, _hi, _q in patches[p0:]] or [len(text)])
        if decl[0].end() > first_use:
            raise PortRelayError(f"{name}: lane net {base} is declared after its first consumer instance")
        lines = []
        for n, i in zip(nodes, insts):
            q = f"lrt_{name}_{n['id']}"
            d = net if n["parent"] is None else f"lrt_{name}_{n['parent']}"
            lines.append(f"    wire {q};")
            lines.append(f"    (* keep = \"true\" *) ot_dp_rrelay {i} (.clk(clk), .d({d}), .q({q}));  "
                         f"// reset.lane_trees {name}: stage {depth[n['id']]}/{D}")
        add.append((decl[0].end(), "\n" + "\n".join(lines)))
        receipts.append(dict(name=name, net=net, depth=D, relays=insts, moved=moved,
                             max_fanout=max(len(kids[n["id"]]) + len(n["sinks"]) for n in nodes), cycles_added=D))
    for lo, hi, q in sorted(patches, reverse=True):
        text = text[:lo] + q + text[hi:]
    for pos, blk in sorted(add, reverse=True):
        # patches above only touch instance port text, never a declaration line: positions in `add` are declaration ends,
        # shifted by the patches that lie before them (none: sinks are instances, declared after their wires)
        text = text[:pos] + blk + text[pos:]
    return text, receipts
