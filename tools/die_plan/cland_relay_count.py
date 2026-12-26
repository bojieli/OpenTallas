#!/usr/bin/env python3
"""cland_relay_count.py --plan PLAN.json --table LANDING.json [--top BOUND_TOP.sv] [--body TYPE=FILE ...] [--want PART=N ...]

The line cland_relay__<part> carries the count start of a region from its origin block to the region's second block.  Its arrival is
fixed to a cycle: every register on it that the count does not know moves the data of all crossings of the second block by one cycle,
for small numbers without any fault (rings, 12-25: 1 .. 3 registers at depth 8 are silent).  So for every such line:

  PLAN   the plan edge has no die relays, and the table's stages = 2 (tx + rx flop) + landing_relay_tx_stages of the origin type
         + landing_relay_rx_stages of the second block's type
  TOP    (--top) in the bound die top the net of the second block's cland_rstart_in comes from the origin block's tx pin with 0 registers
         in between; a driver that is neither a wire, an assign, a buffer nor a known register is refused, not passed over
  BODY   (--body) in the bound block bodies the registers between the origin start and cland_rstart_out (origin), and between
         cland_rstart_in and the block's own cland_start (second block), are 1 + tx and 1 + rx; cland_start_d has one less
  A net with two drivers, a register with parameters other than W and R, and a text with `ifdef are refused.
  WANT   (--want) the depth agreed for a line

One output line per relay line, then CLAND_RELAY PASS or FAIL; exit 0 / 1, exit 2 when nothing could be checked."""
import argparse
import json
import re
import sys

STAGES = 2                                   # count_align_bind.RELAY_STAGES: the tx and the rx flop
REG = re.compile(r"^(ot_dp_landing_relay|ot_dp_rrelay|ot_dp_landing_face|ot_die_mon_relay\w*|ot_dp_landing_collect|ot_hdc_v41x_kreg|"
                 r"ot_dp_landing_relay_rep|(DFF|DLL|DHL|SDF|ASYNC_DFF)\w*)$")
BUF = re.compile(r"^(BUF|HB|CKBUF|INV|CKINV)\w*$")
INST = re.compile(r"^\s*(?:\(\*.*?\*\)\s*)?([A-Za-z_]\w*)\s*(#\s*\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\)\s*)?(\\\S+\s|[A-Za-z_]\w*)\s*"
                  r"\(\s*(\.(?:.|\n)*?)\)\s*;", re.M)
PIN = re.compile(r"\.(\w+)\s*\(\s*((?:[^()]|\([^()]*\))*?)\s*\)")
ASG = re.compile(r"^\s*assign\s+([\w.\\\[\]$]+)\s*=\s*([^;]+);", re.M)
OUT = ("q", "Q", "QN", "Y", "y", "ready_o", "o")
IN = ("d", "D", "A", "a", "ready_i", "i")


def netlist(text):
    """({net: (instance, module, input net)}, {instance name: (module, {pin: net})}) of one Verilog text"""
    text = re.sub(r"//[^\n]*", "", re.sub(r"/\*.*?\*/", "", text, flags=re.S))
    drv, inst, bad = {}, {}, {}
    for m in INST.finditer(text):
        mod, name, pins = m.group(1), m.group(3).strip(), dict(PIN.findall(m.group(4)))
        if mod in ("module", "assign", "always", "wire", "input", "output", "initial", "if", "else"):
            continue
        inst[name] = (mod, pins)
        if REG.match(mod) or BUF.match(mod):
            o = next((pins[p] for p in OUT if p in pins), None)
            if o is not None:
                if o in drv:
                    bad[o] = "two drivers"
                extra = [p for p in re.findall(r"\.(\w+)\s*\(", m.group(2) or "") if p not in ("W", "R")]
                if REG.match(mod) and (extra or (m.group(2) and not re.search(r"\.\w+\s*\(", m.group(2)))):
                    bad[o] = f"parameters {' '.join((m.group(2) or '').split())} of {name}"
                drv[o] = (name, mod, next((pins[p] for p in IN if p in pins), None))
    for m in ASG.finditer(text):
        if m.group(1) in drv:
            bad[m.group(1)] = "two drivers"
        drv[m.group(1)] = ("assign", "assign", m.group(2).strip())
    for n, why in bad.items():
        drv[n] = (why, None, None)
    return drv, inst


def walk(drv, net, stop):
    """registers from net back to the first net in stop -> (count, names, end net or None)"""
    n, names, seen = 0, [], set()
    while net not in stop:
        if net in seen or net not in drv:
            return n, names, None if net in seen or net is None else f"?{net}"
        seen.add(net)
        name, mod, src = drv[net]
        if mod is None:
            return n, names, f"?{net}: {name}"
        net = src
        if REG.match(mod):
            n += 1
            names.append(name)
    return n, names, net


def lines_of(plan):
    out = {}
    for e in list(plan.get("ports", [])) + list(plan.get("clock", {}).get("landing_network", {}).get("edges", [])):
        if str(e.get("id", "")).startswith("cland_relay__") and e["dst"]["bus"] == "cland_rstart_in":
            out[e["dst"]["part"]] = e
    return out


def types_of(plan):
    q = plan["partitions"]
    rows = q.items() if isinstance(q, dict) else ((r["name"], r) for r in q)
    return {n: r["type"] for n, r in rows}


def check(plan, table, top=None, bodies=None, want=None):
    """[(part, [messages], [errors])]"""
    ptype, T, parts = types_of(plan), plan["partition_types"], table["count_aligned"]["parts"]
    edges, bodies, want, out = lines_of(plan), bodies or {}, want or {}, []
    relays = {p for p, r in parts.items() if r.get("role") == "relay"}
    drv, inst = netlist(top) if top is not None else ({}, {})
    byinst = {}
    for name, (mod, pins) in inst.items():
        for p in relays | {parts[r]["src"] for r in relays}:
            if name in (p, "u_" + p, "i_" + p):
                byinst[p] = pins
    for part in sorted(relays | set(edges) | set(want)):
        msg, err = [], []
        e, row = edges.get(part), parts.get(part)
        if row is None or row.get("role") != "relay":
            out.append((part, msg, ["not a relay in the table"]))
            continue
        org, st = row["src"], int(row["stages"])
        tx = int(T[ptype[org]].get("landing_relay_tx_stages") or 0)
        rx = int(T[ptype[part]].get("landing_relay_rx_stages") or 0)
        msg.append(f"{org} -> {part} table {st} = 2 + tx {tx} + rx {rx}")
        if st != STAGES + tx + rx:
            err.append(f"table counts {st}, the types have 2 + {tx} + {rx} = {STAGES + tx + rx}")
        if e is None:
            err.append("no cland_relay edge in the plan")
        else:
            if e["src"]["part"] != org:
                err.append(f"plan edge starts at {e['src']['part']}, table at {org}")
            if e.get("relays"):
                err.append(f"{len(e['relays'])} uncounted die register(s) planned on the line")
        if part in want and want[part] != st:
            err.append(f"agreed depth {want[part]}, table {st}")
        if top is not None and "`if" in top:
            err.append("top: `ifdef in the text, a register could hide in a branch")
        elif top is not None:
            a, b = byinst.get(org), byinst.get(part)
            pin = e["src"]["bus"] if e else "cland_rstart_out"
            if not a or not b or pin not in a or "cland_rstart_in" not in b:
                err.append("top: block instance or start pin not found")
            else:
                n, names, end = walk(drv, b["cland_rstart_in"], {a[pin]})
                msg.append(f"top {n}")
                if end != a[pin]:
                    err.append(f"top: the line does not lead back to {org}.{pin} (ends at {end})")
                if n:
                    err.append(f"top: {n} uncounted register(s) on the line: {', '.join(names)}")
        for p, extra, first, stop in ((org, tx, e["src"]["bus"] if e else "cland_rstart_out", {"cland_start"}),
                                      (part, rx, None, {"cland_rstart_in"})):
            if ptype[p] not in bodies:
                continue
            if "`if" in bodies[ptype[p]]:
                err.append(f"body {p}: `ifdef in the text, a register could hide in a branch")
                continue
            d, _ = netlist(bodies[ptype[p]])
            n, names, end = walk(d, first or "cland_start", stop)
            msg.append(f"body {p} {n}")
            if end not in stop:
                err.append(f"body {p}: the line does not lead to {'/'.join(stop)} (ends at {end})")
            elif n != 1 + extra:
                err.append(f"body {p}: {n} registers, counted 1 + {extra}: {', '.join(names)}")
            if first is None and "cland_start_d" in d:         # the copy one register earlier, which start-copy writers use
                n, names, end = walk(d, "cland_start_d", stop)
                if end not in stop or n != extra:
                    err.append(f"body {p}: cland_start_d has {n} registers (ends at {end}), counted {extra}")
        out.append((part, msg, err))
    used = {ptype[p] for r in relays for p in (r, parts[r]["src"])}
    out += [(t, [], ["--body type is on no relay line, nothing of it was checked"]) for t in sorted(set(bodies) - used)]
    return out


def main(argv=None):
    a = argparse.ArgumentParser()
    a.add_argument("--plan", required=True)
    a.add_argument("--table", required=True)
    a.add_argument("--top")
    a.add_argument("--body", action="append", default=[])
    a.add_argument("--want", action="append", default=[])
    a = a.parse_args(argv)
    rd = lambda f: open(f).read()   # noqa: E731
    rows = check(json.loads(rd(a.plan)), json.loads(rd(a.table)), rd(a.top) if a.top else None,
                 {k: rd(v) for k, v in (x.split("=", 1) for x in a.body)},
                 {k: int(v) for k, v in (x.split("=", 1) for x in a.want)})
    for part, msg, err in rows:
        print(f"{'FAIL' if err else 'ok  '} {part}: {' | '.join(msg)}{' || ' + '; '.join(err) if err else ''}")
    if not rows:
        print("CLAND_RELAY NOTHING CHECKED: no relay line in table or plan")
        return 2
    bad = sum(bool(e) for _, _, e in rows)
    scope = "plan and table" + (", die top" if a.top else "") + (f", {len(a.body)} block bodies" if a.body else "")
    print(f"CLAND_RELAY {'FAIL' if bad else 'PASS'}: {len(rows)} lines, {bad} wrong; checked: {scope}")
    return int(bool(bad))


if __name__ == "__main__":
    sys.exit(main())
