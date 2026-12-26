#!/usr/bin/env python3
"""START-REG-1: plan rows and check of the falling-edge START register in front of a landing ring (u_cland_ws_<bus>).

    start_reg_rows.py rows  PLAN.json OUT.json RTL_OR_NETLIST...    rows {type: start_reg_buses} read from built blocks
    start_reg_rows.py check PLAN.json TYPE=RTL_OR_NETLIST...        plan entry against built blocks; exit 1 on a difference

The type is the top module without its dp_ prefix (rows) or named (check).  A block has the register or it has not: the plan row must
say the same, because the strap K of the die is one too low or too high otherwise and the ring raises no fault.
"""
import gzip
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import clock_landings as CL


def text(p):
    b = Path(p).read_bytes()
    return (gzip.decompress(b) if str(p).endswith(".gz") else b).decode(errors="replace")


def rows(plan, files):
    out = {}
    for f in files:
        t = text(f)
        tn = next((m for m in re.findall(r"^\s*module\s+\\?dp_(\w+)", t, re.M) if m in plan["partition_types"]), None)
        if tn is None:
            raise SystemExit(f"{f}: no module dp_<type> of a type in this plan")
        if tn in out:
            raise SystemExit(f"{f}: second file for {tn}")
        have = set(CL.START_REG_INST.findall(t))
        cfg = (plan["partition_types"][tn].get("clock") or {}).get("landing_ring_wreg") or {}
        order = [b for b in cfg.get("buses", []) if b in have]
        if len(order) != len(have):
            raise SystemExit(f"{tn}: registers without a landing_ring_wreg.buses entry: {sorted(have - set(order))}")
        out[tn] = dict(start_reg_buses=order, plan_buses_without_register=[b for b in cfg.get("buses", []) if b not in have],
                       source=str(f), source_sha256=hashlib.sha256(Path(f).read_bytes()).hexdigest())
    return out


def main(a):
    if len(a) < 3 or a[0] not in ("rows", "check"):
        print(__doc__)
        return 2
    raw = Path(a[1]).read_bytes()
    plan = json.loads(raw)
    if a[0] == "rows":
        r = rows(plan, a[3:])
        Path(a[2]).write_text(json.dumps(dict(plan_sha256=hashlib.sha256(raw).hexdigest(), types=r), indent=1) + "\n")
        for k, v in sorted(r.items()):
            print(k, len(v["start_reg_buses"]), "without register:", v["plan_buses_without_register"])
        return 0
    bad = 0
    for x in a[2:]:
        tn, f = x.split("=", 1)
        e = CL.start_reg_mismatch(plan, tn, text(f))
        print("START_REG", tn, "FAIL" if e else "PASS")
        for s in e:
            print("  " + s)
        bad += bool(e)
    return int(bad > 0)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
