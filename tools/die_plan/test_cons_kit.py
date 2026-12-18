"""KW-FIX-24/CONSKIT 11-06: opt-in conservative re-kit (OT_CONS_KIT=1 via kit-wave item_env) in gen_phys.write_type_kit.
    python3 -m pytest -q tools/die_plan/test_cons_kit.py"""
import copy
import json
import os
import sys
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys  # noqa: E402
import schema  # noqa: E402

TINY = json.loads((HERE / "examples" / "tiny_plan.json").read_text())
CONS_KEYS = ("OT_GEN_STACK13", "OT_ALLOW_LOW_STACK", "OT_ALLOW_LOW_STACK_REASON", "OT_CONS_KIT", "OT_CONS_UTIL", "OT_CONS_MAX_LAYER", "OT_CONS_PIN_LAYER_ADJ", "OT_MIDFLOP_RE")




@pytest.fixture(autouse=True)
def _clean_env(monkeypatch):
    for k in CONS_KEYS:
        monkeypatch.delenv(k, raising=False)


def _kit(d, util=0.5, **env):
    old = {k: os.environ.get(k) for k in env}
    os.environ.update({k: str(v) for k, v in env.items()})
    try:
        return gen_phys.write_type_kit(schema.Plan(copy.deepcopy(TINY)), "src", d, [], util=util)
    finally:
        for k, v in old.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v


def _files(kd):
    return {str(p.relative_to(kd)): p.read_bytes() for p in sorted(Path(kd).rglob("*")) if p.is_file()}


def _cfg(kd):
    return dict(l[len("export "):].split(" = ", 1) for l in (Path(kd) / "config.mk").read_text().splitlines()
                if l.startswith("export ") and " = " in l)


def test_off_by_default_byte_identical():
    with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
        ka, kb = _kit(a), _kit(b, OT_CONS_KIT="0")
        fa, fb = _files(ka), _files(kb)
        assert fa == fb
        assert "cons_kit.json" not in fa and "cons_gpl_pre.tcl" not in fa and "cons_grt_pre.tcl" not in fa
        assert b"OT_CONS" not in fa["config.mk"]


def test_caps_apply_and_pin_floor_holds(low_stack_optin):
    with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
        base, cons = _cfg(_kit(a)), None
        kd = _kit(b, OT_CONS_KIT="1")
        cons = _cfg(kd)
        top = schema.Plan(copy.deepcopy(TINY)).type_top_layer("src")
        assert base["MAX_ROUTING_LAYER"] == top and base["PLACE_DENSITY"] == "0.5"
        assert cons["PLACE_DENSITY"] == "0.35"
        assert cons["PRE_GLOBAL_PLACE_TCL"] == "/work/cons_gpl_pre.tcl" and (kd / "cons_gpl_pre.tcl").is_file()
        assert "source [file join $cgp_dir face_flops.tcl]" in (kd / "cons_gpl_pre.tcl").read_text()
        rec = json.loads((kd / "cons_kit.json").read_text())
        floor = rec["signal_max_layer"]["pin_floor"]
        io_layers = {l.split(" -layer ")[1].split()[0] for l in (kd / "io.tcl").read_text().splitlines()
                     if l.startswith("place_pin") and " -layer " in l}
        assert floor == max(io_layers, key=lambda x: int(x[1:]))
        # the ceiling is never below a pin layer of the type
        assert int(cons["MAX_ROUTING_LAYER"][1:]) == max(6, int(floor[1:]))
        assert all(int(x[1:]) <= int(cons["MAX_ROUTING_LAYER"][1:]) for x in io_layers)
        if int(floor[1:]) > 6:
            want = [f"M{k}" for k in range(7, int(floor[1:]) + 1)]
            assert cons["OT_CONS_PIN_LAYERS"] == " ".join(want) and cons["OT_CONS_PIN_LAYER_ADJ"] == "0.9"
            assert cons["PRE_GLOBAL_ROUTE_TCL"] == "/work/cons_grt_pre.tcl"
            assert cons["OT_CONS_BASE_PRE_GRT"] == base["PRE_GLOBAL_ROUTE_TCL"]
            assert rec["signal_max_layer"]["pin_access_layers"] == want
        assert cons["OT_CONS_KIT"] == "1" and cons["OT_CONS_SIGNAL_MAX"] == "M6"
        assert rec["place_density"] == {**rec["place_density"], "kit": 0.5, "cap": 0.35, "used": 0.35}
        # nothing else in the config moved
        changed = {k for k in base if base[k] != cons.get(k)}
        assert changed <= {"PLACE_DENSITY", "MAX_ROUTING_LAYER", "PRE_GLOBAL_PLACE_TCL", "PRE_GLOBAL_ROUTE_TCL"}


def test_midflop_hook_opt_in(low_stack_optin):
    with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
        off = _kit(a, OT_CONS_KIT="1")
        assert "POST_GLOBAL_PLACE_TCL" not in _cfg(off) and not (off / "cons_midflop.tcl").exists()
        kd = _kit(b, OT_CONS_KIT="1", OT_MIDFLOP_RE="u_u_xh[0-9].n_d")
        c = _cfg(kd)
        assert c["POST_GLOBAL_PLACE_TCL"] == "/work/cons_midflop.tcl" and c["OT_MIDFLOP_RE"] == "u_u_xh[0-9].n_d"
        assert (kd / "cons_midflop.tcl").is_file()


def test_density_cap_is_min_and_layer_override(low_stack_optin):
    with tempfile.TemporaryDirectory() as a:
        c = _cfg(_kit(a, util=0.3, OT_CONS_KIT="1", OT_CONS_UTIL="0.4", OT_CONS_MAX_LAYER="M5"))
        assert c["PLACE_DENSITY"] == "0.3"          # min(kit, cap): never raised
        assert c["OT_CONS_SIGNAL_MAX"] == "M5"


def test_ceiling_floors_at_pin_layer(tmp_path):
    cfg = ["export MAX_ROUTING_LAYER = M7", "export PLACE_DENSITY = 0.5",
           "export PRE_GLOBAL_PLACE_TCL = /work/face_flops.tcl", "export PRE_GLOBAL_ROUTE_TCL = /work/hold_repair_pre.tcl"]
    io = "place_pin -pin_name {a[0]} -layer M4 -location {0 1}\nplace_pin -pin_name clk -layer M5 -location {0 2}\n"
    c = list(cfg)
    rec = gen_phys.cons_kit_apply(c, tmp_path, gen_phys.cons_kit_settings({"OT_CONS_KIT": "1"}), io, "M7")
    assert "export MAX_ROUTING_LAYER = M6" in c and rec["signal_max_layer"]["pin_access_layers"] == []
    assert "export PRE_GLOBAL_ROUTE_TCL = /work/hold_repair_pre.tcl" in c   # no pin above M6: no GRT wrapper
    # a macro signal pin on M7 raises the floor; its POWER pin on M8 does not
    (tmp_path / "macros").mkdir()
    (tmp_path / "macros" / "m.lef").write_text(
        "MACRO m\n PIN d\n  USE SIGNAL ;\n  PORT\n   LAYER M7 ;\n   RECT 0 0 1 1 ;\n  END\n END d\n"
        " PIN VDD\n  USE POWER ;\n  PORT\n   LAYER M8 ;\n  END\n END VDD\nEND m\n")
    c = list(cfg)
    rec = gen_phys.cons_kit_apply(c, tmp_path, gen_phys.cons_kit_settings({"OT_CONS_KIT": "1"}), io, "M7",
                                  ["/work/macros/m.lef"])
    assert "export MAX_ROUTING_LAYER = M7" in c and rec["signal_max_layer"]["pin_floor"] == "M7"
    assert "export OT_CONS_PIN_LAYERS = M7" in c and "export OT_CONS_BASE_PRE_GRT = /work/hold_repair_pre.tcl" in c
    # an M8 face pin (face_layers) keeps M8 as the ceiling; never above the kit top
    c = ["export MAX_ROUTING_LAYER = M8"] + cfg[1:]
    rec = gen_phys.cons_kit_apply(c, tmp_path, gen_phys.cons_kit_settings({"OT_CONS_KIT": "1"}),
                                  io + "place_pin -pin_name {f[0]} -layer M8 -location {0 3}\n", "M8")
    assert "export MAX_ROUTING_LAYER = M8" in c and "export OT_CONS_PIN_LAYERS = M7 M8" in c


def test_settings_validation():
    assert gen_phys.cons_kit_settings({}) is None and gen_phys.cons_kit_settings({"OT_CONS_KIT": "0"}) is None
    assert gen_phys.cons_kit_settings({"OT_CONS_KIT": "1"}) == dict(util=0.35, max_layer="M6", pin_layer_adj=0.9)
    for bad in ({"OT_CONS_KIT": "yes"}, {"OT_CONS_KIT": "1", "OT_CONS_UTIL": "1.5"},
                {"OT_CONS_KIT": "1", "OT_CONS_MAX_LAYER": "M1"}, {"OT_CONS_KIT": "1", "OT_CONS_PIN_LAYER_ADJ": "1"}):
        with pytest.raises(ValueError):
            gen_phys.cons_kit_settings(bad)


def test_strip_rows_only_in_cons_kits():
    tcl = Path(__file__).with_name("landing_placement.tcl").read_text()
    assert tcl.count("OT_CLAND_STRIP_ROWS") >= 4       # opt-in env, both pinslot forms
    src = Path(__file__).with_name("gen_phys.py").read_text()
    body = src[src.index("def cons_kit_apply"):]
    assert 'export OT_CLAND_STRIP_ROWS' in body        # exported by the conservative re-kit only
    # DIE-QC-97 11-09: plus the opt-in plan knob budgets.cland_strip_rows(_types) (absent = no export)
    assert src.count('export OT_CLAND_STRIP_ROWS') == 2
    assert 'if _cland_strip_rows(P.budgets, tn) else []' in src


def test_over_macro_layers_stay_signal_layers(tmp_path):
    """CONS-OVERMACRO-1 11-09: a hard macro with OBS up to M5 keeps M6+M7 as signal layers (no M7 pin-access cut);
    a low OBS (M3) leaves the requested ceiling and the pin-access cut as before."""
    cfg = ["export MAX_ROUTING_LAYER = M7", "export PLACE_DENSITY = 0.5",
           "export PRE_GLOBAL_PLACE_TCL = /work/face_flops.tcl", "export PRE_GLOBAL_ROUTE_TCL = /work/hold_repair_pre.tcl"]
    io = "place_pin -pin_name {a[0]} -layer M7 -location {0 1}\n"
    (tmp_path / "macros").mkdir()
    lef = (tmp_path / "macros" / "lane.lef")
    lef.write_text("MACRO lane\n PIN d\n  USE SIGNAL ;\n  PORT\n   LAYER M5 ;\n   RECT 0 0 1 1 ;\n  END\n END d\n"
                   " OBS\n  LAYER M1 ;\n   RECT 0 0 9 9 ;\n  LAYER M5 ;\n   RECT 0 0 9 9 ;\n END\nEND lane\n")
    assert gen_phys._lef_obs_top(lef) == "M5"
    c = list(cfg)
    rec = gen_phys.cons_kit_apply(c, tmp_path, gen_phys.cons_kit_settings({"OT_CONS_KIT": "1"}), io, "M7",
                                  ["/work/macros/lane.lef"])
    assert "export MAX_ROUTING_LAYER = M7" in c and "export OT_CONS_SIGNAL_MAX = M7" in c
    assert rec["signal_max_layer"]["pin_access_layers"] == [] and rec["signal_max_layer"]["over_macro_floor"] == "M7"
    assert "export PRE_GLOBAL_ROUTE_TCL = /work/hold_repair_pre.tcl" in c and not any("OT_CONS_PIN_LAYER" in x for x in c)
    assert "export PLACE_DENSITY = 0.35" in c                     # the density cap and strip rows still apply
    # OBS only to M3: M5 pair is under the requested M6, so the M7 pin-access cut stays
    lef.write_text("MACRO lane\n OBS\n  LAYER M3 ;\n   RECT 0 0 9 9 ;\n END\nEND lane\n")
    c = list(cfg)
    rec = gen_phys.cons_kit_apply(c, tmp_path, gen_phys.cons_kit_settings({"OT_CONS_KIT": "1"}), io, "M7",
                                  ["/work/macros/lane.lef"])
    assert "export OT_CONS_SIGNAL_MAX = M6" in c and "export OT_CONS_PIN_LAYERS = M7" in c
    # OBS to M6: the pair would be M8, capped at the kit top M7
    lef.write_text("MACRO lane\n OBS\n  LAYER M6 ;\n   RECT 0 0 9 9 ;\n END\nEND lane\n")
    c = list(cfg)
    rec = gen_phys.cons_kit_apply(c, tmp_path, gen_phys.cons_kit_settings({"OT_CONS_KIT": "1"}), io, "M7",
                                  ["/work/macros/lane.lef"])
    assert "export MAX_ROUTING_LAYER = M7" in c and "export OT_CONS_SIGNAL_MAX = M7" in c
    assert rec["signal_max_layer"]["pin_access_layers"] == []


def test_a_cons_kit_with_the_default_stack_is_refused():
    """LAYER-DEFAULT 12-17: OT_CONS_KIT=1 caps signals at M6 (cons_grt_pre.tcl): a low stack, refused without the documented override"""
    from stack13 import StackCeilingRefused
    with tempfile.TemporaryDirectory() as a:
        with pytest.raises(StackCeilingRefused, match="OT_CONS_KIT"):
            _kit(a, OT_CONS_KIT="1")
    with tempfile.TemporaryDirectory() as a:
        with pytest.raises(StackCeilingRefused, match="OT_CONS_KIT"):
            _kit(a, OT_CONS_KIT="1", OT_ALLOW_LOW_STACK="1")


def test_a_cons_kit_with_the_override_records_the_effective_signal_ceiling():
    """the receipt must not say M9 while cons_grt_pre.tcl caps the signals at M6: stack_ceiling.json names the effective signal ceiling"""
    with tempfile.TemporaryDirectory() as a:
        kd = _kit(a, OT_CONS_KIT="1", OT_ALLOW_LOW_STACK="1", OT_ALLOW_LOW_STACK_REASON="cons re-kit of a congested row")
        rec = json.loads((kd / "stack_ceiling.json").read_text())
        cons = json.loads((kd / "cons_kit.json").read_text())
        sig = cons["signal_max_layer"]["signal_max"]
        assert f"export OT_CONS_SIGNAL_MAX = {sig}" in (kd / "config.mk").read_text()
        assert rec["effective_signal_max"] == sig and sig != "M9", rec
        assert rec["cons_kit"] is True and rec["low_stack_reason"] == "cons re-kit of a congested row"
        assert any("OT_CONS_KIT" in w for w in rec["asked_low"]), rec


def test_a_cons_kit_asking_m9_on_the_default_stack_is_m9_without_an_override():
    """LAYER-DEFAULT review 2 (leaf rows): OT_CONS_MAX_LAYER=M9 used to be clamped to the pre-stack13 kit top (M7); the default stack lifts the kit top to
    M9, so the cons cap is M9 (config OT_CONS_SIGNAL_MAX, cons_kit.json, receipt agree) and nothing is owed to m9apply"""
    with tempfile.TemporaryDirectory() as a:
        kd = _kit(a, OT_CONS_KIT="1", OT_CONS_MAX_LAYER="M9")
        cfg = _cfg(kd)
        assert cfg["MAX_ROUTING_LAYER"] == "M9" and cfg["OT_CONS_SIGNAL_MAX"] == "M9"
        assert json.loads((kd / "cons_kit.json").read_text())["signal_max_layer"]["signal_max"] == "M9"
        rec = json.loads((kd / "stack_ceiling.json").read_text())
        assert rec["effective_signal_max"] == "M9" and rec["low_stack_reason"] is None and rec["pending_m9apply"] is False and rec["cons_kit"] is True


def test_a_cons_kit_asking_m9_with_stack13_off_is_refused_without_the_optin():
    """with the documented low-stack form the clamp to the kit top is real: a low stack, refused without the override (no low_stack_optin here)"""
    from stack13 import StackCeilingRefused
    with tempfile.TemporaryDirectory() as a:
        with pytest.raises(StackCeilingRefused, match="OT_GEN_STACK13=0"):
            _kit(a, OT_CONS_KIT="1", OT_CONS_MAX_LAYER="M9", OT_GEN_STACK13="0")


def test_a_cons_kit_asking_m9_with_stack13_off_is_clamped_to_the_kit_top(low_stack_optin):
    """the old (M7 kit top) path, kept explicit: with the opt-in the M9 ask is clamped to M7 and the receipt owes m9apply"""
    with tempfile.TemporaryDirectory() as a:
        kd = _kit(a, OT_CONS_KIT="1", OT_CONS_MAX_LAYER="M9")
        rec = json.loads((kd / "stack_ceiling.json").read_text())
        assert rec["effective_signal_max"] == "M7" and rec["pending_m9apply"] is True and rec["low_stack_reason"]


def test_the_receipt_reads_the_effective_signal_ceiling_from_config_mk(tmp_path):
    import stack13 as S
    (tmp_path / "config.mk").write_text("export MAX_ROUTING_LAYER = M9\nexport OT_CONS_SIGNAL_MAX = M7\n")
    res = S.resolve({}, dict(OT_CONS_KIT="1", OT_CONS_MAX_LAYER="M9", OT_ALLOW_LOW_STACK="1", OT_ALLOW_LOW_STACK_REASON="x"))
    rec = S.write_ceiling_receipt(tmp_path, res, "unit")
    assert rec["effective_signal_max"] == "M7" and rec["pending_m9apply"] is True
    assert S.config_ceiling((tmp_path / "config.mk").read_text()) == dict(max_layer="M9", cons_signal_max="M7", effective="M7")
    (tmp_path / "cons_kit.json").write_text(json.dumps({"signal_max_layer": {"signal_max": "M7"}}))
    assert S.lift_cons_signal_max(tmp_path, "M9") is True
    assert json.loads((tmp_path / "cons_kit.json").read_text())["signal_max_layer"] == {"signal_max": "M9", "lifted_from": "M7"}
    assert S.config_ceiling((tmp_path / "config.mk").read_text())["effective"] == "M9"
    assert S.lift_cons_signal_max(tmp_path, "M9") is False                         # nothing left to lift


# OWNER 12-18 ("go with M11 immediately"): OT_CONS_MAX_LAYER M10 / M11 only on a stack13 kit lifted to that layer by the
# plan's listed exception; the cons-kit density clamp is unchanged (the m11_exception M9-PAIR needs the M9 arm's density).
_EXC = {"stack_exception": {"max": "M11", "reason": "OWNER 12-18 instruction + M9 GRT overflow 4975"}}
_M11 = {"OT_CONS_KIT": "1", "OT_CONS_UTIL": "0.10", "OT_CONS_MAX_LAYER": "M11", "OT_GEN_STACK13": "1", "OT_GEN_STACK13_MAX": "M11"}


def test_cons_m11_accepted_with_stack13_exception():
    s = gen_phys.cons_kit_settings(_M11, _EXC)
    assert s == dict(util=0.10, max_layer="M11", pin_layer_adj=0.9)


@pytest.mark.parametrize("lb, env", [
    (None, _M11),                                                         # no plan exception at all
    ({}, _M11),                                                           # plan without stack_exception
    ({"stack_exception": {"max": "M10", "reason": "r"}}, _M11),           # exception names another layer
    (_EXC, dict(_M11, OT_GEN_STACK13_MAX="M9")),                          # stack13 not lifted to M11
    (_EXC, dict(_M11, OT_GEN_STACK13="0")),                               # stack13 off
])
def test_cons_m11_refused_without_matching_stack13_exception(lb, env):
    with pytest.raises(ValueError):
        gen_phys.cons_kit_settings(env, lb)


def test_cons_m10_same_rule():
    lb = {"stack_exception": {"max": "M10", "reason": "r"}}
    env = dict(_M11, OT_CONS_MAX_LAYER="M10", OT_GEN_STACK13_MAX="M10")
    assert gen_phys.cons_kit_settings(env, lb)["max_layer"] == "M10"
    with pytest.raises(ValueError):
        gen_phys.cons_kit_settings(env, None)


@pytest.mark.parametrize("layer", ["M12", "M13", "M1", "M10x", "M011"])
def test_cons_layer_m12_and_junk_always_refused(layer):
    lb = {"stack_exception": {"max": "M11", "reason": "r"}}
    with pytest.raises(ValueError):
        gen_phys.cons_kit_settings(dict(_M11, OT_CONS_MAX_LAYER=layer), lb)


def test_cons_m11_density_clamp_unchanged(tmp_path):
    cfg = ["export MAX_ROUTING_LAYER = M7", "export PLACE_DENSITY = 0.5",
           "export PRE_GLOBAL_PLACE_TCL = /work/face_flops.tcl", "export PRE_GLOBAL_ROUTE_TCL = /work/hold_repair_pre.tcl"]
    c = list(cfg)
    gen_phys.cons_kit_apply(c, tmp_path, gen_phys.cons_kit_settings(_M11, _EXC), "", "M7", cap_top="M11")
    assert "export PLACE_DENSITY = 0.1" in c                       # min(kit 0.5, OT_CONS_UTIL 0.10), as for the M9 arm
    assert "export OT_CONS_SIGNAL_MAX = M11" in c and "export MAX_ROUTING_LAYER = M11" in c


def test_generator_passes_the_plan_layer_budget():
    src = Path(__file__).with_name("gen_phys.py").read_text()
    assert "cons_kit_settings(layer_budget=P.layer_budget)" in src


# #265 review follow-ups (COORD 12-18): the M10 / M11 rule refuses every near miss, and the M2..M9 branch stays exact.
def test_cons_m10_requested_on_a_kit_lifted_to_m11_refused():
    with pytest.raises(ValueError):
        gen_phys.cons_kit_settings(dict(_M11, OT_CONS_MAX_LAYER="M10"), _EXC)


def test_cons_m11_with_stack13_off_under_the_low_stack_override_refused():
    env = dict(_M11, OT_GEN_STACK13="0", OT_ALLOW_LOW_STACK="1", OT_ALLOW_LOW_STACK_REASON="test override")
    with pytest.raises(ValueError):
        gen_phys.cons_kit_settings(env, _EXC)


@pytest.mark.parametrize("layer", ["M20", "M99", "M90", "M29"])
def test_cons_two_digit_layers_outside_m10_m11_refused(layer):
    with pytest.raises(ValueError):
        gen_phys.cons_kit_settings(dict(_M11, OT_CONS_MAX_LAYER=layer), _EXC)


def test_cons_m10x_under_an_m10_lift_refused():
    lb = {"stack_exception": {"max": "M10", "reason": "r"}}
    with pytest.raises(ValueError):
        gen_phys.cons_kit_settings(dict(_M11, OT_CONS_MAX_LAYER="M10x", OT_GEN_STACK13_MAX="M10"), lb)


@pytest.mark.parametrize("layer", [f"M{k}" for k in range(2, 10)])
def test_cons_m2_to_m9_still_need_no_plan(layer):
    assert gen_phys.cons_kit_settings({"OT_CONS_KIT": "1", "OT_CONS_MAX_LAYER": layer})["max_layer"] == layer
