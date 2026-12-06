"""Insert real parent-side seam cells after die_sta has enumerated connectivity.

Input JSON is keyed by destination instance/port. For data use {"stages": N}
for the bus, or {"bits": {"0": N, ...}}; missing bit indices get no delay.
For a forwarded-clock polarity trial use {"invert_clock": true}.
"""
import argparse
import collections
import json
import re
from pathlib import Path

IDENT = r"[a-zA-Z_][a-zA-Z0-9_$]*"
INSTANCE = re.compile(r"^\s*(" + IDENT + r")\s+(" + IDENT + r")\s*\(\s*\n(.*?)^\s*\);", re.M | re.S)
WIRE = re.compile(r"^\s*(?:wire|input)\s+(?:\[(\d+)\s*:\s*(\d+)\]\s*)?(" + IDENT + r")\s*;", re.M)


def apply(top, specs, delay_cell):
    if not re.fullmatch(r"(?:HB[1-4]xp67|BUFx[2345])_ASAP7_75t_R", delay_cell):
        raise ValueError("expected a noninverting ASAP7 hold buffer")
    if len(re.findall(r"\bendmodule\b", top)) != 1 or "qcseco_" in top:
        raise ValueError("expected a single pristine parent module")
    wires = {name: (int(hi), int(lo)) if hi else None for hi, lo, name in WIRE.findall(top)}
    declarations = []
    logic = []
    counts = collections.Counter()
    applied = set()
    by_inst = collections.defaultdict(dict)
    for path, spec in specs.items():
        inst, port = path.split("/")
        by_inst[inst][port] = spec

    def instance(match):
        inst = match[2]
        if inst not in by_inst:
            return match[0]
        body = match[0]
        for port, spec in by_inst[inst].items():
            conn = re.compile(r"(\." + re.escape(port) + r"\(\s*)(" + IDENT + r")(\s*\))")
            pins = list(conn.finditer(body))
            if len(pins) != 1:
                raise ValueError(f"{inst}/{port} needs one simple wire connection")
            pin = pins[0]
            src = pin[2]
            extent = wires[src]
            if extent and extent[1] != 0:
                raise ValueError(f"expected zero-based descending bus at {src}")
            width = 1 if extent is None else extent[0] + 1
            prefix = f"qcseco_{inst}__{port}"
            if set(spec) == {"invert_clock"} and spec["invert_clock"] is True:
                if width != 1 or not port.startswith("fclk_in_"):
                    raise ValueError(f"invalid forwarded clock {inst}/{port}")
                stages = [1]
                master = "INVx4_ASAP7_75t_R"
            elif set(spec) == {"stages"}:
                stages = [spec["stages"]] * width
                master = delay_cell
            elif set(spec) == {"bits"}:
                stages = [0] * width
                for i, value in spec["bits"].items():
                    if not str(i).isdigit() or int(i) >= width:
                        raise ValueError(f"out-of-range bit {inst}/{port}[{i}]")
                    stages[int(i)] = value
                master = delay_cell
            else:
                raise ValueError(f"invalid spec {inst}/{port}")
            if any(type(n) is not int or n < 0 for n in stages):
                raise ValueError(f"invalid chain length {inst}/{port}")
            declarations.append(f"  wire " + (f"[{width-1}:0] " if extent else "") + f"{prefix};")
            receiver_bits = []
            for bit, n in enumerate(stages):
                suffix = f"[{bit}]" if extent else ""
                prev = src + suffix
                end = prefix + suffix
                receiver_bits.append(end if n else prev)
                for step in range(n):
                    stem = f"{prefix}_{bit}_{step}"
                    nxt = end if step == n - 1 else stem + "_n"
                    if nxt != end:
                        declarations.append(f"  wire {nxt};")
                    logic.append(f"  {master} {stem} (.A({prev}), .Y({nxt}));")
                    prev = nxt
                counts[master] += n
            if all(stages):
                actual = prefix
            elif width == 1:
                actual = receiver_bits[0]
            else:
                actual = "{" + ", ".join(reversed(receiver_bits)) + "}"
            body = body[:pin.start(2)] + actual + body[pin.end(2):]
            applied.add(f"{inst}/{port}")
        return body

    out = INSTANCE.sub(instance, top)
    missing = set(specs) - applied
    if missing:
        raise ValueError(f"missing destinations {sorted(missing)}")
    offset = out.index(";") + 1
    out = out[:offset] + "\n" + "\n".join(declarations) + "\n" + out[offset:]
    return out.replace("endmodule", "\n".join(logic) + "\nendmodule"), dict(counts)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("top", "specs", "out"):
        p.add_argument(name, type=Path)
    p.add_argument("--delay-cell", default="HB4xp67_ASAP7_75t_R")
    args = p.parse_args()
    updated, receipt = apply(args.top.read_text(), json.loads(args.specs.read_text()), args.delay_cell)
    with args.out.open("x") as f:
        f.write(updated)
    print(json.dumps(receipt, sort_keys=True))
