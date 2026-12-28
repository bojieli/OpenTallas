"""Optional private data delay for a pass-through branch of a packed input pad.

The ordinary pad and all its local readers remain intact. Only the D input of
a named first output station changes. Keep the copy hierarchical since merging
identical flops would restore the long physical path. Epoch/reset logic stays
on the original output stations. This form only supports full-width direct
data and a station with ea=rst_n.
"""
import math
import re

from kit_assembly import _masked_rtl


def _one(rows, what):
    if len(rows) != 1:
        raise ValueError(f"expected one {what}, found {len(rows)}")
    return rows[0]


def _point(p, outline):
    if not (isinstance(p, list) and len(p) == 2 and
            all(type(x) in (int, float) and math.isfinite(x) and 0 <= x <= bound
                for x, bound in zip(p, outline))):
        raise ValueError(f"invalid pass-through coordinate {p}")
    return tuple(p)


def _places(name, sites, width):
    # A partial hit (e.g. only the low bits survived flattening) is fatal.
    for j, (x, y) in enumerate(sites):
        stage = f"*{name}[./]r\\[{j}\\]\\[*"
        alias = f"*{name}[./]q\\[*" if j + 1 == len(sites) else stage
        yield "set pass_before $is_n"
        yield f"is_place_alt {{{stage}}} {{{alias}}} {{*{name}[./]*}} {x} {y} relay"
        yield f'if {{$is_n - $pass_before != {width}}} {{error "incomplete {name} stage {j}"}}'


def add_copies(t, text, reports, *, verify=False):
    """Run after ordinary station emission. Returns new RTL, placement Tcl and receipts."""
    if (not isinstance(t.get("outline_um"), list) or len(t["outline_um"]) != 2 or
            not all(type(v) in (int, float) and math.isfinite(v) and v > 0 for v in t["outline_um"])):
        raise ValueError("pass-through copies require a finite outline")
    entries = t["passthrough_pad_copies"]
    if not isinstance(entries, dict) or not entries:
        raise ValueError("passthrough_pad_copies must name at least one output")
    tcl = []
    receipts = {}
    for dst, spec in entries.items():
        if not isinstance(spec, dict) or set(spec) != {"input", "regs_um"}:
            raise ValueError(f"{dst}: expected input and regs_um")
        src = spec["input"]
        rows = {}
        for bus, direction in [(src, "in"), (dst, "out")]:
            if not isinstance(bus, str) or not re.fullmatch(r"[A-Za-z_][A-Za-z_0-9]*", bus):
                raise ValueError(f"invalid bus {bus!r}")
            b = _one([e for e in t["buses"] if e["name"] == bus], bus)
            if b["dir"] != direction or b["kind"] != "data":
                raise ValueError(f"{bus}: expected {direction} data")
            row = _one([e for e in reports if e.get("conn") == "bus:" + bus], bus + " station")
            if b["width"] != row["bound_width"] or b["width"] < 2:
                raise ValueError(f"{bus}: width mismatch or scalar")
            rows[bus] = row
        packed = rows[src].get("packed_delay", {})
        width = rows[dst]["bound_width"]
        if (packed.get("master") != "ot_dp_dly" or packed.get("width") != width + 1
                or rows[src]["bound_width"] != width
                or rows[dst].get("stations", [])[:1] != ["u_ist_" + dst + "_0"]):
            raise ValueError(f"{src} -> {dst}: expected an aligned full-width input pad and plain output")
        depth = packed["depth"]
        if not isinstance(spec["regs_um"], list) or len(spec["regs_um"]) != depth:
            raise ValueError(f"{dst}: must copy all {depth} stages")
        sites = [_point(p, t["outline_um"]) for p in spec["regs_um"]]
        plans = [e for e in t["internal_stations"] if e.get("conn") == "bus:" + dst]
        if not plans or len(set(sites)) != depth:
            raise ValueError(f"{dst}: missing station plan or repeated site")
        for plan in plans:
            if (plan.get("launch") != "bus " + src or not plan.get("regs_um")
                    or plan.get("sites") == "float" or plan.get("bit_route") or plan.get("bit_sites_um")):
                raise ValueError(f"{dst}: need a direct bus launch and fixed output stations")
            points = [_point(plan["from_um"], t["outline_um"]), *sites,
                      _point(plan["regs_um"][0], t["outline_um"])]
            if any(math.dist(a, b) == 0 or abs(a[0]-b[0]) + abs(a[1]-b[1]) > 405
                   for a, b in zip(points, points[1:])):
                raise ValueError(f"{dst}: invalid pass-through hop")
        code = _masked_rtl(text)
        name = "u_fwd_pad_" + dst
        net = "fwd_pad_" + dst + "_q"
        if not verify and re.search(rf"\b(?:{name}|{net})\b", code):
            raise ValueError(f"{dst}: duplicate pass-through copy")
        pad = (f"ot_dp_dly #(.W({width + 1}), .D({depth})) u_lpad_{src} (.clk(clk), "
               f".d({{{src}_eb, {src}_b}}), .q({{{src}_eq, {src}_q}}));")
        if code.count(pad) != 1:
            raise ValueError(f"{src}: unsupported packed connection")
        station = (f"ot_dp_st #(.W({width})) u_ist_{dst}_0 (.clk(clk), .rst_n(rst_n), "
                   f".d({src}_q[{width-1}:0]), .ea(rst_n), .q({dst}_is0_q), .eq({dst}_is0_eq));")
        for inst in ("u_lpad_" + src, "u_ist_" + dst + "_0"):
            if len(re.findall(rf"\b{inst}\s*\(", code)) != 1:
                raise ValueError(f"{dst}: missing or duplicate {inst}")
        replacement = (f"    wire [{width-1}:0] {net};\n"
                       "    (* keep_hierarchy, keep *)\n"
                       f"    ot_dp_dly #(.W({width}), .D({depth})) {name} "
                       f"(.clk(clk), .d({src}_b), .q({net}));\n    "
                       + station.replace(f".d({src}_q[{width-1}:0])", f".d({net})"))
        if verify:
            if (code.count(replacement) != 1 or len(re.findall(rf"\b{name}\b", code)) != 1
                    or len(re.findall(rf"\b{net}\b", code)) != 3):
                raise ValueError(f"{dst}: stale pass-through source or extra readers")
        else:
            hit = _one(list(re.finditer(r"(?m)^    " + re.escape(station), code)), dst + " direct output")
            text = text[:hit.start()] + replacement + text[hit.end():]
        tcl.extend(_places(name, sites, width))
        receipts[dst] = dict(input=src, instance=name, width=width, depth=depth, regs_um=spec["regs_um"],
                             added_flops=depth * width, physical_realization_proven=False)
    return text, tcl, receipts
