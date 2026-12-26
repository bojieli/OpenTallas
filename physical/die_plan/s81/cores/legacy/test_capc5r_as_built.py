"""The recipes of ot_s81sl_capc5r and its four inner cores must build the circuit of the counted database (S81-CAPC5R 2026-12-25).

capc5r_as_built.json holds what was read from the counted database's DEF (flop counts) and from the kits of the inner
cores (defines, parameters, source).  The parameters matter: in synthesis the parent sets none, and the RTL defaults
(cap_ed D = 23, cap_rt RF1 = 1) are not the signed values."""
import hashlib
import json
import re
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
SLICE = ROOT / "rtl/dsrom_sys/s81_dv/slice"
BUILT = json.loads((HERE / "capc5r_as_built.json").read_text())
RECIPES = json.loads((HERE / "recipes.json").read_text())


def kit_inputs(module):
    """(defines, params) as the generator puts them into config.mk: spec.json first, then the recipe"""
    rec = RECIPES[module]
    spec = json.loads((ROOT / rec["ref_tile"] / "spec.json").read_text())
    return (set(spec.get("defines") or []) | set(rec.get("defines") or []),
            dict(spec.get("params") or {}, **(rec.get("params") or {})))


def falling_edge_bits(defines):
    """output bits of the parent that leave through a falling-edge face flop when built with these defines"""
    text = (SLICE / "lp/ot_s81sl_capc5r.sv").read_text()
    on = "OT_S81_CAPC5R_OLATCH" in defines and "OT_S81_CAPC5R_OLATCH_LEVEL" not in defines
    return sum(int(w) for w in re.findall(r"ot_s81sl_capc5r_olat #\(\.W\((\d+)\)\) u_", text)) if on else 0


def output_bits():
    text = (SLICE / "lp/ot_s81sl_capc5r.sv").read_text()
    head = text[text.index("module ot_s81sl_capc5r #"):text.index(");", text.index("module ot_s81sl_capc5r #"))]
    return sum(int(m or 0) + 1 for m in re.findall(r"output wire (?:\[(\d+):0\] )?\w+", head))


def test_parent_has_the_falling_edge_flops_of_the_counted_database():
    want = BUILT["flops"]["DFFLQNx1_ASAP7_75t_R"]
    assert output_bits() == want
    assert falling_edge_bits(kit_inputs("ot_s81sl_capc5r")[0]) == want


@pytest.mark.parametrize("module", sorted(BUILT["children"]))
def test_inner_core_is_built_as_signed(module):
    want = BUILT["children"][module]
    defines, params = kit_inputs(module)
    assert defines == set(want["defines"])
    assert params == want["params"]
    assert hashlib.sha256((SLICE / f"{module}.sv").read_bytes()).hexdigest()[:12] == want["rtl_sha256_12"]
