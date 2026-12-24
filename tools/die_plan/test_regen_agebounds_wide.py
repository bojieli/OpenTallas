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
