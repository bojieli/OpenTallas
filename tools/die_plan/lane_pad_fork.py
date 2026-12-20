"""Duplicate a priced, resetless packed input pad's tail for remote macro inputs.

This is a kit transform after station planning. The existing path (including epoch)
keeps every stage. Each copied data bit takes the same head and exactly as many
tail stages as before. No new clock, reset, control or delay-count logic.
"""
from hashlib import sha256
import json
import math
from pathlib import Path
import re

from kit_assembly import _masked_rtl

KEY = "lane_pad_fork"
ID = r"[A-Za-z_]\w*"


def require(condition, message):
    if not condition:
        raise ValueError(f"{KEY}: {message}")


def select(hi, lo):
    return f"[{hi}:{lo}]" if hi != lo else f"[{lo}]"


def transform(text, row):
    """Recognize only canonical bind pads and direct, explicit .d slices."""
    code = _masked_rtl(text)
    require(len(re.findall(r"\bmodule\b", code)) == 1, "expected one module")
    tail, name = row["tail"], row["name"]
    require(type(tail) is int and tail >= 2 and re.fullmatch(ID, name), "bad fork name or depth")
    inst = "u_lpad_" + name
    wire = name + "_fork_q"
    # Slice order is MSB first. Each (bus, bit) has just one destination in the copy.
    mapping, pads, pieces, edits = {}, {}, [], []
    width = 0
    for bus, hi, lo in reversed(row["slices"]):
        require(re.fullmatch(ID, bus) and type(lo) is type(hi) is int and 0 <= lo <= hi, "bad slice")
        if bus not in pads:
            old = "u_lpad_" + bus
            pattern = (rf"\bot_dp_dly\s*#\(\.W\((\d+)\),\s*\.D\((\d+)\)\)\s+{old}\s*"
                       rf"\(\.clk\(clk\),\s*\.d\(\{{{bus}_eb,\s*{bus}_b\}}\),\s*"
                       rf"\.q\(\{{{bus}_eq,\s*{bus}_q\}}\)\);")
            hits = list(re.finditer(pattern, code))
            require(len(hits) == 1, f"expected one packed pad {bus}")
            m = hits[0]
            w, depth = map(int, m.groups())
            h = depth - tail
            require(h >= 2, f"{bus} needs at least two shared stages")
            pads[bus] = (w, depth)
            edits.append((m.start(), m.end(),
                          f"wire [{w-1}:0] {bus}_fork_head;\n"
                          f"    ot_dp_dly #(.W({w}),.D({h})) {old}_head (.clk(clk),.d({{{bus}_eb,{bus}_b}}),.q({bus}_fork_head));\n"
                          f"    ot_dp_dly_keep #(.W({w}),.D({tail})) {old}_main (.clk(clk),.d({bus}_fork_head),.q({{{bus}_eq,{bus}_q}}));"))
        require(hi < pads[bus][0]-1, f"{bus} slice reaches epoch or outside data")
        pieces.append(bus + "_fork_head" + select(hi, lo))
        for bit in range(lo, hi+1):
            require((bus, bit) not in mapping, f"{bus} overlapping slices")
            mapping[bus, bit] = width
            width += 1
    require(width > 0 and row["sinks"], "empty fork")
    new_names = [inst, wire]
    for bus in pads:
        new_names.extend([bus+"_fork_head", "u_lpad_"+bus+"_head", "u_lpad_"+bus+"_main"])
    require(len(set(new_names)) == len(new_names), "name collision")
    for ident in new_names:
        require(not re.search(rf"\b{ident}\b", code), f"name in use: {ident}")
    at = max(end for _, end, _ in edits)
    # Insert after the pad's trailing source comment.
    at = code.index("\n", at) + 1
    edits.append((at, at, f"    wire [{width-1}:0] {wire};\n"
                  f"    ot_dp_dly_keep #(.W({width}),.D({tail})) {inst} (.clk(clk),"
                  f".d({{{','.join(reversed(pieces))}}}),.q({wire}));\n"))
    used = set()
    require(len(set(row["sinks"])) == len(row["sinks"]), "duplicate sink")
    for sink in row["sinks"]:
        require(re.fullmatch(ID, sink), "bad sink identifier")
        hits = list(re.finditer(rf"\b{ID}\s+{sink}\s*\(([^;]*)\);", code))
        require(len(hits) == 1, f"ambiguous or missing sink {sink}")
        ports = list(re.finditer(r"\.d\s*\(([^()]*)\)", hits[0][1]))
        require(len(ports) == 1, f"expected one flat .d on {sink}")
        port = ports[0]
        pos = hits[0].start(1) + port.start(1)
        count = 0
        for bus in pads:
            for m in re.finditer(rf"\b{bus}_q\b(?:\[(\d+)(?::(\d+))?\])?", port[1]):
                require(m[1] is not None, f"{sink} requires explicit slices")
                hi, lo = int(m[1]), int(m[2] or m[1])
                require(0 <= lo <= hi < pads[bus][0]-1, f"invalid selection on {sink}")
                ids = [mapping.get((bus, b)) for b in range(lo, hi+1)]
                require(None not in ids and ids == list(range(ids[0], ids[0]+len(ids))),
                        f"{sink} selection missing or reordered")
                used.update(ids)
                count += 1
                edits.append((pos+m.start(), pos+m.end(), wire + select(ids[-1], ids[0])))
        require(count, f"no pad slices on {sink}")
    require(len(used) == width, "unused copy bits")
    limit = len(text)
    for a, b, value in sorted(edits, reverse=True):
        require(b <= limit, "overlapping replacements")
        text = text[:a] + value + text[b:]
        limit = a
    return text, pads, width


def station_text(text, row, pads, width):
    """Keep original seats, accounting for the two new final-stage q aliases."""
    lines = text.splitlines(keepends=True)
    tail = row["tail"]
    inst = "u_lpad_" + row["name"]
    require(inst + "." not in text and inst + "/" not in text, "existing fork sites")
    for bus, (_, depth) in pads.items():
        old = "u_lpad_" + bus
        seen = set()
        for j, line in enumerate(lines):
            if not re.search(rf"\b{old}\b", line):
                continue
            fields = line.split()
            require(len(fields) == 7 and fields[0] == "is_place_alt", f"unsupported station {bus}")
            match = re.search(r"r\\\[(\d+)\\\]", fields[1])
            require(match, f"missing rank {bus}")
            rank = int(match[1])
            require(rank < depth and rank not in seen, f"unexpected rank {bus}")
            seen.add(rank)
            head = rank < depth-tail
            n = old + ("_head" if head else "_main")
            k = rank if head else rank-(depth-tail)
            pat = rf"{{*{n}[./]r\[{k}\]\[*}}"
            alias = rf"{{*{n}[./]q\[*}}" if rank in (depth-tail-1, depth-1) else pat
            lines[j] = f"is_place_alt {pat} {alias} {{*{n}[./]*}} " + " ".join(fields[-3:]) + "\n"
        require(len(seen) == depth, f"incomplete stations {bus}")
    seats = row["sites"]
    expected = {f"{inst}.{reg}[{bit}]" for bit in range(width)
                for reg in [*(f"r[{k}]" for k in range(tail-1)), "q"]}
    require(set(seats) == expected, "missing or extra sites")
    require(all(len(xy) == 2 and all(type(v) in (int, float) and math.isfinite(v) and v >= 0
                                     for v in xy) for xy in seats.values()), "invalid coordinate")
    calls = [i for i, line in enumerate(lines) if line.startswith("rs_place_all [dict create ")]
    require(len(calls) == 1 and lines[calls[0]].rstrip().endswith("]"), "expected relay site placement")
    i = calls[0]
    lines[i] = lines[i].rstrip()[:-1] + "".join(f" {{{n}}} {{{x:.3f} {y:.3f}}}"
                                                 for n, (x, y) in sorted(seats.items())) + "]\n"
    return "".join(lines)


def apply(kit, t):
    if KEY not in t:
        return
    kd = Path(kit)
    rtl = kd / "rtl"
    require(not t.get("realize_internal_stations"), "cannot rewrite an exported exact station sidecar")
    row = t[KEY]
    matches = [f for f in rtl.glob("*_bound.sv") if sha256(f.read_bytes()).hexdigest() == row["bound_sha256"]]
    require(len(matches) == 1, "missing or stale bound source")
    source = matches[0]
    cells = rtl / "bind_cells.sv"
    require(cells.exists() and re.search(r"\bmodule\s+ot_dp_dly_keep\b", _masked_rtl(cells.read_text())),
            "requires ot_dp_dly_keep in bind_cells.sv")
    target = kd / "istations.tcl"
    out, pads, width = transform(source.read_text(), row)
    tcl = station_text(target.read_text(), row, pads, width)
    source.write_text(out)
    target.write_text(tcl)
    receipt = dict(file=source.name, before=row["bound_sha256"], after=sha256(source.read_bytes()).hexdigest(),
                   sinks=row["sinks"], slices=row["slices"], pads=pads, added_cycles=0,
                   copied_bits=width, added_flops=width * row["tail"], tail=row["tail"])
    (kd / "lane_pad_fork.json").write_text(json.dumps(receipt, indent=2) + "\n")
