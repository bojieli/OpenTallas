#!/usr/bin/env python3
"""ID-strap tie values of a die plan -> the strap_tie.py `--values` file ({type: {instance: {port: "W'bBITS"}}}).

The per-instance ID straps of a die plan live in partitions[].id_straps ({port: nonnegative int}); the width of each port is
declared by partition_types[type].id_straps ([{name, width}]) or, for the shared physical ports, parent_id_straps.PHYSICAL_ID_WIDTHS
(strap_rst_ph, strap_row0, strap_ten, ...).  Integers become Verilog sized binary constants (lossless: the value must fit the
width, a port without a known width is refused).  Count straps (strap_ca_*) are NOT in the plan: they come from the count-aligned
bind after the START solve (count_align_bind.strap_ties) and are merged with --count-values FILE (same JSON shape, already sized).

    id_strap_values.py PLAN.json --out values.json [--count-values counts.json]
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from parent_id_straps import PHYSICAL_ID_WIDTHS  # noqa: E402


class ValuesError(ValueError):
    pass


def sized(width, value, where):
    if type(value) is not int or value < 0:
        raise ValuesError(f"{where}: ID strap value {value!r} is not a nonnegative integer")
    if value >> width:
        raise ValuesError(f"{where}: value {value} does not fit {width} bits")
    return f"{width}'b{value:0{width}b}"


def widths_of(plan):
    out = {}
    types = plan.get("partition_types") or {}
    items = types.items() if isinstance(types, dict) else ((t["name"], t) for t in types)
    for name, t in items:
        out[name] = {s["name"]: int(s["width"]) for s in t.get("id_straps", []) or []}
    return out


def export(plan, count_values=None):
    widths = widths_of(plan)
    res = {}
    for p in plan["partitions"]:
        ids = p.get("id_straps") or {}
        if not ids:
            continue
        for port, value in ids.items():
            w = widths.get(p["type"], {}).get(port, PHYSICAL_ID_WIDTHS.get(port))
            if w is None:
                raise ValuesError(f"{p['name']}.{port}: no declared width (partition type {p['type']})")
            res.setdefault(p["type"], {}).setdefault(p["name"], {})[port] = sized(w, value, f"{p['name']}.{port}")
    for t, insts in (count_values or {}).items():
        for inst, ports in insts.items():
            dst = res.setdefault(t, {}).setdefault(inst, {})
            for port, v in ports.items():
                if port in dst and dst[port] != v:
                    raise ValuesError(f"{inst}.{port}: ID value {dst[port]} and count value {v} disagree")
                dst[port] = v
    return res


def summary(values):
    return dict(types=len(values), instances=sum(len(v) for v in values.values()),
                bits=sum(int(x.split("'")[0]) for v in values.values() for i in v.values() for x in i.values()))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("--out", required=True)
    ap.add_argument("--count-values")
    a = ap.parse_args(argv)
    plan = json.loads(Path(a.plan).read_text())
    cv = json.loads(Path(a.count_values).read_text()) if a.count_values else None
    v = export(plan, cv)
    Path(a.out).write_text(json.dumps(v, indent=1, sort_keys=True) + "\n")
    print("ID_STRAP_VALUES", json.dumps(summary(v)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
