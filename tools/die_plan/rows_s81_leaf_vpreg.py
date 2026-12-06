#!/usr/bin/env python3
"""LEAF-REG 12-06: plan row for the S81 leaf VP select / decode timing class (registered, replicated n_pre selects), 0 cycles.

Adds the per-type verilog_defines OT_S81SL_VP_SELREP (S81-VP-SELREP: 8 nm_r copies -> n_pre, RTL s81_vp_selrep_overlay.py) and
OT_S81SL_VP_NRREP (S81-VP-NRREP: 8 registered NORMR select copies -> n_pre, RTL s81_vp_nrrep_overlay.py) to S81 leaf types.
Both are cycle-exact (lockstep benches), so no latency row, no parent change, no calendar change: the leaf cycle contract is unchanged.
The die source tree of the plan must carry BOTH overlays on ot_s81sl_vp.sv (check with --tree: refused when a tag is missing; a
define without its overlay is silently a no-op in RTL).  Types without OT_S81SL_VP_SRAMREG are refused (the n_pre copies need SR).
kv_leaf types (no vp n_pre store path measured) are left out unless named by --types.

--npx also adds OT_S81SL_VP_NPX (S81-VP-NPX): one more register stage on the vp NORM seam outputs, +1 cycle (latency advisory, owner 12-06).
--spr also adds OT_S81SL_VP_SPR (S81-VPW-SPR, registered write-data selects; the 12-03 die tree does NOT carry this overlay).

  python3 -I rows_s81_leaf_vpreg.py PLAN OPS.json [--types RE] [--tree ROOT] [--spr] [--npx] [--rowplan OUT_PLAN]
  row-script form: script:<tree>/tools/die_plan/rows_s81_leaf_vpreg.py::row {in} {out} {report} --types <re> [--tree ROOT]
OPS.json: plan_ops.v1 for apply_ops.py; every list replace carries the old value (stale = refused by row_gate)."""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if not (HERE / "apply_ops.py").exists():      # run as a row script from outside the tree: the launch tree tools
    HERE = Path.cwd() / "tools/die_plan"
sys.path.insert(0, str(HERE))

LEAF = re.compile(r"^ot_s81sl_leaf__t\d+")
DEFINES = ["OT_S81SL_VP_SELREP", "OT_S81SL_VP_NRREP"]
NEED = "OT_S81SL_VP_SRAMREG"
SPR = "OT_S81SL_VP_SPR"                     # --spr: the write-port select class (hi_sw / sa_q -> wdo_q; old-plan t14 -407, t45 -467), s81_vpw_spr_overlay.py, 0 cycles
NPX = "OT_S81SL_VP_NPX"                     # --npx: +1 register stage on n_go / n_pre / m_* (s81_vp_npx_overlay.py), +1 CYCLE on the vp NORM seam
TAGS = {"OT_S81SL_VP_SELREP": "S81-VP-SELREP", "OT_S81SL_VP_NRREP": "S81-VP-NRREP", SPR: "S81-VPW-SPR", NPX: "S81-VP-NPX"}
REL = "rtl/dsrom_sys/s81_dv/slice/ot_s81sl_vp.sv"


def tree_check(root, defines=DEFINES):
    """-> list of problems: a define whose overlay tag (and `ifdef) is not in the tree's vp source"""
    p = Path(root) / REL
    if not p.exists():
        return [f"{p} missing"]
    s = p.read_text()
    return [f"{d}: overlay tag {t} / `ifdef {d} not in {p}" for d, t in TAGS.items() if d in defines and (t not in s or ("`ifdef " + d) not in s)]


def ops_for(plan, types_re=None, defines=DEFINES):
    ops, types, refused = [], [], []
    for name, t in sorted(plan["partition_types"].items()):
        if not LEAF.match(name) and not (types_re and re.search(types_re, name) and name.startswith("ot_s81sl_")):
            continue
        if types_re and not re.search(types_re, name):
            continue
        old = t.get("verilog_defines")
        if NEED not in (old or []):
            refused.append(f"{name}: no {NEED} (SELREP / NRREP n_pre copies need SR)")
            continue
        add = [d for d in defines if d not in old]
        if add:
            ops.append({"op": "replace", "path": f"/partition_types/{name}/verilog_defines", "old": old, "value": old + add})
            types.append(name)
    return ops, types, refused


def build(plan, types_re=None, tree=None, spr=False, npx=False):
    defines = DEFINES + ([SPR] if spr else []) + ([NPX] if npx else [])
    bad = tree_check(tree, defines) if tree else []
    ops, types, refused = ops_for(plan, types_re, defines)
    if bad or refused:
        raise ValueError("; ".join(bad + refused))
    if types_re and not types and not any(re.search(types_re, n) for n in plan["partition_types"]):
        raise ValueError("no type matches %r" % types_re)
    return {"schema": "plan_ops.v1", "lane": "LEAF-REG", "types": types, "ops": ops}


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    row = bool(argv) and argv[0] == "row"
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    if row:
        ap.add_argument("cmd"); ap.add_argument("plan"); ap.add_argument("out"); ap.add_argument("report")
    else:
        ap.add_argument("plan"); ap.add_argument("out"); ap.add_argument("--rowplan")
    ap.add_argument("--types"); ap.add_argument("--tree"); ap.add_argument("--spr", action="store_true"); ap.add_argument("--npx", action="store_true")
    a = ap.parse_args(argv)
    import apply_ops
    plan = json.load(open(a.plan))
    tree = a.tree
    if row and not tree and (Path.cwd() / REL).exists():
        # LEAF-REG 12-06 (kit A t53: the gate bound the shared tree, whose vp has no SPR / NRREP overlay, so the defines changed nothing in the
        # bound netlist): a row script runs with cwd = the tree the gate binds, so that tree is checked even when --tree is not given
        tree = str(Path.cwd())
    try:
        doc = build(plan, a.types, tree, a.spr, a.npx)
    except ValueError as e:
        print("LEAF_VPREG REFUSED", str(e)[:1500])
        if row:
            Path(a.report).write_text(json.dumps(dict(result="REFUSED", why=str(e)), indent=1) + "\n")
        return 2
    print(f"LEAF_VPREG ops {len(doc['ops'])} types {len(doc['types'])}")
    if row or a.rowplan:
        res = apply_ops.apply(plan, doc["ops"])
        if res[3]:
            raise SystemExit(f"LEAF_VPREG stale ops {res[3][:3]}")
    if row:
        Path(a.out).write_text(json.dumps(plan, separators=(",", ":")))
        Path(a.report).write_text(json.dumps(dict(doc, tree_checked=tree), indent=1) + "\n")
        return 0
    Path(a.out).write_text(json.dumps(doc, indent=1) + "\n")
    if a.rowplan:
        Path(a.rowplan).write_text(json.dumps(plan, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
