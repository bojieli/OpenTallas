"""regen_agebounds_2144.bounds(): conditional BOUNDS values (WIDE) resolve from the module's own assignments; unresolved names fail."""
import importlib.util
import textwrap
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
HOOK = ROOT / "physical/die_plan/qwen_kvsys/bind/kvbind1025/regen_agebounds_2144.py"
BOOTAGE = ROOT / "tools/qwen_kv_die/kv_bootage.py"


def _hook():
    spec = importlib.util.spec_from_file_location("regen_agebounds_2144_t", HOOK)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _src(tmp_path, body):
    p = tmp_path / "kv_bootage_t.py"
    p.write_text("import os\n" + textwrap.dedent(body))
    return p


WIDE_SRC = """
    WIDE = os.environ.get('OT_KV_BOOT_WIDE', '0') == '1'
    VPORT_RT_BOUND = int(os.environ.get('OT_KV_VPORT_RT', '95'))
    BOUNDS = dict(PV_LEAD=63, D_RL=511 if WIDE else 255, VPORT_RT=VPORT_RT_BOUND, PV_FIRST_INPUT_AGE=511 if WIDE else 255)
"""


def test_wide_zero(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_KV_BOOT_WIDE", raising=False)
    b = _hook().bounds(_src(tmp_path, WIDE_SRC))
    assert (b["D_RL"], b["PV_FIRST_INPUT_AGE"], b["VPORT_RT"]) == (255, 255, 95)


def test_wide_one(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_KV_BOOT_WIDE", "1")
    b = _hook().bounds(_src(tmp_path, WIDE_SRC))
    assert (b["D_RL"], b["PV_FIRST_INPUT_AGE"]) == (511, 511)


def test_unresolved_name_fails(tmp_path):
    with pytest.raises(ValueError, match="unresolved name 'NOSUCH'"):
        _hook().bounds(_src(tmp_path, "BOUNDS = dict(D_RL=511 if NOSUCH else 255)\n"))


def test_unresolvable_assignment_does_not_default(tmp_path):
    # an assignment the evaluator cannot resolve must leave the name unresolved, not 0/False
    with pytest.raises(ValueError, match="unresolved name 'WIDE'"):
        _hook().bounds(_src(tmp_path, "WIDE = some_function()\nBOUNDS = dict(D_RL=511 if WIDE else 255)\n"))


def test_tree_kv_bootage_parses_default_and_wide(monkeypatch):
    monkeypatch.delenv("OT_KV_BOOT_WIDE", raising=False)
    assert _hook().bounds(BOOTAGE)["D_RL"] == 255
    monkeypatch.setenv("OT_KV_BOOT_WIDE", "1")
    assert _hook().bounds(BOOTAGE)["D_RL"] == 511


# ---- design-vs-env WIDE check ----
class _Cell:
    def __init__(self, module):
        self.module = module


class _Ctx:
    def __init__(self, *modules):
        self.F = type("F", (), {"cells": [_Cell(m) for m in modules]})()


def test_check_wide_narrow_design_wide_env_fails():
    with pytest.raises(ValueError, match="OT_KV_BOOT_WIDE=1 but the design holds narrow"):
        _hook().check_wide(_Ctx("ot_qwen_tp8_pv_wide_ctl_tbf"), env_wide=True)


def test_check_wide_wide_design_narrow_env_fails():
    with pytest.raises(ValueError, match="OT_KV_BOOT_WIDE=0 but the design holds wide"):
        _hook().check_wide(_Ctx("ot_qwen_tp8_pv_wide_ctl_tbfw"), env_wide=False)


def test_check_wide_matching_passes_and_empty_unchecked():
    h = _hook()
    h.check_wide(_Ctx("ot_qwen_tp8_pv_wide_ctl_tbf"), env_wide=False)
    h.check_wide(_Ctx("qkd_kv_die_cfg_aw", "ot_qwen_tp8_pv_wide_ctl_tbfw"), env_wide=True)
    h.check_wide(_Ctx("other"), env_wide=True)


def test_check_wide_mixed_design_fails():
    with pytest.raises(ValueError, match="mixes wide"):
        _hook().check_wide(_Ctx("qkd_kv_die_cfg_aw", "qkd_attn_cal_gen_b"), env_wide=True)


def test_check_wide_reads_env(monkeypatch):
    monkeypatch.setenv("OT_KV_BOOT_WIDE", "1")
    with pytest.raises(ValueError, match="OT_KV_BOOT_WIDE=1"):
        _hook().check_wide(_Ctx("qkd_attn_cal_gen_b"))
    monkeypatch.delenv("OT_KV_BOOT_WIDE")
    _hook().check_wide(_Ctx("qkd_attn_cal_gen_b"))


# ---- equivalence with the restricted two-name evaluator used in the KV-WIDE G2d v6 trial tree (sha d77157cb) ----
def _restricted(path, wide, rt, dq=15):
    import ast
    out = {}
    for node in ast.parse(Path(path).read_text()).body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", None) == "BOUNDS":
            for k in node.value.keywords:
                ex = ast.Expression(k.value)
                for n in ast.walk(ex):
                    assert not isinstance(n, ast.Name) or n.id in ("WIDE", "VPORT_RT_BOUND", "VPORT_DQ_BOUND")
                out[k.arg] = eval(compile(ex, str(path), "eval"), {"__builtins__": {}}, {"WIDE": wide, "VPORT_RT_BOUND": rt, "VPORT_DQ_BOUND": dq})
    return out


@pytest.mark.parametrize("wide,rt", [(False, None), (True, None), (True, "159"), (False, "120")])
def test_equivalent_to_restricted_evaluator_on_current_bootage(monkeypatch, wide, rt):
    monkeypatch.setenv("OT_KV_BOOT_WIDE", "1" if wide else "0")
    if rt:
        monkeypatch.setenv("OT_KV_VPORT_RT", rt)
    else:
        monkeypatch.delenv("OT_KV_VPORT_RT", raising=False)
    assert _hook().bounds(BOOTAGE) == _restricted(BOOTAGE, wide, int(rt or 95))


# ---- regen() runs the check; every module of both sets is covered (PR-REVIEW-2) ----
class _RC:
    def __init__(self, path, module, ytype=None):
        self.path, self.module, self.ytype, self.params = path, module, ytype or module, {"RT": 1, "FIRST_INPUT_AGE": 1}


class _RX:
    def __init__(self, *cells):
        self.F = type("F", (), {"cells": list(cells)})()
        self.param_defaults = {}


def _rctx(fia_mod, *extra):
    return _RX(_RC("a/v", "qkd_pv16_vport_b"), _RC("a/p", fia_mod), *[_RC("a/e%d" % i, m) for i, m in enumerate(extra)])


@pytest.mark.parametrize("env,ok", [("0", True), ("1", False)])
def test_regen_runs_check(monkeypatch, env, ok):
    monkeypatch.setenv("OT_KV_BOOT_WIDE", env)
    h = _hook()
    c = _rctx("ot_qwen_tp8_pv_wide_ctl_tbf", "qkd_kv_die_cfg_a")
    if ok:
        assert h.regen(c)["record"]["counts"]["RT"] == 1
    else:
        with pytest.raises(ValueError, match="OT_KV_BOOT_WIDE=1 but"):
            h.regen(c)


@pytest.mark.parametrize("w", ["qkd_kv_die_cfg_aw", "qkd_attn_cal_gen_bw", "ot_qwen_tp8_pv_wide_ctl_tbfw"])
def test_each_wide_mod_alone(w):
    with pytest.raises(ValueError):
        _hook().check_wide(_RX(_RC("p", w)), env_wide=False)


@pytest.mark.parametrize("n", ["qkd_kv_die_cfg_a", "ot_qwen_tp8_pv_wide_ctl_tb", "qkd_attn_cal_gen_b", "ot_qwen_tp8_pv_wide_ctl_tbf"])
def test_each_narrow_mod_alone(n):
    with pytest.raises(ValueError):
        _hook().check_wide(_RX(_RC("p", n)), env_wide=True)


# ---- OT_KV_VPORT_DQ reaches the V ports of the bound netlist; 15 leaves parameters and record as they were ----
@pytest.mark.parametrize("dq", [None, "104"])
def test_vport_dq_reaches_the_ports(monkeypatch, dq):
    monkeypatch.setenv("OT_KV_BOOT_WIDE", "0")
    monkeypatch.setenv("OT_KV_VPORT_RT", "150")
    if dq:
        monkeypatch.setenv("OT_KV_VPORT_DQ", dq)
    else:
        monkeypatch.delenv("OT_KV_VPORT_DQ", raising=False)
    r = _hook().regen(_RX(_RC("a/vp", "qkd_pv16_vport_b"), _RC("a/ctl", "ot_qwen_tp8_pv_wide_ctl_tbf")))
    assert r["params"]["a/vp"] == ({"RT": 150, "DQ": 104} if dq else {"RT": 150})
    assert r["params"]["a/ctl"] == {"FIRST_INPUT_AGE": 255}
    assert r["record"].get("DQ") == (104 if dq else None)
