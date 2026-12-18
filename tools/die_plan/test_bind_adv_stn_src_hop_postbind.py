"""ADV-STN-SRC-HOP post-bind call (KV-PV-REBUILD): bind.cmd_bind calls adv_stn_src_hop.postbind at the end of a successful STRICT bind.
Runs the real strict bind of examples/bind_tiny (needs Yosys, like test_bind.py); the check's verdict is injected, the wiring is real."""
import json
import os
import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import adv_stn_src_hop as S  # noqa: E402
import bind  # noqa: E402

EX = HERE / "examples" / "bind_tiny"
pytestmark = pytest.mark.skipif(not (os.environ.get("OT_BIND_YOSYS") or shutil.which("docker")), reason="no Yosys (OT_BIND_YOSYS) and no docker")


@pytest.fixture
def tiny(tmp_path, monkeypatch):
    src = tmp_path / "src"
    shutil.copytree(EX, src)
    plan = json.loads((src / "die_plan.json").read_text())
    plan["asbuilt"]["base"] = str(src)
    pf = tmp_path / "plan.json"
    pf.write_text(json.dumps(plan))
    out = tmp_path / "out"
    monkeypatch.delenv("OT_ADV_STN_SRC_HOP_POSTBIND", raising=False)
    monkeypatch.delenv("OT_ADV_STN_SRC_HOP_GATE", raising=False)
    rc = bind.main(["elab", str(pf), "--out", str(out), "--mem", "4"])
    assert rc == 0
    return pf, out


def _strict(pf, out, *extra):
    return bind.main(["bind", str(pf), "--out", str(out), "--mem", "4", "--strict", *extra])


def _fake(monkeypatch, verdict):
    """findings that FAIL only when the post-bind call really switched the gate on (the env it sets)"""
    seen = []

    def findings(raw, plan_path, tree=None, bind_out=None, **kw):
        seen.append((os.environ.get(S.GATE_ENV), kw.get("require_bind"), bind_out))
        return ([f"{'FAIL' if os.environ.get(S.GATE_ENV) == '1' else 'WARN'} ADV-STN-SRC-HOP t1: bus:x station 0; FLAG 999 um"] if verdict == "flag" else []) + \
               ["WARN ADV-STN-SRC-HOP summary: x"]
    monkeypatch.setattr(S, "findings", findings)
    return seen


def test_clean_strict_bind_runs_the_check_with_the_gate_on(tiny, monkeypatch, capsys):
    pf, out = tiny
    seen = _fake(monkeypatch, "clean")
    assert _strict(pf, out) == 0
    assert seen == [("1", True, str(out))]                                                               # once, gate on, against THIS bind's out
    rep = json.loads((out / "bind_report.json").read_text())
    assert rep["n_errors"] == 0 and rep["adv_stn_src_hop"]["verdict"] == "PASS"
    assert json.loads((out / "adv_stn_src_hop.json").read_text())["verdict"] == "PASS"
    assert "bind: ADV_STN_SRC_HOP WARN ADV-STN-SRC-HOP summary" in capsys.readouterr().out


def test_a_flag_fails_the_strict_bind_and_marks_the_out_invalid(tiny, monkeypatch, capsys):
    pf, out = tiny
    _fake(monkeypatch, "flag")
    assert _strict(pf, out) == 1
    rep = json.loads((out / "bind_report.json").read_text())
    assert rep["n_errors"] >= 1 and any(e.startswith("ADV_STN_SRC_HOP t1: bus:x") for e in rep["errors"])
    assert rep["adv_stn_src_hop"]["verdict"] == "FAIL"
    assert "bind: ADV_STN_SRC_HOP FAIL ADV-STN-SRC-HOP t1" in capsys.readouterr().out


def test_warn_opt_out_logs_and_lets_the_bind_pass(tiny, monkeypatch, capsys):
    pf, out = tiny
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "warn")
    _fake(monkeypatch, "flag")
    assert _strict(pf, out) == 0
    rep = json.loads((out / "bind_report.json").read_text())
    assert rep["n_errors"] == 0 and rep["adv_stn_src_hop"]["verdict"] == "ADVISORY"
    assert "bind: ADV_STN_SRC_HOP WARN ADV-STN-SRC-HOP t1" in capsys.readouterr().out


def test_non_strict_bind_does_not_call_it(tiny, monkeypatch):
    pf, out = tiny
    seen = _fake(monkeypatch, "flag")
    assert bind.main(["bind", str(pf), "--out", str(out), "--mem", "4"]) == 0
    assert seen == [] and "adv_stn_src_hop" not in json.loads((out / "bind_report.json").read_text())
