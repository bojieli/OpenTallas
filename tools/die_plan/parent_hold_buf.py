#!/usr/bin/env python3
"""PARENT-HOLD-BUF: the parent adds the delay buffers (OWNER 12-06: "the parent adds delay buffers; this is mechanical
and should not block closure").

Reads lanes/PARENT-HOLD-CONTRACTS.tsv (die, type, port, sender, 'required_added_min_delay_ps' = the added FF min
delay the parent must put in front of the receiver's input port) and rewrites a structural parent netlist so every
connection of a contracted receiver input port runs through one chain of HB4xp67 cells per bit:

    python3 tools/die_plan/parent_hold_buf.py apply --top parent.v --contracts PARENT-HOLD-CONTRACTS.tsv --die HEAD \
        --out parent_buf.v --receipt parent_buf.json [--margin-ps 5] [--cell-ps 37.41] [--types t1,t2]
    python3 tools/die_plan/parent_hold_buf.py plan  --contracts ... --die HEAD       # stage counts only
    python3 tools/die_plan/parent_hold_buf.py check --top parent_buf.v --contracts ... --die HEAD   # chains present?

Sizing: k = ceil((required_added_ps + margin_ps) / cell_ps).  cell_ps defaults to the abutted HB4xp67 FF minimum of
die_sta_related.HB4_ABUTTED (37.41 ps; wire only slows a stage, so hold holds for any placement).  Per (type, port)
the worst row over all senders wins (type-hardened, as hold_demand_die_sta).  The chain sits on the PARENT side of
the receiver port (the receiver kit stays as signed).  A port is padded on every bit of every instance of the type;
the setup cost (k x HB4 TT late) is reported per chain in the receipt, and the die STA (die_sta.py ilm/flat) is the
judge of both slacks.  Port-start hold is the parent's job and never a closure blocker (io_hold_qualification).

Parent hook: run `apply` on the structural parent (cluster top.v / die_top.v) before die_sta or before the final
parent route/ECO; the receipt (schema opentallas.parent_hold_buf.v1) lists every chain."""
import argparse
import csv
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

SCHEMA = "opentallas.parent_hold_buf.v1"
CELL = "HB4xp67_ASAP7_75t_R"
CELL_FF_MIN_PS = 37.41           # die_sta_related.HB4_ABUTTED ff_early_ps
CELL_TT_LATE_PS = 67.67          # die_sta_related.HB4_ABUTTED tt_late_ps
CELL_AREA_UM2 = 0.1021
MARGIN_PS = 5.0
HB_PREFIX = "phb"                # instance / wire prefix of every cell this tool adds


UNMEASURED_SENTINELS = ("", "na", "n/a", "unmeasured")


def is_unmeasured(v):
    """DIE-PORT-HOLD 12-12 (COORD): an empty / NA / UNMEASURED required_added_min_delay_ps means nobody measured the port.
    It is NOT a pass and NOT 0 ps: plan / check / apply report it loudly and exit 3 unless --allow-unmeasured."""
    return (v or "").strip().lower() in UNMEASURED_SENTINELS


def load_unmeasured(path, die=None):
    """{type: {port: [sender, ...]}} of the rows with an UNMEASURED sentinel for one die (None = all dies)"""
    out = defaultdict(lambda: defaultdict(list))
    with open(path) as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if die and r["die"] != die:
                continue
            if is_unmeasured(r["required_added_min_delay_ps"]):
                out[r["type"]][r["port_or_lane_input"]].append(r.get("sender", ""))
    return {t: dict(ports) for t, ports in out.items()}


def unmeasured_report(um, types=None):
    """-> (lines, n_ports) of the UNMEASURED ports inside the selected types"""
    lines, n = [], 0
    for t, ports in sorted(um.items()):
        if types and t not in types:
            continue
        for p, snd in sorted(ports.items()):
            n += 1
            lines.append(f"UNMEASURED\t{t}\t{p}\tsender {','.join(x for x in snd if x) or '?'}\tno stages computed")
    return lines, n


def load_contracts(path, die=None):
    """{type: {port: required_added_ps}} (max over senders) for one die (None = all dies)."""
    out = defaultdict(dict)
    with open(path) as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if die and r["die"] != die:
                continue
            if is_unmeasured(r["required_added_min_delay_ps"]):
                continue                # UNMEASURED sentinel: no contract value (see load_unmeasured); never read as 0 / pass
            need = float(r["required_added_min_delay_ps"])
            if need <= 0:
                continue
            cur = out[r["type"]].get(r["port_or_lane_input"], 0.0)
            out[r["type"]][r["port_or_lane_input"]] = max(cur, need)
    return {t: dict(p) for t, p in out.items()}


def stages(need_ps, cell_ps=CELL_FF_MIN_PS, margin_ps=MARGIN_PS):
    return 0 if need_ps <= 0 else int(math.ceil((need_ps + margin_ps) / cell_ps - 1e-9))


def _sid(s):
    return re.sub(r"[^A-Za-z0-9_]", "_", s)


WIRE = re.compile(r"^\s*wire\s*(?:\[\s*(\d+)\s*:\s*(\d+)\s*\])?\s*([^;]+);", re.M)
_COMMENT = re.compile(r"//[^\n]*|/\*.*?\*/|\(\*(?!\s*\)).*?\*\)", re.S)
_ID = re.compile(r"\s*(\\\S+|[A-Za-z_][\w$]*)")


def _blank(text):
    """the text with comments and attributes turned into spaces (same length, so positions hold)"""
    return _COMMENT.sub(lambda m: re.sub(r"[^\n]", " ", m[0]), text)


def _close(text, i):
    """position after the bracket that closes text[i] == '(' ; -1 = never closed"""
    depth = 0
    for j in range(i, len(text)):
        depth += text[j] == "("
        depth -= text[j] == ")"
        if not depth:
            return j + 1
    return -1


def _ws(text, i):
    while i < len(text) and text[i].isspace():
        i += 1
    return i


def _conns(text, i, end):
    """[(port, expression, start of the expression, its end)] of the named connections in text[i:end]; None = a form this tool cannot read"""
    out = []
    i = _ws(text, i)
    while i < end:
        m = re.compile(r"\.\s*([A-Za-z_][\w$]*)\s*\(").match(text, i)
        if not m:
            return None
        j = _close(text, m.end() - 1)
        if j < 0 or j > end:
            return None
        out.append((m[1], text[m.end():j - 1], m.end(), j - 1))
        i = _ws(text, j)
        if i < end:
            if text[i] != ",":
                return None
            i = _ws(text, i + 1)
    return out


def instances(text, mods):
    """-> ([(module, instance, connections)], [what could not be read]) for every use of the modules `mods`, with or without #(parameters).
    A use that cannot be read is a problem, never silently left out (the parameterised headers were, 12-26)."""
    found, unread = [], []
    if not mods:
        return found, unread
    clean = _blank(text)
    use = re.compile(r"(?<![\w$\\.])(%s)(?![\w$])" % "|".join(map(re.escape, sorted(mods, key=len, reverse=True))))
    for m in use.finditer(clean):
        if re.search(r"\bmodule\s+$", clean[max(0, m.start() - 40):m.start()]):
            continue                                    # the module's own header
        bad = f"line {text.count(chr(10), 0, m.start()) + 1}: use of {m[1]} cannot be read"
        i = _ws(clean, m.end())
        if clean.startswith("#", i):
            i = _ws(clean, i + 1)
            i = _close(clean, i) if clean.startswith("(", i) else -1
            if i < 0:
                unread.append(bad)
                continue
        name = _ID.match(clean, i)
        i = _ws(clean, name.end()) if name else -1
        j = _close(clean, i) if name and clean.startswith("(", i) else -1
        conns = _conns(clean, i + 1, j - 1) if j > 0 and clean.startswith(";", _ws(clean, j)) else None
        if conns is None:
            unread.append(bad)
            continue
        found.append((m[1], name[1], conns))
    return found, unread


def wire_widths(text):
    """{net: (msb, lsb)} for every `wire [m:l] a, b;`; scalars map to None."""
    w = {}
    for m in WIRE.finditer(text):
        rng = (int(m[1]), int(m[2])) if m[1] is not None else None
        for n in m[3].split(","):
            n = n.strip()
            if n:
                w[n] = rng
    return w


def _bits(expr, widths):
    """[(net, index|None)] msb first of `net` / `net[i]`; None when not simple or undeclared."""
    expr = expr.strip()
    m = re.fullmatch(r"([A-Za-z_]\w*)\s*\[\s*(\d+)\s*\]", expr)
    if m:
        return [(m[1], int(m[2]))]
    if re.fullmatch(r"[A-Za-z_]\w*", expr) and expr in widths:
        rng = widths[expr]
        if rng is None:
            return [(expr, None)]
        hi, lo = rng
        step = -1 if hi >= lo else 1
        return [(expr, i) for i in range(hi, lo + step, step)]
    return None


def chain_module(n, k):
    """Verilog of the n-bit, k-stage HB4 chain module phbchain_w<n>_k<k> (ports a / y, the partition form)."""
    rng = f"[{n - 1}:0] " if n > 1 else ""
    L = [f"module phbchain_w{n}_k{k} (a, y);", f"    input {rng}a;", f"    output {rng}y;"]
    L += [f"    wire {rng}s{s};" for s in range(k - 1)]
    for i in range(n):
        ix = f"[{i}]" if n > 1 else ""
        for s in range(k):
            src = f"a{ix}" if s == 0 else f"s{s - 1}{ix}"
            dst = f"y{ix}" if s == k - 1 else f"s{s}{ix}"
            L.append(f"    {CELL} h{i}_{s} (.A({src}), .Y({dst}));")
    return "\n".join(L + ["endmodule", ""])


def _sid_like(inst, port):
    return re.sub(r"[^A-Za-z0-9_]", "_", inst), re.sub(r"[^A-Za-z0-9_]", "_", port)


def refine(receipt, die_sta, min_slack_ps=10.0):
    """Closed-loop sizing from a die_sta.json run of a buffered parent: for every chain whose FF hold seam group
    (ending at / starting from phb_<inst>_<port>) has worst slack < min_slack_ps, the shortfall is the capture-side
    latency the contract did not model.  Returns {type: {port: extra_ps}} (max over instances), to be passed as
    apply --adjust so one more stage is added where the margin is under min_slack_ps."""
    seams = die_sta["corners"]["FF"]["seams"]
    worst = {}
    for g, v in seams.items():
        m = v.get("min") or {}
        if m.get("worst") is None:
            continue
        for end in g.split("->"):
            end = end.split("/")[0]
            if end.startswith(HB_PREFIX + "_"):
                worst[end] = min(worst.get(end, 1e18), m["worst"])
    adj = defaultdict(dict)
    for c in receipt["chains"]:
        i, p = _sid_like(c["inst"], c["port"])
        w = worst.get(f"{HB_PREFIX}_{i}_{p}")
        if w is not None and w < min_slack_ps:
            extra = min_slack_ps - w
            adj[c["type"]][c["port"]] = max(adj[c["type"]].get(c["port"], 0.0), extra)
    return {t: dict(p) for t, p in adj.items()}


def apply(text, contracts, cell_ps=CELL_FF_MIN_PS, margin_ps=MARGIN_PS, types=None, form="inline"):
    """(new netlist text, receipt).  form 'inline': HB4 cells in the parent; 'module': one phbchain_w<n>_k<k>
    instance per chain (receipt['modules'] = {name: verilog}; die_sta takes each as a partition).
    Raises ValueError on a contracted connection that is not a simple net."""
    widths = wire_widths(text)
    decls, insts, chains, skipped, modules = [], [], [], [], {}

    found, unread = instances(text, {m for m in contracts if not types or m in types})
    if unread:
        raise ValueError("; ".join(unread[:5]))
    edits = []
    for mod, inst, conns in found:
        for port, expr, x0, x1 in conns:
            need = contracts[mod].get(port)
            if need is None:
                continue
            k = stages(need, cell_ps, margin_ps)
            if not expr.strip():
                skipped.append(dict(inst=inst, type=mod, port=port, why="open"))
                continue
            if expr.strip().startswith(HB_PREFIX + "_"):
                skipped.append(dict(inst=inst, type=mod, port=port, why="already buffered"))
                continue
            bits = _bits(expr, widths)
            if bits is None:
                raise ValueError(f"{inst}.{port}({expr.strip()}): not a simple declared net or bit-select")
            base = f"{HB_PREFIX}_{_sid(inst)}_{_sid(port)}"
            n = len(bits)
            rng = f"[{n - 1}:0] " if n > 1 else ""
            if form == "module":
                mname = f"phbchain_w{n}_k{k}"
                modules[mname] = chain_module(n, k)
                decls.append(f"    wire {rng}{base}_o;")
                insts.append(f"    {mname} {base} (\n        .a({expr.strip()}),\n        .y({base}_o)\n    );")
                edits.append((x0, x1, f"{base}_o"))
                chains.append(dict(inst=inst, type=mod, port=port, bits=n, stages=k, need_ps=need, module=mname,
                                   ff_added_ps_model=round(k * cell_ps, 2), tt_cost_ps_model=round(k * CELL_TT_LATE_PS, 2)))
                continue
            for s in range(k):
                decls.append(f"    wire {rng}{base}_s{s};")
            for i, (net, idx) in enumerate(bits):
                src = net if idx is None else f"{net}[{idx}]"
                pos = n - 1 - i
                for s in range(k):
                    dst = f"{base}_s{s}" + (f"[{pos}]" if n > 1 else "")
                    insts.append(f"    {CELL} {base}_b{pos}_h{s} (.A({src}), .Y({dst}));")
                    src = dst
            edits.append((x0, x1, f"{base}_s{k - 1}"))
            chains.append(dict(inst=inst, type=mod, port=port, bits=n, stages=k, need_ps=need,
                               ff_added_ps_model=round(k * cell_ps, 2), tt_cost_ps_model=round(k * CELL_TT_LATE_PS, 2)))
    out = text
    for x0, x1, new in sorted(edits, reverse=True):
        out = out[:x0] + new + out[x1:]
    end = out.rfind("endmodule")
    if end < 0:
        raise ValueError("no endmodule in parent netlist")
    if insts:
        out = (out[:end] + "    // PARENT-HOLD-BUF delay chains (tools/die_plan/parent_hold_buf.py)\n"
               + "\n".join(decls + insts) + "\n" + out[end:])
    rec = dict(schema=SCHEMA, cell=CELL, cell_ff_min_ps=cell_ps, margin_ps=margin_ps, chains=chains, cells=sum(c["bits"] * c["stages"] for c in chains),
               area_um2=round(sum(c["bits"] * c["stages"] for c in chains) * CELL_AREA_UM2, 3), form=form, modules=modules, skipped=skipped,
               types=sorted({c["type"] for c in chains}), ports=len({(c["type"], c["port"]) for c in chains}))
    return out, rec


def check(text, contracts, types=None):
    """[problem]: every connection of a contracted port must be driven from a phb_ chain.  A use that cannot be read is a problem, and so is a netlist
    in which there was nothing to check."""
    want = {m for m in contracts if not types or m in types}
    found, bad = instances(text, want)
    seen = 0
    for mod, inst, conns in found:
        for port, expr, _x0, _x1 in conns:
            if port in contracts[mod] and expr.strip():
                seen += 1
                if not expr.strip().startswith(HB_PREFIX + "_"):
                    bad.append(f"{inst}.{port} not buffered")
    if want and not seen and not bad:
        bad.append(f"nothing checked: no connected contracted port of {', '.join(sorted(want))} in this netlist")
    return bad


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=["apply", "plan", "check", "refine"])
    ap.add_argument("--top")
    ap.add_argument("--contracts", required=False)
    ap.add_argument("--die")
    ap.add_argument("--out")
    ap.add_argument("--receipt")
    ap.add_argument("--margin-ps", type=float, default=MARGIN_PS)
    ap.add_argument("--cell-ps", type=float, default=CELL_FF_MIN_PS)
    ap.add_argument("--form", choices=["inline", "module"], default="inline")
    ap.add_argument("--chains-v", help="module form: file (suffix) = all phbchain_* modules, or a PARTS dir = one <module>/6_final.v each")
    ap.add_argument("--adjust", help="json {type: {port: extra_ps}} from refine; added to the contract need")
    ap.add_argument("--receipt-in", help="refine: buf.json of the buffered run")
    ap.add_argument("--die-sta", help="refine: die_sta.json of the buffered run")
    ap.add_argument("--min-slack-ps", type=float, default=10.0)
    ap.add_argument("--types", help="comma list; default all contracted types of the die")
    ap.add_argument("--allow-unmeasured", action="store_true", help="plan/check/apply: exit 0 although UNMEASURED ports exist (still printed)")
    a = ap.parse_args(argv)
    c = load_contracts(a.contracts, a.die) if a.contracts else {}
    types = set(a.types.split(",")) if a.types else None
    um_lines, um_n = unmeasured_report(load_unmeasured(a.contracts, a.die), types) if a.contracts else ([], 0)
    um_rc = 3 if um_n and not a.allow_unmeasured else 0

    def um_loud(err=True):
        if um_n:
            f = sys.stderr if err else sys.stdout
            print("\n".join(um_lines), file=f)
            print(f"PARENT_HOLD_BUF UNMEASURED ports {um_n}: unmeasured, no stages computed; this is NOT a pass", file=f)

    if a.cmd == "plan":
        for t, ports in sorted(c.items()):
            if types and t not in types:
                continue
            for p, need in sorted(ports.items()):
                print(f"{t}\t{p}\t{need}\t{stages(need, a.cell_ps, a.margin_ps)}")
        um_loud(err=False)
        return um_rc
    if a.cmd == "refine":
        adj = refine(json.load(open(a.receipt_in)), json.load(open(a.die_sta)), a.min_slack_ps)
        Path(a.out).write_text(json.dumps(adj, indent=1) + "\n")
        print(f"REFINE ports {sum(len(p) for p in adj.values())}")
        return 0
    if a.adjust:
        for t, ports in json.load(open(a.adjust)).items():
            for port, extra in ports.items():
                if t in c and port in c[t]:
                    c[t][port] += extra
    text = Path(a.top).read_text()
    if a.cmd == "check":
        bad = check(text, c, types)
        print("\n".join(bad) or ("PASS" if not um_n else "PASS (measured ports only)"))
        um_loud()
        return 1 if bad else um_rc
    out, rec = apply(text, c, a.cell_ps, a.margin_ps, types, a.form)
    Path(a.out).write_text(out)
    if a.chains_v:
        cv = Path(a.chains_v)
        if cv.suffix:                                   # one file with every module
            cv.write_text("\n".join(rec["modules"][m] for m in sorted(rec["modules"])))
        else:                                           # a PARTS dir: <dir>/<module>/6_final.v + source_ilm.json (die_sta partition form)
            for m, v in rec["modules"].items():
                (cv / m).mkdir(parents=True, exist_ok=True)
                (cv / m / "6_final.v").write_text(v)
                (cv / m / "source_ilm.json").write_text(json.dumps(dict(module=m, type=m, clock_ports=[], cells=0, note="PARENT-HOLD-BUF chain")) + "\n")
    if a.receipt:
        Path(a.receipt).write_text(json.dumps({k: v for k, v in rec.items() if k != "modules"} | {"module_names": sorted(rec["modules"])}, indent=1) + "\n")
    print(f"PARENT_HOLD_BUF chains {len(rec['chains'])} ports {rec['ports']} cells {rec['cells']} area_um2 {rec['area_um2']}")
    um_loud()
    return um_rc


if __name__ == "__main__":
    sys.exit(main())
