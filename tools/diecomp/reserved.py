"""Die-clock site reservation pass: partition_types[].clock.reserved_sites_um derived AFTER the die clock is built.

Inputs
  die file   clock.reserved_sites = {types:{type:{layers, stack_layers|null}}}: which types reserve, in which form
  lock       diecomp.lock.die_clock.v0: the die clock tree (die_trial / die_clock output) by path + sha256
Generator    tools/die_plan/clksite_reserve.py, run unchanged (--tree --native-origins).
The row ORDER is not semantic (one blockage per row), so the list is kept in canonical (sorted) order."""
import contextlib
import io
import json
import os
import sys
import tempfile
from pathlib import Path

LOCK_SCHEMA = "diecomp.lock.die_clock.v0"


def key(row):
    return json.dumps(row, sort_keys=True)


def derive(plan, cfg, lock, plan_root=None):
    """-> {type: [rows]} from the locked tree"""
    import clksite_reserve as CR
    import views as V
    if lock.get("schema") != LOCK_SCHEMA:
        raise ValueError(f"die-clock lock schema {lock.get('schema')!r}")
    tree = Path(lock["tree"]["locator"])
    if V.sha(tree) != lock["tree"]["sha256"]:
        raise ValueError(f"die clock tree {tree} differs from the lock: re-lock after the clock build")
    forms = {}
    for tn, f in cfg["types"].items():
        forms.setdefault((f["layers"], f.get("stack_layers")), []).append(tn)
    out = {}
    saved = os.environ.get("OT_PLAN_ROOT")
    if plan_root and not saved:
        os.environ["OT_PLAN_ROOT"] = str(Path(plan_root).parent)
    try:
        with tempfile.TemporaryDirectory(prefix="diecomp_rs_") as d:
            src = Path(d) / "plan.json"
            src.write_text(json.dumps({k: v for k, v in plan.items() if k != "latency"} | {"latency": {"lanes": {}}}))
            for k, ((layers, stack), types) in enumerate(sorted(forms.items(), key=str)):
                res = Path(d) / f"rows{k}.json"
                argv = [str(src), str(res), "--tree", str(tree), "--types", ",".join(sorted(types)), "--native-origins",
                        "--layers", layers] + (["--stack-layers", stack] if stack else [])
                with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                    rc = CR.main(argv)
                if rc:
                    raise ValueError(f"clksite_reserve rc {rc}")
                for tn, row in json.loads(res.read_text())["rows"].items():
                    out[tn] = row.get("clock.reserved_sites_um", [])
    finally:
        if plan_root and not saved:
            os.environ.pop("OT_PLAN_ROOT", None)
    return out


def apply(plan, derived, cfg, keep=None, drop=None):
    """final list = derived - drop + keep (both seed state)"""
    for tn in cfg["types"]:
        gone = {key(r) for r in (drop or {}).get(tn, [])}
        rows = [r for r in derived.get(tn, []) if key(r) not in gone] + list((keep or {}).get(tn, []))
        plan["partition_types"][tn]["clock"]["reserved_sites_um"] = sorted(rows, key=key)


def split(stored, derived):
    """-> (keep = stored rows the generator does not emit, drop = emitted rows the plan lacks, exact count)"""
    a, b = {key(r) for r in stored}, {key(r) for r in derived}
    return [r for r in stored if key(r) not in b], [r for r in derived if key(r) not in a], len(a & b)


def form_of(stored):
    """the form a stored list was written in (migration only)"""
    forms = {}
    for r in stored:
        f = (r.get("route_layers"), r.get("stack_layers"))
        forms[f] = forms.get(f, 0) + 1
    (layers, stack), _ = max(forms.items(), key=lambda kv: (kv[0][0] in ("M1-M2", "M1-M4"), kv[1]))
    return dict(layers=layers, stack_layers=stack)
