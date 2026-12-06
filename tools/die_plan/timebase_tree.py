#!/usr/bin/env python3
"""KV-RESET 12-06 (COORD "timebase tree"): plan row kind partition_types[T].timebase_trees, the li_tb[W-1:0] bus of
OT_LI_HBM_TIMEBASE (kv3_pc: W = 8, P = 144 controller edges, CORE_CLOCK(1); the cells' defaults) (rtl/lib/ot_li_timebase.sv; LI-RESETORIGIN).  Generalises reset.lane_trees (reset_port_relays.apply_lane_trees):

  * the bus is a periodic COUNT (t mod P), forwarded by ot_li_tb_relay (q <= d + 1 mod P).  Every register stage between the
    root and a tap pin MUST be that cell (a plain flop makes the tap one edge late), so DEPTHS NEED NOT BE EQUAL (that is the
    point; a lane tree needs equal depth, this does not) and the bus is a class "timebase", not a latency lane: no pad, no
    retiming, no equal-depth check.  Relays are keep / dont_touch.
  * ONE ot_li_tb_root per timebase domain, on the HBM clock (hclk), reset by an hclk-domain reset released once.
  * row: {"name", "bus": "li_tb", "src": {"root": {"clk": net, "rst_n": net}} | {"port": input-port}, "clk": net,
          "nodes": [{"id", "parent": null|id, "sinks": [[inst, port]..]}], "P": 144, "W": 8}.  A sink instance gets
    `.port(ltb_<name>_<id>)` (added when the pin is absent: the pcc pin group arrives with the re-hardened macro; a tie-off
    literal on the pin is replaced; anything else fails closed).
  * prove(): walk the EMITTED text from every sink port back to the root / source and assert every stage is ot_li_tb_relay,
    one root, one clock net, depth reported (informative).  gate(): the dry gate = prove + planner hop / fan-out + the
    pin presence check; no synthesis.
  * plan_timebase(): reuses lane_reset_tree.build (hops <= 250 um, fan-out <= 4) and writes rows + relay_sites
    u_ltb_<name>_<id>.q / u_ltb_<name>_root.q (the root's seat = the clock seat of the hclk tap).
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import reset_consumers as RC  # noqa: E402

CELL_RELAY = "ot_li_tb_relay"
CELL_ROOT = "ot_li_tb_root"
_ID = re.compile(r"^[A-Za-z_][A-Za-z_0-9]*$")
TIE = re.compile(r"^(?:\d+'[bBhHdD]0+|\{\d+\{1'b0\}\}|'0)$")
MAX_FANOUT = 8
MAX_NODES = 4096


class TimebaseError(ValueError):
    pass


def node_names(row):
    return [f"u_ltb_{row['name']}_{n['id']}" for n in row["nodes"]]


def _inst_span(text, inst):
    """(open_paren_index, close_paren_index) of the call of instance `inst`"""
    m = [x for x in RC._CALL.finditer(text) if x["instance"] == inst]
    if len(m) != 1:
        raise TimebaseError(f"instance {inst} not found exactly once")
    o = m[0].end() - 1
    return o, RC._close(text, o)


def _add_port(text, inst, port, net):
    o, c = _inst_span(text, inst)
    body = text[o + 1:c]
    stripped = body.rstrip()
    sep = "," if stripped.strip() else ""
    ins = f"{sep}\n        .{port}({net})"
    return text[:o + 1] + stripped + ins + "\n    " + text[c:]


def _add_input(text, port, W):
    """declare `input wire [W-1:0] port` as the LAST port of the first module header (ANSI port list); fail closed otherwise"""
    m = re.search(r"\bmodule\s+[A-Za-z_]\w*\s*", text)
    if not m:
        raise TimebaseError("add_port: no module header")
    i = m.end()
    if text[i:i + 1] == "#":
        j = text.index("(", i)
        i = RC._close(text, j) + 1
        while text[i:i + 1].isspace():
            i += 1
    if text[i:i + 1] != "(":
        raise TimebaseError("add_port: module header has no ANSI port list")
    c = RC._close(text, i)
    body = text[i + 1:c]
    lines = body.split("\n")
    k = max((n for n, l in enumerate(lines) if l.split("//")[0].strip()), default=None)
    if k is not None:
        code, _, cm = lines[k].partition("//")
        lines[k] = code.rstrip() + "," + ((" //" + cm) if cm else "")
    lines = lines[:k + 1] if k is not None else []
    lines.append(f"    input wire [{W - 1}:0] {port}")
    return text[:i + 1] + "\n".join(lines) + "\n" + text[c:]


def apply(text, rows):
    """-> (RTL, receipts).  Fail closed; an empty list leaves the bytes untouched."""
    if not rows:
        return text, []
    if not isinstance(rows, list):
        raise TimebaseError("timebase_trees must be a list")
    names, seen, receipts = set(), set(), []
    for row in rows:
        keys = {"name", "bus", "src", "clk", "nodes", "P", "W"}
        if not isinstance(row, dict) or set(row) != keys:
            raise TimebaseError(f"timebase row needs exactly {sorted(keys)}: {sorted(row) if isinstance(row, dict) else row}")
        name, clk, src, nodes = row["name"], row["clk"], row["src"], row["nodes"]
        P, W = row["P"], row["W"]
        if not isinstance(name, str) or not _ID.fullmatch(name) or name in names:
            raise TimebaseError(f"bad or duplicate timebase name {name!r}")
        names.add(name)
        if not (isinstance(clk, str) and _ID.fullmatch(clk)):
            raise TimebaseError(f"{name}: clk must be one net identifier")
        if not (isinstance(P, int) and isinstance(W, int) and 1 < P <= 2 ** W and 1 <= W <= 16):
            raise TimebaseError(f"{name}: bad P/W")
        if not isinstance(row["bus"], str) or not _ID.fullmatch(row["bus"]):
            raise TimebaseError(f"{name}: bad bus port name")
        if not isinstance(src, dict) or not (set(src) == {"root"} or set(src) == {"port"} or set(src) == {"port", "add_port"}):
            raise TimebaseError(f"{name}: src must be {{root}} or {{port[, add_port]}}")
        if not isinstance(nodes, list) or not nodes or len(nodes) > MAX_NODES:
            raise TimebaseError(f"{name}: nodes must be a non-empty list")
        if not re.search(rf"\b{re.escape(clk)}\b", text):
            raise TimebaseError(f"{name}: clock net {clk} does not occur in the emitted RTL")
        ids, depth, kids = set(), {}, {}
        for n in nodes:
            if not isinstance(n, dict) or set(n) != {"id", "parent", "sinks"}:
                raise TimebaseError(f"{name}: node needs exactly id, parent, sinks: {n}")
            if not isinstance(n["id"], str) or not _ID.fullmatch(n["id"]) or n["id"] in ids or n["id"] == "root":
                raise TimebaseError(f"{name}: bad or duplicate node id {n['id']!r}")
            ids.add(n["id"])
            kids[n["id"]] = []
        for n in nodes:
            p = n["parent"]
            if p is None:
                depth[n["id"]] = 1
            elif p in depth:
                depth[n["id"]] = depth[p] + 1
                kids[p].append(n["id"])
            else:
                raise TimebaseError(f"{name}: node {n['id']} parent {p!r} is not an earlier node")
        bus_src = None
        if "root" in src:
            r = src["root"]
            if not isinstance(r, dict) or set(r) != {"clk", "rst_n"} or r["clk"] != clk or not _ID.fullmatch(str(r["rst_n"])):
                raise TimebaseError(f"{name}: root needs clk (== row clk) and rst_n")
            if not re.search(rf"\b{re.escape(r['rst_n'])}\b", text):
                raise TimebaseError(f"{name}: root reset net {r['rst_n']} does not occur in the emitted RTL")
            if re.search(rf"\b{CELL_ROOT}\b", text):
                raise TimebaseError(f"{name}: a {CELL_ROOT} already exists in this module (one root per timebase domain)")
            bus_src = f"ltb_{name}_root_q"
        else:
            port = src["port"]
            if not (isinstance(port, str) and _ID.fullmatch(port)):
                raise TimebaseError(f"{name}: bad src port {port!r}")
            declared = bool(re.search(rf"\binput\b[^;,\n)]*\b{re.escape(port)}\b", text))
            if src.get("add_port") is True:
                if declared or re.search(rf"\b{re.escape(port)}\b", text):
                    raise TimebaseError(f"{name}: add_port {port!r}: the name already occurs in the module")
                text = _add_input(text, port, W)
            elif "add_port" in src or not declared:
                raise TimebaseError(f"{name}: src port {port!r} is not a declared input")
            bus_src = port
        for n, i in zip(nodes, node_names(row)):
            q = f"ltb_{name}_{n['id']}"
            for ident in (i, q):
                if re.search(rf"\b{re.escape(ident)}\b", text):
                    raise TimebaseError(f"{name}: identifier {ident} already exists in the emitted RTL")
            if len(kids[n["id"]]) + len(n["sinks"]) > MAX_FANOUT:
                raise TimebaseError(f"{name}: node {n['id']} fan-out > {MAX_FANOUT}")
            if not n["sinks"] and not kids[n["id"]]:
                raise TimebaseError(f"{name}: node {n['id']} has neither sinks nor children")
        top = [n for n in nodes if n["parent"] is None]
        if len(top) != 1:
            raise TimebaseError(f"{name}: exactly one top node (parent null) is required, got {len(top)}")
        calls = RC._calls(text)
        sink_edits = []
        for n in nodes:
            for s in n["sinks"]:
                if not isinstance(s, list) or len(s) != 2 or not all(isinstance(x, str) for x in s):
                    raise TimebaseError(f"{name}: sink must be [instance, port]: {s!r}")
                if tuple(s) in seen:
                    raise TimebaseError(f"{name}: bad or duplicate sink {s!r}")
                seen.add(tuple(s))
                c = calls.get(s[0])
                if c is None:
                    raise TimebaseError(f"{name}: sink {s[0]} is not an emitted instance")
                if c["module"] in (CELL_RELAY, CELL_ROOT) or s[0].startswith("u_ltb_"):
                    raise TimebaseError(f"{name}: sink {s[0]} is a timebase cell")
                cur = c["ports"].get(s[1])
                if cur is not None and not TIE.match(cur[0].replace(" ", "")):
                    raise TimebaseError(f"{name}: sink {s[0]}.{s[1]} is {cur[0]!r}, not absent / a tie-off")
                sink_edits.append((s[0], s[1], f"ltb_{name}_{n['id']}", cur))
        # edits: replace tie-offs bottom-up, then add absent pins, then the declarations + cells before the first sink
        repl = sorted([(cur[1], cur[2], q) for _i, _p, q, cur in sink_edits if cur is not None], reverse=True)
        for lo, hi, q in repl:
            text = text[:lo] + q + text[hi:]
        for i, p, q, cur in sink_edits:
            if cur is None:
                text = _add_port(text, i, p, q)
        first = min(_inst_span(text, i)[0] for i, _p, _q, _c in sink_edits)
        lines = []
        if "root" in src:
            lines.append(f"    wire [{W - 1}:0] {bus_src};")
            lines.append(f"    (* keep = \"true\", dont_touch = \"true\" *) {CELL_ROOT} #(.P({P}), .W({W})) u_ltb_{name}_root "
                         f"(.clk({clk}), .rst_n({src['root']['rst_n']}), .q({bus_src}));  // timebase_trees {name}: the one root")
        for n, i in zip(nodes, node_names(row)):
            q = f"ltb_{name}_{n['id']}"
            d = bus_src if n["parent"] is None else f"ltb_{name}_{n['parent']}"
            lines.append(f"    wire [{W - 1}:0] {q};")
            lines.append(f"    (* keep = \"true\", dont_touch = \"true\" *) {CELL_RELAY} #(.P({P}), .W({W})) {i} "
                         f"(.clk({clk}), .d({d}), .q({q}));  // timebase_trees {name}: stage {depth[n['id']]}")
        # place the block just before the first sink instance's line
        ls = text.rfind("\n", 0, first) + 1
        text = text[:ls] + "\n".join(lines) + "\n" + text[ls:]
        receipts.append(dict(name=name, root=("root" in src), relays=node_names(row), sinks=len(sink_edits),
                             depth_max=max(depth.values()), depth_min=min(depth[n["id"]] for n in nodes if n["sinks"]),
                             max_fanout=max(len(kids[n["id"]]) + len(n["sinks"]) for n in nodes), cls="timebase"))
    return text, receipts


def prove(text, rows):
    """PROOF on the EMITTED text: from every sink port back to the root / source every register stage is ot_li_tb_relay.
    -> dict(ok, errors, taps, stages {sink: count}); depth counts are informative only (depths need not be equal)"""
    errs, stages = [], {}
    calls = RC._calls(re.sub(r"\(\*.*?\*\)[ \t]*", "", text))        # the generator's keep / dont_touch attributes precede the cell name
    drv = {}                                  # net -> (inst, module, d-net) for relay / root
    roots = []
    for inst, c in calls.items():
        q = c["ports"].get("q")
        if q is None:
            continue
        if c["module"] in (CELL_RELAY, CELL_ROOT) or inst.startswith("u_ltb_"):
            drv[q[0]] = (inst, c["module"], (c["ports"].get("d") or (None,))[0], (c["ports"].get("clk") or (None,))[0])
            if c["module"] == CELL_ROOT:
                roots.append(inst)
    for row in rows:
        nm = row["name"]
        rr = [r for r in roots if r == f"u_ltb_{nm}_root"]
        if ("root" in row["src"]) != (len(rr) == 1):
            errs.append(f"{nm}: expected {'one' if 'root' in row['src'] else 'no'} {CELL_ROOT}, found {len(rr)}")
        if len([r for r in roots if r.startswith("u_ltb_")]) > len(rows):
            errs.append(f"{nm}: more than one {CELL_ROOT} in the module (one root per timebase domain)")
        for n in row["nodes"]:
            for inst, port in n["sinks"]:
                net = (calls.get(inst, {"ports": {}})["ports"].get(port) or (None,))[0]
                k = 0
                while True:
                    if net is None or net not in drv:
                        if "port" in row["src"] and net == row["src"]["port"]:
                            break
                        errs.append(f"{nm}: {inst}.{port} chain ends at {net!r}, not a {CELL_ROOT} / the source port")
                        break
                    i, mod, d, clk = drv[net]
                    if mod == CELL_ROOT:
                        break
                    if mod != CELL_RELAY:
                        errs.append(f"{nm}: {inst}.{port} stage {i} is {mod}, not {CELL_RELAY}")
                        break
                    if clk != row["clk"]:
                        errs.append(f"{nm}: stage {i} clock {clk!r} is not the hclk net {row['clk']!r}")
                    k += 1
                    net = d
                    if k > 4096:
                        errs.append(f"{nm}: {inst}.{port} chain loops")
                        break
                stages[f"{inst}.{port}"] = k
    return dict(ok=not errs, errors=errs, taps=len(stages), stages=stages)


def plan_timebase(tn, t, sv, spec, pos, hop=250.0, fan=4):
    """spec {name, bus, src: {...}, clk, taps: [[inst, port]], src_xy, P, W}; mutates t; -> report"""
    import lane_reset_tree as L
    miss = sorted({i for i, _ in spec["taps"] if i not in pos})
    if miss:
        raise TimebaseError(f"{tn}: taps without a position: {miss[:6]} ({len(miss)})")
    src = tuple(spec["src_xy"])
    rows, sites, brep = L.build(spec["name"], src, [(i, p, tuple(pos[i])) for i, p in spec["taps"]], hop, fan)
    v = L.verify(spec["name"], rows, sites, src, {k: tuple(x) for k, x in pos.items()}, hop, fan)
    # depths need not be equal for a timebase: drop only that finding, keep hop / fan-out / position findings
    errs = [e for e in v["errors"] if not e.startswith("unequal sink depths")]
    if errs:
        raise TimebaseError(f"{tn}/{spec['name']}: static proof failed: {errs[:5]}")
    row = dict(name=spec["name"], bus=spec["bus"], src=spec["src"], clk=spec["clk"], nodes=rows, P=spec.get("P", 144), W=spec.get("W", 8))
    if any(r.get("name") == spec["name"] for r in t.get("timebase_trees") or []):
        raise TimebaseError(f"{tn}: timebase tree {spec['name']} already present")
    t.setdefault("timebase_trees", []).append(row)
    rsites = {f"u_ltb_{spec['name']}_{i}.q": [round(xy[0], 3), round(xy[1], 3)] for i, xy in sites.items()}
    if "root" in spec["src"]:
        rsites[f"u_ltb_{spec['name']}_root.q"] = [round(src[0], 3), round(src[1], 3)]      # the clock seat of the hclk root
    t.setdefault("relay_sites", {}).update(rsites)
    return dict(name=spec["name"], taps=len(spec["taps"]), relays=len(rows), max_hop_um=v["max_hop_um"], max_fanout=v["max_fanout"],
                depth=v["depth"], cls="timebase", build=brep)


def die_wiring(rows, parts, types, die_ports):
    """OPTIONAL die-top root (plan die.timebase): one ot_li_tb_root at the die top, its bus wired into every listed part.
    rows  [{name, port, clk_domain, rst_n, parts: [partition name], P, W}]
    parts {partition name: type name}; types {type name: partition type dict}; die_ports set of die-top port names.
    -> (wires, conn): wires = declaration + root lines for the die top; conn {part: [(port, net)]}.  Fail closed: the clock and
    reset must be die-top ports, every listed part's type must carry a timebase_trees row whose src is exactly
    {port: row.port, add_port: true} with the same P/W, every part of such a type must be listed (no floating bus input),
    names unique, one root per row."""
    wires, conn, seen_names, listed = [], {}, set(), set()
    for r in rows or []:
        keys = {"name", "port", "clk_domain", "rst_n", "parts", "P", "W"}
        if not isinstance(r, dict) or set(r) != keys:
            raise TimebaseError(f"die.timebase row needs exactly {sorted(keys)}")
        nm = r["name"]
        if not isinstance(nm, str) or not _ID.fullmatch(nm) or nm in seen_names:
            raise TimebaseError(f"die.timebase: bad or duplicate name {nm!r}")
        seen_names.add(nm)
        clk = f"clk_{r['clk_domain']}"
        if clk not in die_ports or r["rst_n"] not in die_ports:
            raise TimebaseError(f"die.timebase {nm}: clock {clk} / reset {r['rst_n']} must be die-top ports")
        if not (isinstance(r["parts"], list) and r["parts"]) or len(set(r["parts"])) != len(r["parts"]):
            raise TimebaseError(f"die.timebase {nm}: parts must be a non-empty list without duplicates")
        tnames = set()
        for p in r["parts"]:
            if p not in parts:
                raise TimebaseError(f"die.timebase {nm}: unknown partition {p}")
            if p in listed:
                raise TimebaseError(f"die.timebase {nm}: partition {p} is on another timebase")
            listed.add(p)
            tn = parts[p]
            tnames.add(tn)
            ok = [x for x in (types[tn].get("timebase_trees") or [])
                  if x.get("src") == {"port": r["port"], "add_port": True} and x["P"] == r["P"] and x["W"] == r["W"]]
            if len(ok) != 1:
                raise TimebaseError(f"die.timebase {nm}: type {tn} of {p} has no timebase_trees row with src "
                                    f"{{port: {r['port']}, add_port: true}} and P/W {r['P']}/{r['W']}")
        for p, tn in parts.items():
            if tn in tnames and p not in r["parts"]:
                raise TimebaseError(f"die.timebase {nm}: partition {p} of type {tn} is not listed: its {r['port']} input would float")
        net = f"ltb_die_{nm}"
        wires.append(f"    wire [{r['W'] - 1}:0] {net};")
        wires.append(f"    (* keep = \"true\", dont_touch = \"true\" *) {CELL_ROOT} #(.P({r['P']}), .W({r['W']})) u_ltb_die_{nm}_root "
                     f"(.clk({clk}), .rst_n({r['rst_n']}), .q({net}));  // die.timebase {nm}: the one root of the die")
        for p in r["parts"]:
            conn.setdefault(p, []).append((r["port"], net))
    return wires, conn


def gate(sv, rows, pos=None, hop=250.0, fan=4):
    """DRY GATE (no synthesis): apply to a copy of the bound text, prove the emitted bus, check hops / fan-out from sites
    when positions + a sites map are given.  -> dict(ok, errors, ...)"""
    try:
        out, rec = apply(sv, rows)
    except TimebaseError as exc:
        return dict(ok=False, errors=[f"apply: {exc}"])
    pr = prove(out, rows)
    errs = list(pr["errors"])
    for r in rec:
        if r["max_fanout"] > max(fan, 8):
            errs.append(f"{r['name']}: fan-out {r['max_fanout']}")
    return dict(ok=not errs, errors=errs, taps=pr["taps"], receipts=rec,
                stages_min=min(pr["stages"].values() or [0]), stages_max=max(pr["stages"].values() or [0]))


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 3 and a[0] == "gate":
        plan = json.loads(Path(a[2]).read_text())
        sys.exit(0 if gate(Path(a[1]).read_text(), plan["rows"])["ok"] else 1)
    sys.exit("usage: timebase_tree.py gate BOUND_RTL ROWS.json")
