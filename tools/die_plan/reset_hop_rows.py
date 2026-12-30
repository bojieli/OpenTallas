#!/usr/bin/env python3
"""RESET-HOP-ROWS: the plan change that goes with reset_hop_build.tcl for S81 leaf / kv_leaf types.

  reset_hop_rows.py PLAN OUT_PLAN --types T1,T2,... [--depth TYPE:INST:PORT:BIT:D ...]

For each named type: drop relay_split (rows naming copies of an older netlist; a stale one stops the build) and the __rs
relay_sites of those copies; reset_hop_build makes the copies on the netlist it finds (only in a kit with OT_RST_HOP_BUILD=1).  --depth adds (or raises) a relay_depth
sink row where the reset source is short of pipeline depth (reset_hop_build names it).  Every other plan byte is kept."""
import argparse
import json
import sys
from pathlib import Path

LEAF = ("ot_s81sl_leaf", "ot_s81sl_kv_leaf")


def apply(plan, types, depth=()):
    out = {}
    for tn in types:
        if tn.split("__")[0] not in LEAF:
            raise ValueError(f"{tn}: not an S81 leaf / kv_leaf type")
        t = plan["partition_types"][tn]
        rows = t.pop("relay_split", None) or []
        sites = t.get("relay_sites")
        drop = [k for k in sites or {} if "__rs" in k]
        for k in drop:
            del sites[k]
        out[tn] = dict(split_rows=len(rows), rs_sites=len(drop), depth=[])
    for spec in depth:
        tn, inst, port, bit, d = spec.split(":")
        if tn not in out:
            raise ValueError(f"--depth {spec}: {tn} is not in --types")
        t = plan["partition_types"][tn]
        rows = t.setdefault("relay_depth", [])
        row = next((r for r in rows if r["inst"] == inst and r["port"] == port), None)
        if row is None:
            row = dict(inst=inst, port=port, side="sink", D=0, lockup=True, note="RESET-HOP-ROWS: reset source short of pipeline depth")
            if bit != "-":
                row["bits"] = [int(bit), int(bit)]
            rows.append(row)
        row["D"] = max(row["D"], int(d))
        out[tn]["depth"].append(dict(inst=inst, port=port, D=row["D"]))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("out_plan")
    ap.add_argument("--types", required=True)
    ap.add_argument("--depth", action="append", default=[])
    a = ap.parse_args(argv)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import reset_leg_plan as P
    rb = Path(a.plan).read_bytes()
    raw = json.loads(rb)
    rep = apply(raw, [t for t in a.types.split(",") if t], a.depth)
    Path(a.out_plan).write_text(P.dumper(rb, raw)(raw))
    print(json.dumps(rep, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
