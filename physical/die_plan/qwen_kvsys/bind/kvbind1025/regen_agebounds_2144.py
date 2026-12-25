"""Apply the approved KV boot-programmable storage bounds to explicit as-built parameters.

This changes hardware capacity, never the loaded age or arithmetic/schedule latency.
Old compressed GEN netlists still explicitly select the former 127/31 capacities;
updating RTL defaults alone cannot update those instance parameters.

KV-PLAN-1 11-09: the bounds are read from tools/qwen_kv_die/kv_bootage.py BOUNDS (the compiler's own table:
VPORT_RT, PV_FIRST_INPUT_AGE), never hard-coded here.  The old literal RT 63 predates DIE-KV-12 (COORD 10-28, bound
63 -> 95), so every plan_p4 vport (bound round trip 64..71) bound with RT 63 and faulted at boot (age_bad sticky).
"""
import ast
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
BOOTAGE = ROOT / "tools" / "qwen_kv_die" / "kv_bootage.py"


def _ev(node, names):
    """literal_eval plus conditional expressions: `a if TEST else b` with TEST built from names bound at module level
    (resolved, never defaulted), ==/!=, not, and os.environ.get('NAME', 'default').  An unresolved name raises ValueError."""
    if isinstance(node, ast.IfExp):
        return _ev(node.body, names) if _ev(node.test, names) else _ev(node.orelse, names)
    if isinstance(node, ast.Name):
        if node.id in names:
            return names[node.id]
        raise ValueError(f"unresolved name {node.id!r} on line {node.lineno}")
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
        return not _ev(node.operand, names)
    if isinstance(node, ast.Compare) and len(node.ops) == 1 and isinstance(node.ops[0], (ast.Eq, ast.NotEq)):
        eq = _ev(node.left, names) == _ev(node.comparators[0], names)
        return eq if isinstance(node.ops[0], ast.Eq) else not eq
    if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "get"
            and ast.unparse(node.func.value) == "os.environ" and len(node.args) == 2 and not node.keywords):
        return os.environ.get(str(_ev(node.args[0], names)), _ev(node.args[1], names))
    if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "int"
            and len(node.args) == 1 and not node.keywords):
        return int(_ev(node.args[0], names))
    return ast.literal_eval(node)


def bounds(path=BOOTAGE):
    """BOUNDS = dict(...) of kv_bootage.py, parsed (not imported: the module reads env and the source tree).
    Module-level simple assignments before BOUNDS (WIDE = os.environ.get(...) == '1') are resolved for the conditional values."""
    names = {}
    for node in ast.parse(Path(path).read_text()).body:
        if (isinstance(node, ast.Assign) and len(node.targets) == 1 and getattr(node.targets[0], "id", None) == "BOUNDS"
                and isinstance(node.value, ast.Call) and getattr(node.value.func, "id", None) == "dict"):
            return {k.arg: _ev(k.value, names) for k in node.value.keywords}
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            try:
                names[node.targets[0].id] = _ev(node.value, names)
            except (ValueError, SyntaxError):
                pass        # not resolvable here: a later use of the name raises "unresolved name"
    raise ValueError(f"no BOUNDS = dict(...) in {path}")


# boot-age modules of the narrow (WIDE=0) and wide (WIDE=1, tools/qwen_kv_die/kv_bootage.py SUCC) successor sets
WIDE_MODS = {"qkd_kv_die_cfg_aw", "qkd_attn_cal_gen_bw", "ot_qwen_tp8_pv_wide_ctl_tbfw", "ot_qwen_tp8_pv_wide_ctl_tbfl"}
NARROW_MODS = {"qkd_kv_die_cfg_a", "qkd_attn_cal_gen_b", "ot_qwen_tp8_pv_wide_ctl_tb", "ot_qwen_tp8_pv_wide_ctl_tbf"}


def check_wide(ctx, env_wide=None):
    """OT_KV_BOOT_WIDE (what bounds() resolves WIDE from) must agree with the elaborated design: wide successor modules
    need WIDE=1, narrow ones WIDE=0, a design holding both is wrong.  A design with neither is not checked."""
    env_wide = os.environ.get("OT_KV_BOOT_WIDE", "0") == "1" if env_wide is None else env_wide
    mods = {c.module for c in ctx.F.cells}
    wide, narrow = mods & WIDE_MODS, mods & NARROW_MODS
    if wide and narrow:
        raise ValueError(f"design mixes wide {sorted(wide)} and narrow {sorted(narrow)} boot-age modules")
    if (wide and not env_wide) or (narrow and env_wide):
        raise ValueError(f"OT_KV_BOOT_WIDE={int(env_wide)} but the design holds {'wide' if wide else 'narrow'} boot-age "
                         f"modules {sorted(wide or narrow)}")


def regen(ctx):
    check_wide(ctx)
    b = bounds()
    rt, fia, dq = int(b["VPORT_RT"]), int(b["PV_FIRST_INPUT_AGE"]), int(b.get("VPORT_DQ", 15))
    params = {}
    counts = {"FIRST_INPUT_AGE": 0, "RT": 0}
    for c in ctx.F.cells:
        defaults = ctx.param_defaults.get((c.ytype, c.module), {})
        available = set(c.params) | set(defaults)
        change = {}
        if c.module == "qkd_pv16_vport_b" and "RT" in available:
            change["RT"] = rt
            if dq != 15:                    # OT_KV_VPORT_DQ; 15 = the RTL default, record and parameters unchanged
                change["DQ"] = dq
        if (re.fullmatch(r"ot_qwen_tp8_pv_wide_ctl_tbf(?:_p|l)?", c.module)
                or re.fullmatch(r"qkd_pvw_die_t(?:_f)?_b[af]", c.module)) and "FIRST_INPUT_AGE" in available:
            change["FIRST_INPUT_AGE"] = fia
        if change:
            params[c.path] = change
            for key in change:
                counts[key] = counts.get(key, 0) + 1
    if not counts["RT"] or not counts["FIRST_INPUT_AGE"]:
        raise ValueError(f"expected boot-programmable PV leaves, found {counts}")
    return {"params": params, "record": {"counts": counts, "added_schedule_cycles": 0, "RT": rt, "FIRST_INPUT_AGE": fia, **({"DQ": dq} if dq != 15 else {}),
            "bounds_file": str(BOOTAGE.relative_to(ROOT)),
            "source": "PATH-KV decision 2026-10-25 21:21; RTL source 453dda0da433; DIE-KV-12 RT 95; KV-PLAN-1 11-09"}}
