"""TOOL-STAGEBAL T4: leg_ps_model (PRE ps estimator replacing the 405 um rule; opt-in OT_PRE_LEG_MODEL=ps).
    python3 -m pytest -q tools/die_plan/test_leg_ps_model.py"""
import json
import math
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import leg_ps_model as M  # noqa: E402

HERE = Path(__file__).resolve().parent


def test_default_is_the_405_rule():
    assert M.leg_limit_um({}) == 405.0
    assert M.leg_limit_um({"OT_PRE_LEG_MODEL": "rule"}) == 405.0


def test_ps_reach_default():
    # (833 - 72 - 20 - 50 + 42) / 0.789
    assert M.leg_limit_um({"OT_PRE_LEG_MODEL": "ps"}) == pytest.approx(733.0 / 0.789, abs=0.01)
    assert M.leg_limit_um({"OT_PRE_LEG_MODEL": "ps", "OT_PRE_PS_QUANTILE": "p50"}) == pytest.approx(733.0 / 0.624, abs=0.01)


def test_params_and_logic():
    env = {"OT_PRE_LEG_MODEL": "ps", "OT_PRE_PS_SKEW": "100", "OT_PRE_PS_LOGIC": "200"}
    assert M.leg_limit_um(env) == pytest.approx((833 - 72 - 20 - 100 - 200 + 42) / 0.789, abs=0.01)
    assert M.reach_um(1.0, 100, 72, 20, 50, margin=0) == 0.0


def test_slack_and_stations():
    assert M.slack_ps(1000, 0.5, 833, 72, 20, 50) == pytest.approx(191.0)
    assert M.stations_needed(1000, 405) == 2
    assert M.stations_needed(810, 405) == 1
    assert M.stations_needed(400, 405) == 0
    assert M.stations_needed(10, 0) == math.inf


def test_table_file(tmp_path):
    p = tmp_path / "t.json"
    p.write_text(json.dumps({"k_ps_per_um": {"p90": 1.41}, "source": "PILOT-TOOLPLACE slew-driven"}))
    env = {"OT_PRE_LEG_MODEL": "ps", "OT_PRE_PS_TABLE": str(p)}
    assert M.leg_limit_um(env) == pytest.approx(733.0 / 1.41, abs=0.01)
    p.write_text(json.dumps({"k_ps_per_um": {"p90": -1}}))
    with pytest.raises(ValueError):
        M.leg_limit_um(env)
    with pytest.raises(ValueError):
        M.leg_limit_um({"OT_PRE_LEG_MODEL": "ps", "OT_PRE_PS_QUANTILE": "p99"})


def test_adv_fpconv_uses_the_model():
    src = (HERE / "adv_fpconv.py").read_text()
    assert "LEG_UM = PS.leg_limit_um()" in src


def test_adv_fpconv_limit_follows_env():
    code = "import sys; sys.path.insert(0, %r); import adv_fpconv as A; print(A.LEG_UM)" % str(HERE)
    off = subprocess.run([sys.executable, "-I", "-c", code], capture_output=True, text=True, env={"PATH": "/usr/bin:/bin"})
    on = subprocess.run([sys.executable, "-I", "-c", code], capture_output=True, text=True,
                        env={"PATH": "/usr/bin:/bin", "OT_PRE_LEG_MODEL": "ps"})
    assert off.returncode == 0 and on.returncode == 0, off.stderr + on.stderr
    assert float(off.stdout) == 405.0
    assert float(on.stdout) == pytest.approx(733.0 / 0.789, abs=0.01)


def test_cli():
    r = subprocess.run([sys.executable, "-I", str(HERE / "leg_ps_model.py"), "--L", "760", "1500"], capture_output=True, text=True,
                       env={"PATH": "/usr/bin:/bin", "OT_PRE_LEG_MODEL": "ps"})
    assert r.returncode == 0, r.stderr
    assert "L=760.0 um" in r.stdout and "stations=0 (rule405 stations=1)" in r.stdout
