#!/usr/bin/env python3
"""Prove that hard-core input legs of a bound die are driven only by constants (KV-IDSTRAP, COORD 11-30).

OWNER 10-25 (ID straps tied at the parent) lets a constant ID leg be a false path.  This check is the precondition for
doing that on a position-ID leg that is not a strap port: starting at every bit of the named core input pins, walk the
driver cone of the BOUND netlist backwards, through partition boundaries and the die top, until every branch ends in a
constant.  Anything else is NOT PROVEN: a die input, an undriven or multiply driven bit, any module that is not on the
reviewed list below, any yosys sequential or memory cell, a combinational loop.

Reviewed modules (rtl source text pinned by sha; a changed source is NOT reviewed and fails the proof):
  ot_dp_id_src                      y = parameter V: the ONLY accepted origin besides a netlist literal
  ot_dp_id_add / ot_dp_id_rot       y = a + K / wiring rotate (no state)
  ot_dp_st, ot_dp_dly(_keep)        plain data registers: q[i] is d[i] later (no data reset, no enable)
  ot_dp_clk_landing_cas             count-aligned ring FIFO: q[i] carries d[i] words (slot write, one-hot read mux)
So "proven" means QUASI-STATIC: after the transport registers have filled once, the leg holds one fixed value for ever.
It says nothing about the value before that (reset / ring not armed); control pins (clock, reset, strap_k, epoch bit) are
not part of the data cone.  The value reached is computed too and reported, so a wrong chain shows as a wrong ID.

  netlist  BIND_OUT NETLIST.json [--source F ...] [--plan PLAN --repo ROOT]   yosys JSON of the bound top + partitions
  check    NETLIST.json REPORT.json --rtl FILE ... [--pins REGEX] [--top NAME]
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

# sha256[:16] of the comment/whitespace-free text of each reviewed module (module .. endmodule)
# (a module may have two reviewed texts: the KV bound tree's and main's, whose additions are opt-in write-enable /
# select-lockup parameters with the same slot write and one-hot read)
PINS = {
    "ot_dp_id_src": {"031c6eea5ac070bb"},
    "ot_dp_id_add": {"e195b78b1ac2425c"},
    "ot_dp_id_rot": {"de02548000c1f628"},
    "ot_dp_st": {"82fcf5d2434338f5"},
    "ot_dp_dly": {"7a1ba33f220307ce"},
    "ot_dp_dly_keep": {"e64b4e1de2a0985e"},
    "ot_dp_clk_landing_cas": {"d590b334bc7a6af9", "9dc285dc2be34ac7"},
    "ot_meso_ring_ca": {"8b5a530a24f030ab", "f23c47fa89580ae7"},
    "ot_meso_dsel": {"7266b53eeb23a644", "e31994f9ada87683"},
    "ot_meso_q_ff": {"9bb0eb68f3dec63b"},
    "ot_meso_face_ff": {"2c9657dfd8ecde77"},
}
ORIGIN = "ot_dp_id_src"
TRANSPORT = {"ot_dp_st": {"q": "d", "eq": "ea"}, "ot_dp_dly": {"q": "d"}, "ot_dp_dly_keep": {"q": "d"},
             "ot_dp_clk_landing_cas": {"q": "d"}}
# modules instantiated inside a reviewed one that carry data: pinned with it
SUPPORT = {"ot_dp_clk_landing_cas": ("ot_meso_ring_ca", "ot_meso_dsel", "ot_meso_q_ff", "ot_meso_face_ff")}
REVIEWED = (ORIGIN, "ot_dp_id_add", "ot_dp_id_rot") + tuple(TRANSPORT)


def module_text_sha(text, name):
    clean = re.sub(r"//[^\n]*", "", re.sub(r"/\*.*?\*/", " ", text, flags=re.S))
    found = re.findall(r"\bmodule\s+%s\b.*?\bendmodule\b" % re.escape(name), clean, flags=re.S)
    if not found:
        return None
    return {hashlib.sha256(" ".join(f.split()).encode()).hexdigest()[:16] for f in found}


def source_shas(files):
    names = set(REVIEWED) | {s for v in SUPPORT.values() for s in v}
    out = {}
    for f in files:
        text = Path(f).read_text(errors="replace")
        for n in names:
            if re.search(r"\bmodule\s+%s\b" % n, text):
                out.setdefault(n, set()).update(module_text_sha(text, n) or ())
    return out


def reviewed(shas, pins=None):
    """-> ({module accepted}, {module: reason it is not})"""
    pins = PINS if pins is None else pins
    ok, bad = set(), {}
    for n in REVIEWED:
        need = (n,) + SUPPORT.get(n, ())
        why = [f"{m}: " + (f"source sha {sorted(shas[m])} not reviewed" if shas.get(m) else "no source")
               for m in need if not shas.get(m) or not shas[m] <= set(pins.get(m, ()))]
        if why:
            bad[n] = "; ".join(why)
        else:
            ok.add(n)
    return ok, bad


def base_name(ctype):
    """module name of a (possibly $paramod) cell type"""
    if ctype.startswith("$paramod"):
        return next((p.lstrip("\\") for p in ctype.split("\\")[1:] if p), ctype).split("=")[0]
    return ctype


def param_int(v):
    if isinstance(v, str) and v and set(v) <= set("01"):
        return int(v, 2)
    return int(v)


class Design:
    def __init__(self, netlist, accepted, rejected=None, top=None):
        self.mods = netlist["modules"]
        self.accepted = accepted
        self.rejected = rejected or {}
        self.bodies = {n for n, m in self.mods.items()
                       if m.get("cells") is not None and not _is_box(m)}
        used = {c["type"] for n in self.bodies for c in self.mods[n]["cells"].values()}
        tops = [n for n in self.bodies if n not in used and self.mods[n]["cells"]]
        if top is None:
            if len(tops) != 1:
                raise SystemExit(f"const_id_legs: need exactly one top, found {tops[:8]} (--top)")
            top = tops[0]
        self.top = top
        self._drv, self.memo = {}, {}

    def drivers(self, mod):
        """bit -> [("port", name, i) | ("cell", cell, port, i)]"""
        if mod not in self._drv:
            m, d = self.mods[mod], {}
            for pn, p in m.get("ports", {}).items():
                if p["direction"] in ("input", "inout"):
                    for i, b in enumerate(p["bits"]):
                        d.setdefault(b, []).append(("port", pn, i))
            for cn, c in m["cells"].items():
                dirs = self.cell_dirs(c)
                for pn, bits in c["connections"].items():
                    if dirs.get(pn) in ("output", "inout", None):
                        for i, b in enumerate(bits):
                            if isinstance(b, int):
                                d.setdefault(b, []).append(("cell", cn, pn, i))
            self._drv[mod] = d
        return self._drv[mod]

    def cell_dirs(self, c):
        if c.get("port_directions"):
            return c["port_directions"]
        m = self.mods.get(c["type"])
        return {pn: p["direction"] for pn, p in m.get("ports", {}).items()} if m else {}

    def trace(self, path, mod, bit):
        """path = ((parent module, cell name), ...) from the top; -> (value 0/1 or None, [problems], {origins})"""
        key = (path, mod, bit)
        if key in self.memo:
            return self.memo[key]
        stack, active = [key], set()
        # explicit stack: die lane chains are far deeper than Python's recursion limit
        while stack:
            k = stack[-1]
            if k in self.memo:
                stack.pop()
                continue
            step = self.step(*k)
            if step[0] == "leaf":
                self.memo[k] = step[1]
                stack.pop()
                continue
            _, deps, fold = step
            todo = [d for d in deps if d not in self.memo]
            if not todo:
                self.memo[k] = fold([self.memo[d] for d in deps])
                active.discard(k)
                stack.pop()
                continue
            if k in active:      # a dependency is still open although expanded before: a loop
                self.memo[k] = (None, [f"loop at {where(k[0])} {k[1]} bit {k[2]}"], frozenset())
                active.discard(k)
                stack.pop()
                continue
            active.add(k)
            for d in todo:
                if d in active:
                    self.memo[d] = (None, [f"loop at {where(d[0])} {d[1]} bit {d[2]}"], frozenset())
                else:
                    stack.append(d)
        return self.memo[(path, mod, bit)]

    def step(self, path, mod, bit):
        bad = lambda why: ("leaf", (None, [why], frozenset()))
        if not isinstance(bit, int):
            if bit in ("0", "1"):
                return ("leaf", (int(bit), [], frozenset([f"literal in {where(path) or mod}"])))
            return bad(f"{bit!r} (undriven or x) in {where(path) or mod}")
        drv = self.drivers(mod).get(bit, [])
        if len(drv) != 1:
            return bad(f"{'no' if not drv else 'multiple'} driver(s) in {where(path) or mod}")
        d = drv[0]
        if d[0] == "port":
            _, pn, i = d
            if not path:
                return bad(f"die input {pn}[{i}]")
            pmod, cname = path[-1]
            conn = self.mods[pmod]["cells"][cname]["connections"].get(pn)
            width = len(self.mods[mod]["ports"][pn]["bits"])
            if conn is None or len(conn) != width:
                return bad(f"port {where(path)}.{pn} unconnected or width mismatch")
            return one((path[:-1], pmod, conn[i]))
        _, cname, pn, i = d
        c = self.mods[mod]["cells"][cname]
        ctype, conns = c["type"], c["connections"]
        here = (where(path) + "/" if path else "") + cname
        if ctype in self.bodies:
            return one((path + ((mod, cname),), ctype, self.mods[ctype]["ports"][pn]["bits"][i]))
        name = base_name(ctype)
        if ctype.startswith("$") and not ctype.startswith("$paramod"):
            if re.search(r"ff|latch|mem|sr$", ctype):
                return bad(f"sequential/memory cell {ctype} at {here}")
            ins = [b for p, bs in conns.items() if self.cell_dirs(c).get(p) == "input" for b in bs]
            if ctype == "$buf" or ctype == "$pos":
                return one((path, mod, conns["A"][i])) if i < len(conns["A"]) else bad(f"extension at {here}")

            def fold(rs, here=here, ctype=ctype):
                val, probs, orig = merge(rs)
                return (None, probs, orig) if probs else (None, [], orig | {f"unevaluated {ctype} at {here}"})
            return ("deps", [(path, mod, b) for b in ins], fold)
        if name not in self.accepted:
            return bad(f"module {name} at {here}: " + self.rejected.get(name, "not a reviewed source or transport"))
        params = c.get("parameters", {})
        if name == ORIGIN:
            if pn != "y":
                return bad(f"{name} port {pn} at {here}")
            v = param_int(params.get("V", 0))
            return ("leaf", ((v >> i) & 1, [], frozenset([f"{name} {here} V={v}"])))
        if name == "ot_dp_id_add":
            a, k = conns.get("a", []), param_int(params.get("K", 0))
            if pn != "y" or i >= len(a):
                return bad(f"{name} shape at {here}")

            def add(rs, i=i, k=k):
                val, probs, orig = merge(rs)
                if probs or any(r[0] is None for r in rs):
                    return (None, probs, orig)
                s = sum(r[0] << j for j, r in enumerate(rs)) + k
                return ((s >> i) & 1, [], orig)
            return ("deps", [(path, mod, b) for b in a[:i + 1]], add)
        if name == "ot_dp_id_rot":
            a, w = conns.get("a", []), param_int(params.get("W", 1))
            n = param_int(params.get("N", 2))
            if len(a) != n * w:
                return bad(f"{name} shape at {here}")
            j = i if pn == "o" else (i + w) % (n * w) if pn == "y" else None   # y = {a[W-1:0], a[N*W-1:W]}
            return bad(f"{name} port {pn} at {here}") if j is None else one((path, mod, a[j]))
        src = TRANSPORT[name].get(pn)
        if src is None or src not in conns or i >= len(conns[src]) or len(conns[src]) != len(conns[pn]):
            return bad(f"{name} output {pn} has no reviewed data input at {here}")
        return one((path, mod, conns[src][i]))


def _is_box(m):
    a = m.get("attributes", {})
    return any(int(str(a.get(k, "0")), 2) for k in ("blackbox", "whitebox"))


def one(dep):
    return ("deps", [dep], lambda rs: rs[0])


def merge(rs):
    probs, orig = [], frozenset()
    for _, p, o in rs:
        probs += [x for x in p if x not in probs]
        orig |= o
    return None, probs[:6], orig


def where(path):
    return "/".join(c for _, c in path)


def instances(design):
    """every cell below the top, with its path"""
    todo = [((), design.top)]
    while todo:
        path, mod = todo.pop()
        for cn, c in design.mods[mod]["cells"].items():
            yield path, mod, cn, c
            if c["type"] in design.bodies:
                todo.append((path + ((mod, cn),), c["type"]))


def check(design, pin_re, module_re=None):
    """-> one record per (instance, port) whose port name matches pin_re on a cell that is not itself a reviewed cell"""
    pat, mpat = re.compile(pin_re), re.compile(module_re) if module_re else None
    out = []
    for path, mod, cn, c in instances(design):
        if c["type"] in design.bodies or base_name(c["type"]) in REVIEWED or c["type"].startswith("$"):
            continue
        for pn, bits in sorted(c["connections"].items()):
            if not pat.fullmatch(pn) or (mpat and not mpat.search(mod)) or design.cell_dirs(c).get(pn) == "output":
                continue
            rs = [design.trace(path, mod, b) for b in bits]
            _, probs, orig = merge(rs)
            opaque = [o for o in orig if o.startswith("unevaluated")]
            proven = bool(bits) and not probs and not opaque and all(r[0] is not None for r in rs)
            out.append(dict(partition=where(path), module=mod, core=cn, core_module=base_name(c["type"]), port=pn,
                            width=len(bits), proven=proven,
                            value=sum(r[0] << i for i, r in enumerate(rs)) if proven else None,
                            origins=sorted(o for o in orig if not o.startswith("unevaluated"))[:4],
                            reasons=(probs or opaque)[:6]))
    return sorted(out, key=lambda r: (r["module"], r["partition"], r["core"], r["port"]))


_PORT_DECL = re.compile(r"\b(input|output|inout)\b\s*(?:(?:wire|reg|logic|var|signed|unsigned|integer)\b\s*)*"
                        r"(?:\[(?:[^\[\]]|\[[^\]]*\])*\]\s*)*"
                        r"((?:\\\S+|[A-Za-z_]\w*)(?:\s*,\s*(?!(?:input|output|inout|wire|reg|logic)\b)[A-Za-z_]\w*)*)")


def port_directions(text):
    """{module: {port: direction}}, parameterised widths included (core_conns_from_bind.module_directions skips them);
    a name declared both ways inside one module (task arguments) gets no direction"""
    text = re.sub(r"//[^\n]*", "", re.sub(r"/\*.*?\*/", " ", text, flags=re.S))
    out = {}
    for m in re.finditer(r"\bmodule\s+([A-Za-z_]\w*)(.*?)\bendmodule\b", text, flags=re.S):
        body = re.sub(r"\b(function|task)\b.*?\bend\1\b", " ", m[2], flags=re.S)
        ports, bad = {}, set()
        for d in _PORT_DECL.finditer(body):
            for name in d[2].split(","):
                name = name.strip().lstrip("\\")
                if ports.setdefault(name, d[1]) != d[1]:
                    bad.add(name)
        out[m[1]] = {p: v for p, v in ports.items() if p not in bad}
    return out


def source_directions(files):
    """{module: {port: "input"|"output"|"inout"}} from source text; a module with two different declarations is dropped
    (its pins then count as possible drivers, so a cone that meets it cannot be proven)"""
    seen, clash = {}, set()
    for f in files:
        for m, ports in port_directions(Path(f).read_text(errors="replace")).items():
            if seen.setdefault(m, ports) != ports:
                clash.add(m)
    return {m: d for m, d in seen.items() if m not in clash}


def lef_directions(plan_json, repo):
    """{module: {port: direction}} of the plan's hard cores, from their LEFs (they have no RTL in the bound sources)"""
    from core_conns_from_bind import hc_port_directions
    out = {}
    for t in json.loads(Path(plan_json).read_text())["partition_types"].values():
        for h in t.get("hard_cores") or []:
            m = h.get("module")
            if m and m not in out:
                d = hc_port_directions(h, repo)
                if d:
                    out[m] = {p: v.lower() for p, v in d.items() if v != "UNKNOWN"}
    return out


def add_directions(netlist_json, directions):
    """give every cell of an undeclared module its port directions (yosys read the bound modules only)"""
    mods = netlist_json["modules"]
    missing = set()
    for m in mods.values():
        for c in m.get("cells", {}).values():
            if c["type"] in mods or c["type"].startswith("$") and not c["type"].startswith("$paramod"):
                continue
            d = directions.get(base_name(c["type"]))
            if d is None:
                missing.add(base_name(c["type"]))
            else:
                c["port_directions"] = {p: d[p] for p in c["connections"] if p in d}
    return sorted(missing)


def netlist(bind_out, out_json, extra_sources, plan=None, repo=None, yosys=None):
    """yosys read + proc of the bound top and partition modules ONLY (no hierarchy: every other module stays an opaque
    cell whose port directions come from its source text)"""
    bind_out, out_json = Path(bind_out).resolve(), Path(out_json).resolve()
    cells = bind_out / "rtl" / "bind_cells.sv"
    bodies = sorted(p for p in (bind_out / "rtl").glob("*.sv") if p != cells)
    prologue = (bind_out / "asbuilt.ys").read_text().split("\n") if (bind_out / "asbuilt.ys").exists() else []
    flags = next((re.findall(r"(?<=\s)-[ID]\S+", " " + l) for l in prologue if l.startswith("read_verilog")), [])
    ys = out_json.with_suffix(".ys")
    ys.write_text("".join(f"read_verilog -sv {' '.join(flags)} {b}\n" for b in bodies) +
                  f"proc\nwrite_json {out_json}\n")
    yosys = yosys or os.environ.get("OT_BIND_YOSYS") or shutil.which("yosys")
    if not yosys:
        raise SystemExit("const_id_legs: no yosys (set OT_BIND_YOSYS)")
    subprocess.run([yosys, "-q", "-s", str(ys)], check=True)
    libs = [l.strip() for l in (bind_out / "bind.f").read_text().split("\n") if l.strip()]
    libs += [str(Path(s).resolve()) for s in extra_sources] + [str(cells)]
    data = json.loads(out_json.read_text())
    directions = lef_directions(plan, repo) if plan else {}
    directions.update(source_directions(dict.fromkeys(libs)))
    missing = add_directions(data, directions)
    out_json.write_text(json.dumps(data))
    return missing, bodies


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("netlist")
    p.add_argument("bind_out")
    p.add_argument("json")
    p.add_argument("--source", action="append", default=[])
    p.add_argument("--plan", help="plan JSON: hard-core port directions from their LEFs")
    p.add_argument("--repo", help="repo root of the plan's LEF paths")
    p = sub.add_parser("shas")
    p.add_argument("files", nargs="+")
    p = sub.add_parser("check")
    p.add_argument("json")
    p.add_argument("report")
    p.add_argument("--rtl", action="append", required=True, help="source files of the reviewed modules")
    p.add_argument("--pins", default=r"pc__pc|pc__cfg_stack")
    p.add_argument("--module", help="only bound modules matching this regex")
    p.add_argument("--top")
    a = ap.parse_args(argv)
    if a.cmd == "netlist":
        missing, bodies = netlist(a.bind_out, a.json, a.source, a.plan, a.repo)
        print(f"const_id_legs netlist: {len(bodies)} bound files -> {a.json}; "
              f"{len(missing)} modules without a source declaration {missing[:8]}")
        return 0
    if a.cmd == "shas":
        for n, s in sorted(source_shas(a.files).items()):
            print(f'    "{n}": "{",".join(sorted(s))}",')
        return 0
    raw = Path(a.json).read_bytes()
    shas = source_shas(a.rtl)
    ok, bad = reviewed(shas)
    design = Design(json.loads(raw), ok, bad, a.top)
    legs = check(design, a.pins, a.module)
    n = sum(r["proven"] for r in legs)
    rep = dict(schema="opentallas.const_id_legs.v1", netlist_sha256=hashlib.sha256(raw).hexdigest(), top=design.top,
               pins=a.pins, reviewed=sorted(ok), not_reviewed=bad, legs=legs, n_legs=len(legs), n_proven=n)
    Path(a.report).write_text(json.dumps(rep, indent=1) + "\n")
    print(f"const_id_legs: {n}/{len(legs)} legs proven constant" +
          (f"; NOT reviewed: {sorted(bad)}" if bad else ""))
    for r in [r for r in legs if not r["proven"]][:20]:
        print("  NOT PROVEN", r["partition"], r["core"], r["port"], r["reasons"][:2])
    return 0 if legs and n == len(legs) else 1


if __name__ == "__main__":
    sys.exit(main())
