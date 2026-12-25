#!/usr/bin/env python3
"""S81-LEAFBCAST 11-30 (FABLE-RC-S81-1130 problem 2, leaf / kv_leaf one-flop broadcasts): guarded plan ops for the
non-reset-tree parts of the class, on every S81 leaf and kv_leaf partition type not listed with --skip.

  reset_relay_full true    the reset relay tree's ot_dp_rrelay_nl (posedge state, negedge q: a T/2 hop budget minus the tap
                           skew; t52 u_rrl_204 -> u_rrl_210 -335 ps) becomes one posedge flop in the kit copy.  Same edge,
                           0 cycles (test_reset_relay_full_equiv.py); routed FF hold repair covers the tap skew.
  OT_S81SL_VP_XSWPRE       per-type verilog_define (RTL: s81_vp_xswpre_overlay.py on the die tree's ot_s81sl_vp.sv): the vp
                           row swap moves in front of the SRAM output register stage (x_qd and q1r), 0 cycles.
  --geom DIR               also the reset-tree-external legs: reset_leg_plan.py (relay_depth + relay_split + relay_sites;
                           lpad_leafdn_i0 q[0]/q[594] and the vp reset relay) per type with DIR/<type>.geom and
                           DIR/<type>.bound.sv (newest placed kit of the type).  Declared reset-release cycles only.

  python3 -I rows_s81_leafbcast.py PLAN OPS.json [--only relay|xswpre] [--skip T1,T2]
  python3 -I rows_s81_leafbcast.py PLAN OPS.json --geom DIR --rowplan OUT_PLAN [--report OUT.json]  (row_gate merge:PLAN:OUT_PLAN)
OPS.json: plan_ops.v1 for apply_ops.py; every list replace carries the old value (stale = refused by row_gate).
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import apply_ops  # noqa: E402

LEAF = re.compile(r"^ot_s81sl_(?:kv_)?leaf__t\d+")
DEFINE = "OT_S81SL_VP_XSWPRE"


def ops_for(plan, only=None, skip=()):
    ops, types = [], []
    for name, t in sorted(plan["partition_types"].items()):
        if not LEAF.match(name) or name in skip:
            continue
        n = len(ops)
        base = f"/partition_types/{name}"
        if only != "xswpre" and not t.get("reset_relay_full"):
            ops.append({"op": "add", "path": f"{base}/reset_relay_full", "value": True})
        if only != "relay":
            old = t.get("verilog_defines")
            if old is None:
                ops.append({"op": "add", "path": f"{base}/verilog_defines", "value": [DEFINE]})
            elif DEFINE not in old:
                ops.append({"op": "replace", "path": f"{base}/verilog_defines", "old": old, "value": old + [DEFINE]})
        if len(ops) > n:
            types.append(name)
    return ops, types


def reset_rows(plan_path, geom, types, out_plan):
    """chain reset_leg_plan.py over the types that have a geometry dump -> {type: summary line}; out_plan written"""
    here = Path(__file__).resolve().parent
    cur = Path(out_plan)
    rep = {}
    with tempfile.TemporaryDirectory() as td:
        base = json.loads(cur.read_text())["partition_types"]
        for name in types:
            if any(x.get("inst") == "lpad_leafdn_i0" for x in base[name].get("relay_depth") or []) or base[name].get("relay_split"):
                rep[name] = {"status": "HAS_ROWS"}          # already carries the reset-leg form: never stacked twice
                continue
            g, b = Path(geom) / f"{name}.geom", Path(geom) / f"{name}.bound.sv"
            if not (g.is_file() and b.is_file()):
                rep[name] = {"status": "NO_GEOM"}
                continue
            nxt = Path(td) / "next.json"
            r = subprocess.run([sys.executable, "-I", str(here / "reset_leg_plan.py"), str(cur), name, str(b), str(g),
                                str(nxt), str(Path(td) / "rep.json")], capture_output=True, text=True)
            if r.returncode or not nxt.is_file():
                rep[name] = {"status": "FAIL", "log": (r.stdout + r.stderr)[-600:]}
                continue
            rep[name] = {"status": "OK", "log": r.stdout.strip().split("\n")[-1]}
            shutil.move(str(nxt), str(cur))
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plan")
    ap.add_argument("out")
    ap.add_argument("--only", choices=("relay", "xswpre"))
    ap.add_argument("--skip", default="")
    ap.add_argument("--geom")
    ap.add_argument("--rowplan")
    ap.add_argument("--report")
    a = ap.parse_args(argv)
    with open(a.plan) as f:
        plan = json.load(f)
    ops, types = ops_for(plan, a.only, set(filter(None, a.skip.split(","))))
    with open(a.out, "w") as f:
        json.dump({"schema": "plan_ops.v1", "lane": "S81-LEAFBCAST", "types": types, "ops": ops}, f, indent=1)
        f.write("\n")
    print(f"S81-LEAFBCAST ops {len(ops)} types {len(types)}")
    if a.rowplan:
        res = apply_ops.apply(plan, ops)
        if res[3]:
            raise SystemExit(f"S81-LEAFBCAST stale ops {res[3][:3]}")
        Path(a.rowplan).write_text(json.dumps(plan, indent=1) + "\n")
        if a.geom:
            rep = reset_rows(a.rowplan, a.geom, [t for t in sorted(plan["partition_types"]) if LEAF.match(t)
                                                 and t not in set(filter(None, a.skip.split(",")))], a.rowplan)
            c = {}
            for v in rep.values():
                c[v["status"]] = c.get(v["status"], 0) + 1
            print("S81-LEAFBCAST reset rows", c)
            if a.report:
                Path(a.report).write_text(json.dumps(rep, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
