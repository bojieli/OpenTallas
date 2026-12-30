"""split_widened_receipt: follow a split-lane-reference module receipt to a successor whose outputs were WIDENED on purpose
(DIE-KV hub_C 12-30, COORD's yes to "equivalence under named zero configuration bits").

Used only by split_reference_carry.py --widened MODULE=SPEC.json, for the one module named.  The successor must be the old
module with one child swapped for a wider child.  Everything below must hold; anything else raises WidenedRefused.

  1. interfaces: same ports in the same order and direction, same parameters; only the outputs named by new_bits are wider.
  2. wrapper: both modules with the changed child cut out and every other child a black box are equivalent on every old
     output bit and every child input; each new port bit is the SAME NET as the named new child output bit, and that net goes
     nowhere else.
  3. child: sequentially equivalent on every old output bit ASSUMING only the configuration bits listed in assume_zero are 0.
     The assumption is applied by forcing exactly those data bits to 0 when the named address is written, nothing else.
  4. directed simulation of the configuration image: every assumed bit must FAULT the old child (so the assumption hides
     nothing the old child accepted), must be accepted by the new child and appear on exactly one new child bit, the old
     outputs unchanged; all of them together likewise; the bit above the highest assumed bit of each word must still fault.

SPEC.json (every key required, no other key):
  {"module": "...", "child_instance": "u_x", "old_child": "...", "new_child": "...",
   "child_map": {"<widened child output>": [new index of old bit 0, old bit 1, ...]},
   "new_bits": {"<module output>[i]": "<child output>[j]"},
   "assume_zero": [{"name": "...", "address": 76, "bit": 32}],
   "protocol": {"clock": "ck", "reset_n": "por_n", "we": "cfg_we", "address": "cfg_addr", "data": "cfg_data",
                "ok": "sealed", "fault": "fault"},
   "image": {"count": 95, "words": {"<address>": "<hex>"}, "seal": {"address": 95, "data": "<hex>"}}}
"""
import hashlib
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import bind_elab as E
import split_lane_reference_export as X

KEYS = {"module", "child_instance", "old_child", "new_child", "child_map", "new_bits", "assume_zero", "protocol", "image"}
PROTOCOL = {"clock", "reset_n", "we", "address", "data", "ok", "fault"}
CUT = "ot_widened_cut"
WORD = re.compile(r"[A-Za-z_]\w*")


class WidenedRefused(ValueError):
    pass


def _bit(text):
    m = re.fullmatch(r"([A-Za-z_]\w*)\[(\d+)\]", text)
    if not m:
        raise WidenedRefused(f"{text}: want NAME[BIT]")
    return m[1], int(m[2])


def check_spec(spec, module):
    if set(spec) != KEYS or spec["module"] != module:
        raise WidenedRefused(f"spec: keys must be exactly {sorted(KEYS)} and module {module}")
    if set(spec["protocol"]) != PROTOCOL or set(spec["image"]) != {"count", "words", "seal"}:
        raise WidenedRefused("spec: protocol / image keys")
    names = [spec[k] for k in ("module", "child_instance", "old_child", "new_child")] + list(spec["protocol"].values()) + list(spec["child_map"])
    if not all(isinstance(n, str) and WORD.fullmatch(n) for n in names) or spec["old_child"] == spec["new_child"]:
        raise WidenedRefused("spec: names")
    bits = spec["assume_zero"]
    if not bits or any(set(a) != {"name", "address", "bit"} for a in bits) or len({(a["address"], a["bit"]) for a in bits}) != len(bits):
        raise WidenedRefused("spec: assume_zero must list each assumed bit once as name / address / bit")
    if not spec["new_bits"] or not spec["child_map"]:
        raise WidenedRefused("spec: new_bits / child_map empty")


def _run(cmd, cwd, what, timeout=3600):
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise WidenedRefused(f"{what}: did not run: {exc}") from exc
    if r.returncode:
        tail = ((r.stdout or "") + (r.stderr or "")).strip().splitlines()[-4:]
        raise WidenedRefused(f"{what}: {' | '.join(tail)[:500]}")
    return r.stdout


def _yosys(script, td, what, yosys):
    path = Path(td) / (re.sub(r"\W+", "_", what) + ".ys")
    path.write_text(script)
    _run([yosys or X._yosys(), "-q", "-s", str(path)], td, what)


def _interface(path, module, yosys):
    i = X.module_interface(path, module, yosys=yosys)
    return {p[0]: p[1:] for p in i["ports"]}, [p[0] for p in i["ports"]], i["parameters"]


def widened_ports(old_file, old, new_file, new, yosys, what):
    """{output: (old width, new width)}; refuses any other interface difference"""
    a, order_a, pa = _interface(old_file, old, yosys)
    b, order_b, pb = _interface(new_file, new, yosys)
    if order_a != order_b or pa != pb:
        raise WidenedRefused(f"{what}: port names / order or parameters differ")
    wider = {}
    for name in order_a:
        x, y = a[name], b[name]                    # direction, width, signed, offset, upto
        if x == y:
            continue
        if x[0] != "output" or y[0] != "output" or x[2:] != y[2:] or x[3] or x[4] or y[1] <= x[1]:
            raise WidenedRefused(f"{what}: port {name} is not a plainly widened output ({x} -> {y})")
        wider[name] = (x[1], y[1])
    return wider, a, b, order_a, pa


def _overrides(body, child, instance):
    found = re.findall(r"\b(\w+)\s*#\s*\(((?:[^()]|\([^()]*\))*)\)\s*" + re.escape(instance) + r"\s*\(", body)
    if len(found) != 1 or found[0][0] != child or len(re.findall(r"\b" + re.escape(child) + r"\b", body)) != 1:
        raise WidenedRefused(f"child {child} is not instantiated exactly once as {instance}")
    params = dict(re.findall(r"\.(\w+)\s*\(\s*(\d+)\s*\)", found[0][1]))
    if len(params) != len([x for x in found[0][1].split(",") if x.strip()]):
        raise WidenedRefused(f"instance {instance}: parameters must be plain numbers")
    return {k: int(v) for k, v in params.items()}


def _decl(ports, order, only=None):
    out = []
    for n in order:
        direction, width = ports[n][0], ports[n][1]
        if direction not in ("input", "output"):
            raise WidenedRefused(f"port {n}: {direction}")
        out.append(f"{direction} wire [{width - 1}:0] {n}")
    return ",\n  ".join(out)


def _param_decl(params):
    return ("#(" + ", ".join(f"parameter integer {k} = {int(v, 2) if isinstance(v, str) else int(v)}" for k, v in params.items()) + ")") if params else ""


def _narrow(order, old_ports, new_ports, child_map, widened_dir="output"):
    """wires for the wide child outputs and the assigns that give the old-shaped outputs"""
    wires, assigns, conn = [], [], []
    for n in order:
        if n in child_map:
            wires.append(f"  wire [{new_ports[n][1] - 1}:0] w_{n};")
            assigns += [f"  assign {n}[{i}] = w_{n}[{j}];" for i, j in enumerate(child_map[n])]
            conn.append(f".{n}(w_{n})")
        else:
            conn.append(f".{n}({n})")
    return wires, assigns, ", ".join(conn)


def _check_map(child_map, wider):
    if set(child_map) != set(wider):
        raise WidenedRefused(f"child_map names {sorted(child_map)}, the child widens {sorted(wider)}")
    for n, m in child_map.items():
        old, new = wider[n]
        if len(m) != old or len(set(m)) != old or any(not (isinstance(j, int) and 0 <= j < new) for j in m):
            raise WidenedRefused(f"child_map {n}: need {old} distinct new indices below {new}")


def wrapper_proof(spec, old_file, new_file, sources, child, td, yosys):
    """step 2.  child = (wider, old ports, new ports, order, parameters) of the swapped child"""
    module, inst = spec["module"], spec["child_instance"]
    wider_c, cold, cnew, corder, cparams = child
    wider, mold, mnew, _order, _p = widened_ports(old_file, module, new_file, module, yosys, "module interface")
    bodies = [E.module_body(Path(f), module) for f in (old_file, new_file)]
    if _overrides(bodies[0], spec["old_child"], inst) != _overrides(bodies[1], spec["new_child"], inst):
        raise WidenedRefused(f"{inst}: parameter values differ between old and new")
    kids = []
    for body in bodies:
        words = set(WORD.findall(re.sub(r"//[^\n]*", "", body)))
        kids.append(sorted(w for w in words if w in sources and w not in (module, spec["old_child"], spec["new_child"])
                           and re.search(r"(?<![.\w])" + w + r"\s*(?:#\s*\(|\s[A-Za-z_]\w*\s*\()", body)))
    if kids[0] != kids[1]:
        raise WidenedRefused(f"other children differ: {sorted(set(kids[0]) ^ set(kids[1]))}")
    cut = f"(* blackbox *)\nmodule {CUT} (\n  {_decl(cnew, corder)});\nendmodule\n"
    through = ", ".join(f".{n}({n})" for n in corder)
    wires, assigns, conn = _narrow(corder, cold, cnew, spec["child_map"])
    stubs = {
        "old": f"module {spec['old_child']} {_param_decl(cparams)} (\n  {_decl(cold, corder)});\n" + "\n".join(wires)
               + f"\n  {CUT} u_cut({conn});\n" + "\n".join(assigns) + "\nendmodule\n",
        "new": f"module {spec['new_child']} {_param_decl(cparams)} (\n  {_decl(cnew, corder)});\n  {CUT} u_cut({through});\nendmodule\n"}
    (Path(td) / "cut.v").write_text(cut)
    files = sorted({str(sources[k]) for k in kids[0]})
    incs = " ".join(f"-I{d}" for d in sorted({str(Path(f).parent) for f in [old_file, new_file, *files]}))
    for tag, src in (("old", old_file), ("new", new_file)):
        (Path(td) / f"stub_{tag}.v").write_text(stubs[tag])
        lib = "".join(f"read_verilog -sv -lib {incs} {f}\n" for f in files)
        _yosys(f"read_verilog -sv -lib cut.v\n{lib}read_verilog -sv {incs} stub_{tag}.v {src}\n"
               f"hierarchy -check -top {module}\nproc\nflatten\nopt_clean\nrename {module} {tag}\nwrite_rtlil {tag}.il\nwrite_json {tag}.json\n",
               td, f"wrapper read {tag}", yosys)
    J = {t: json.loads((Path(td) / f"{t}.json").read_text())["modules"][t] for t in ("old", "new")}
    boxes = [sorted((n, c["type"], json.dumps(c.get("parameters", {}), sort_keys=True)) for n, c in J[t]["cells"].items()
                    if not c["type"].startswith("$") or c["type"].startswith("$paramod")) for t in ("old", "new")]
    if boxes[0] != boxes[1]:
        raise WidenedRefused(f"wrapper black boxes differ: {[x[:2] for x in set(boxes[0]) ^ set(boxes[1])][:6]}")
    cells = J["new"]["cells"]
    cutcell = cells.get(f"{inst}.u_cut")
    if not cutcell or cutcell["type"] != CUT:
        raise WidenedRefused(f"{inst}.u_cut not found after flatten")
    want = {f"{n}[{i}]" for n, (o, w) in wider.items() for i in range(o, w)}
    if set(spec["new_bits"]) != want:
        raise WidenedRefused(f"new_bits names {sorted(spec['new_bits'])}, the module adds {sorted(want)}")
    fresh = {f"{n}[{j}]" for n, (o, w) in wider_c.items() for j in set(range(w)) - set(spec["child_map"][n])}
    if len(set(spec["new_bits"].values())) != len(spec["new_bits"]) or set(spec["new_bits"].values()) != fresh:
        raise WidenedRefused(f"new_bits must take each new child bit {sorted(fresh)} exactly once")
    used = {}
    for c in cells.values():
        for pn, bits in c["connections"].items():
            if c.get("port_directions", {}).get(pn) != "output":
                for b in bits:
                    used[b] = used.get(b, 0) + 1
    outs = [b for p in J["new"]["ports"].values() if p["direction"] == "output" for b in p["bits"]]
    for port, source in sorted(spec["new_bits"].items()):
        (pn, i), (cn, j) = _bit(port), _bit(source)
        net = J["new"]["ports"][pn]["bits"][i]
        if not isinstance(net, int) or net != cutcell["connections"][cn][j]:
            raise WidenedRefused(f"miswired: {port} is not the net {inst}.{source}")
        if used.get(net, 0) or outs.count(net) != 1:
            raise WidenedRefused(f"{inst}.{source} is used besides {port}")
    cut_new = "".join(f"rename {pn} ot_wide_{pn}\ndelete -output w:ot_wide_{pn}\nadd -output {pn} {o}\nconnect -set {pn} ot_wide_{pn}[{o - 1}:0]\n"
                      for pn, (o, _w) in sorted(wider.items()))
    _yosys(f"read_verilog -sv -lib cut.v\n" + "".join(f"read_verilog -sv -lib {incs} {f}\n" for f in files)
           + f"read_rtlil old.il\nread_rtlil new.il\ncd new\n{cut_new}cd ..\nopt_clean\n"
           "equiv_make old new eq\nhierarchy -top eq\nclean\nasync2sync\nequiv_struct\nequiv_simple -seq 5\nequiv_induct -seq 5\nequiv_status -assert\n",
           td, "wrapper equivalence", yosys)
    return wider, kids[0]


def _masked(spec, ports, order, child, child_map, new_ports, params, top, sources_of):
    p = spec["protocol"]
    width = ports[p["data"]][1]
    terms = " | ".join(f"(({p['we']} && {p['address']} == {ports[p['address']][1]}'d{a['address']}) ? {width}'h{1 << a['bit']:x} : {width}'h0)"
                       for a in spec["assume_zero"])
    wires, assigns, conn = _narrow(order, ports, new_ports, child_map)
    conn = conn.replace(f".{p['data']}({p['data']})", f".{p['data']}(ot_data)")
    inst = "#(" + ", ".join(f".{k}({v})" for k, v in params.items()) + ")" if params else ""
    return (f"module {top} (\n  {_decl(ports, order)});\n  wire [{width - 1}:0] ot_data = {p['data']} & ~({terms});\n" + "\n".join(wires)
            + f"\n  {child} {inst} u ({conn});\n" + "\n".join(assigns) + "\nendmodule\n")


def child_proof(spec, old_files, new_files, child, params, td, yosys):
    """step 3"""
    wider, old_ports, new_ports, order, _ = child
    p = spec["protocol"]
    if old_ports[p["data"]][0] != "input" or p["address"] not in old_ports or p["we"] not in old_ports:
        raise WidenedRefused("protocol signals are not child inputs")
    for a in spec["assume_zero"]:
        if not (0 <= a["bit"] < old_ports[p["data"]][1] and 0 <= a["address"] < (1 << old_ports[p["address"]][1])):
            raise WidenedRefused(f"assumed bit {a['name']} out of range")
    (Path(td) / "gold.v").write_text(_masked(spec, old_ports, order, spec["old_child"], {}, old_ports, params, "gold", old_files))
    (Path(td) / "gate.v").write_text(_masked(spec, old_ports, order, spec["new_child"], spec["child_map"], new_ports, params, "gate", new_files))
    script = ""
    for tag, files in (("gold", old_files), ("gate", new_files)):
        script += (f"design -reset\nread_verilog -sv {' '.join(map(str, files))} {tag}.v\nhierarchy -check -top {tag}\n"
                   f"setattr -mod -unset keep_hierarchy\nsetattr -unset keep_hierarchy\nproc\nflatten\n"
                   f"memory -nomap\nmemory_map\nasync2sync\nopt_clean\ndesign -stash {tag}_d\n")
    # one AIG of the miter, every flop 0 at time 0 (the unreset age registers of two designs cannot be compared otherwise);
    # dffunmap last, after every opt, so that no clock-enable / sync-reset flop is left for aigmap
    script += ("design -reset\ndesign -copy-from gold_d -as gold gold\ndesign -copy-from gate_d -as gate gate\n"
               "miter -equiv -flatten gold gate m\nhierarchy -top m\nflatten\nmemory_map\ntechmap\nopt -fast\ndffunmap\n"
               "setundef -zero\nsetundef -init -zero\naigmap\nwrite_aiger -zinit m.aig\n")
    _yosys(script, td, "child miter", yosys)
    abc = Path(shutil.which(yosys or X._yosys()) or yosys or X._yosys()).resolve().with_name("yosys-abc")
    out = _run([str(abc), "-c", "read_aiger m.aig; fold; pdr"], td, "child equivalence (abc pdr)")
    if "Property proved." not in out or "was asserted" in out:
        raise WidenedRefused("child not equivalent under the named assumption: " + " | ".join(out.strip().splitlines()[-3:])[:300])
    return "abc pdr on the miter AIG, all flops 0 at time 0"


def directed(spec, old_files, new_files, child, params, td, iverilog=None):
    """step 4"""
    wider, old_ports, new_ports, order, _ = child
    p, image = spec["protocol"], spec["image"]
    dw = old_ports[p["data"]][1]
    base = {int(a): int(v, 16) for a, v in image["words"].items()}
    words = [base.get(a, 0) for a in range(image["count"])]
    if image["seal"]["address"] != image["count"] or any(a >= image["count"] for a in base):
        raise WidenedRefused("image: the seal follows the last data word and every word is below it")
    words.append(int(image["seal"]["data"], 16))
    assumed = [(a["address"], a["bit"], a["name"]) for a in spec["assume_zero"]]
    if any(words[a] >> b & 1 for a, b, _ in assumed):
        raise WidenedRefused("image: an assumed bit is already set in the base image")
    tops = {}
    for a, b, _ in assumed:
        tops[a] = max(tops.get(a, 0), b)
    cases = [("base", [])] + [(f"set {n}", [(a, b)]) for a, b, n in assumed] + [("set all", [(a, b) for a, b, _ in assumed])]
    cases += [(f"above word {a}", [(a, t + 1)]) for a, t in sorted(tops.items()) if t + 1 < dw]
    outs = [n for n in order if old_ports[n][0] == "output" and n not in (p["ok"], p["fault"])]
    fresh = [(n, j) for n, (o, w) in sorted(wider.items()) for j in sorted(set(range(w)) - set(spec["child_map"][n]))]
    other = [n for n in order if old_ports[n][0] == "input" and n not in (p["clock"], p["reset_n"], p["we"], p["address"], p["data"])]
    if other:
        raise WidenedRefused(f"child has inputs the image does not drive: {other}")

    def bench(tag, childname, ports):
        regs = f"reg {p['clock']}=0, {p['reset_n']}=0, {p['we']}=0; reg [{old_ports[p['address']][1] - 1}:0] {p['address']}=0; reg [{dw - 1}:0] {p['data']}=0;\n"
        wires = "".join(f"wire [{ports[n][1] - 1}:0] {n};\n" for n in order if ports[n][0] == "output")
        inst = "#(" + ", ".join(f".{k}({v})" for k, v in params.items()) + ")" if params else ""
        body = ""
        for c, (_name, sets) in enumerate(cases):
            body += f" {p['we']}=0; {p['reset_n']}=0; repeat(3) @(negedge {p['clock']}); {p['reset_n']}=1; repeat(5) @(negedge {p['clock']});\n"
            for a, v in enumerate(words):
                for sa, sb in sets:
                    if sa == a:
                        v |= 1 << sb
                body += f" {p['we']}=1; {p['address']}={a}; {p['data']}={dw}'h{v:x}; @(negedge {p['clock']});\n"
            body += f" {p['we']}=0; repeat(6) @(negedge {p['clock']});\n"
            if tag == "old":
                body += f" $display(\"R {c} ok=%b fault=%b\", {p['ok']}, {p['fault']});\n"
                body += "".join(f" $display(\"O {c} {n} %b\", {n});\n" for n in outs)
            else:
                body += f" $display(\"R {c} ok=%b fault=%b\", {p['ok']}, {p['fault']});\n"
                body += "".join(f" $display(\"O {c} {n} %b\", {{" + ",".join(f"{n}[{j}]" for j in reversed(spec['child_map'][n])) + "});\n"
                                if n in wider else f" $display(\"O {c} {n} %b\", {n});\n" for n in outs)
                body += "".join(f" $display(\"N {c} {n}[{j}] %b\", {n}[{j}]);\n" for n, j in fresh)
        conn = ", ".join(f".{n}({n})" for n in order)
        return f"module tb;\n{regs}{wires}{childname} {inst} u ({conn});\nalways #5 {p['clock']}=~{p['clock']};\ninitial begin\n{body} $finish;\nend\nendmodule\n"

    iverilog = iverilog or shutil.which("iverilog")
    if not iverilog:
        raise WidenedRefused("directed simulation: iverilog not found")
    got = {}
    for tag, files, name, ports in (("old", old_files, spec["old_child"], old_ports), ("new", new_files, spec["new_child"], new_ports)):
        (Path(td) / f"tb_{tag}.sv").write_text(bench(tag, name, ports))
        _run([iverilog, "-g2012", "-s", "tb", "-o", f"tb_{tag}.vvp", f"tb_{tag}.sv", *map(str, files)], td, f"directed compile {tag}")
        out = _run([str(Path(iverilog).with_name("vvp")), f"tb_{tag}.vvp"], td, f"directed run {tag}")
        rows = {}
        for line in out.splitlines():
            kind, case, rest = (line.split(" ", 2) + ["", ""])[:3]
            if kind in ("R", "O", "N"):
                k, v = rest.rsplit(" ", 1) if kind != "R" else ("state", rest)
                rows[(kind, int(case), k)] = v
        got[tag] = rows
    old, new, facts = got["old"], got["new"], {}
    for c, (name, sets) in enumerate(cases):
        o, n = old.get(("R", c, "state")), new.get(("R", c, "state"))
        base_old = {k: old.get(("O", 0, k)) for k in outs}
        values = [new.get(("N", c, f"{p_}[{j}]")) for p_, j in fresh]
        if o is None or n is None or None in values:
            raise WidenedRefused(f"directed {name}: no result")
        same = all(new.get(("O", c, k)) == base_old[k] and base_old[k] and set(base_old[k]) <= {"0", "1"} for k in outs)
        if name == "base":
            if not (o == n == "ok=1 fault=0" and same and set(values) == {"0"} and all(old[("O", 0, k)] == new[("O", 0, k)] for k in outs)):
                raise WidenedRefused(f"directed base image: old {o}, new {n}, new bits {values}, old outputs equal {same}")
        elif name.startswith("above"):
            if not n.endswith("fault=1"):
                raise WidenedRefused(f"directed {name}: the new child accepts a bit beyond the assumed ones ({n})")
        else:
            if o != "ok=0 fault=1":
                raise WidenedRefused(f"directed {name}: the old child does not reject it ({o}): not a new configuration bit")
            if n != "ok=1 fault=0" or not same or values.count("1") != len(sets) or values.count("0") != len(values) - len(sets):
                raise WidenedRefused(f"directed {name}: new {n}, new bits {dict(zip([f'{a}[{j}]' for a, j in fresh], values))}, old outputs unchanged {same}")
        facts[name] = dict(old=o, new=n, new_bits={f"{a}[{j}]": v for (a, j), v in zip(fresh, values)})
    single = [tuple(k for k, v in facts[f"set {name}"]["new_bits"].items() if v == "1") for _a, _b, name in assumed]
    if len(set(single)) != len(single):
        raise WidenedRefused("directed: two assumed bits reach the same new bit")
    for (_a, _b, name), s in zip(assumed, single):
        facts[f"set {name}"]["carried_on"] = s[0]
    return facts


def prove(spec, module, old_file, new_file, sources, yosys=None, iverilog=None):
    """sources: {module: file} of the new set.  Returns the proof record or raises WidenedRefused."""
    check_spec(spec, module)
    old_file, new_file = Path(old_file).resolve(), Path(new_file).resolve()
    kid_files = {}
    for side in ("old", "new"):
        name = spec[f"{side}_child"]
        if name not in sources:
            raise WidenedRefused(f"child {name}: no source file in the new set")
        files, todo, seen = [], [name], set()
        while todo:                               # the child and everything below it
            m = todo.pop()
            if m in seen:
                continue
            seen.add(m)
            files.append(Path(sources[m]).resolve())
            body = E.module_body(Path(sources[m]), m)
            todo += [w for w in set(WORD.findall(re.sub(r"//[^\n]*", "", body))) if w in sources and w != m
                     and re.search(r"(?<![.\w])" + w + r"\s*(?:#\s*\(|\s[A-Za-z_]\w*\s*\()", body)]
        kid_files[side] = list(dict.fromkeys(files))
    with tempfile.TemporaryDirectory(prefix="widened_") as td:
        child = widened_ports(sources[spec["old_child"]], spec["old_child"], sources[spec["new_child"]], spec["new_child"], yosys, "child interface")
        _check_map(spec["child_map"], child[0])
        params = _overrides(E.module_body(new_file, module), spec["new_child"], spec["child_instance"])
        wider, others = wrapper_proof(spec, old_file, new_file, sources, child, td, yosys)
        how = child_proof(spec, kid_files["old"], kid_files["new"], child, params, td, yosys)
        facts = directed(spec, kid_files["old"], kid_files["new"], child, params, td, iverilog)
    sha = lambda f: hashlib.sha256(Path(f).read_bytes()).hexdigest()
    return dict(spec=spec, widened_outputs={k: list(v) for k, v in wider.items()}, child_proof=how, directed=facts,
                black_box_children=others, files={str(f): sha(f) for f in [old_file, new_file, *kid_files["old"], *kid_files["new"]]},
                tool_sha256=sha(__file__), yosys=X._yosys_version(yosys))
