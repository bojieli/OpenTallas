"""every module-level *_FLAG = "OT_..." opt-in constant in gen_phys.py is registered in kit_flags.KIT_FLAGS (the environ-literal scan in
test_kit_flag_registry.py misses keys read through a constant + *_on(env) helper: OT_GPL_PLAIN_OPTIN was never seen by it).
    python3 -m pytest -q tools/die_plan/test_kit_flag_constants.py"""
import ast
from pathlib import Path

import kit_flags

GEN = Path(__file__).resolve().parent / "gen_phys.py"


def _flag_constants():
    out = {}
    for n in ast.parse(GEN.read_text()).body:
        if isinstance(n, ast.Assign) and isinstance(n.value, ast.Constant) and isinstance(n.value.value, str) and n.value.value.startswith("OT_"):
            for t in n.targets:
                if isinstance(t, ast.Name) and t.id.endswith("_FLAG"):
                    out[t.id] = n.value.value
    return out


def test_scan_sees_the_known_opt_ins():
    assert {"SVC_LO_RECIPE_FLAG", "GPL_PLAIN_OPTIN_FLAG"} <= set(_flag_constants())


def test_every_flag_constant_is_registered():
    missing = sorted(f"{k}={v}" for k, v in _flag_constants().items() if v not in kit_flags.KIT_FLAGS)
    assert not missing, f"gen_phys *_FLAG opt-in keys without a kit_flags.KIT_FLAGS entry: {missing}"
