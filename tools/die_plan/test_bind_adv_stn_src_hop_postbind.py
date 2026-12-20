"""ADV-STN-SRC-HOP post-bind call (KV-PV-REBUILD): bind.cmd_bind calls adv_stn_src_hop.postbind in a strict full bind with no errors, BEFORE the
error attribution and the one final bind_report.json write.  Runs the real strict bind of examples/bind_tiny (needs Yosys, like test_bind.py).
Most tests inject the verdict (the injected findings fails only when the post-bind call really switched the gate on); one runs the REAL findings."""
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
import bind_stream  # noqa: E402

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
    for k in ("OT_ADV_STN_SRC_HOP_POSTBIND", "OT_ADV_STN_SRC_HOP_GATE", "OT_BIND_ONLY_TYPES"):
        monkeypatch.delenv(k, raising=False)
    assert bind.main(["elab", str(pf), "--out", str(out), "--mem", "4"]) == 0
    return pf, out


def _strict(pf, out, *extra):
    return bind.main(["bind", str(pf), "--out", str(out), "--mem", "4", "--strict", *extra])


def _rep(out):
    return json.loads((out / "bind_report.json").read_text())


def _fake(monkeypatch, verdict, typ="t1", out=None):
    """findings that FAIL only when the post-bind call really switched the gate on; records (gate, require_bind, bind_out, report-on-disk?)"""
    seen = []

    def findings(raw, plan_path, tree=None, bind_out=None, **kw):
        seen.append((S.gate_on(), kw.get("require_bind"), bind_out, (Path(bind_out) / "bind_report.json").exists(), kw.get("bind_types") is not None))
        bad = [f"{'FAIL' if S.gate_on() else 'WARN'} ADV-STN-SRC-HOP {typ}: bus:x station 0; FLAG 999 um"] if verdict == "flag" else []
        return bad + ["WARN ADV-STN-SRC-HOP summary: x"]
    monkeypatch.setattr(S, "findings", findings)
    return seen


def _finishes(monkeypatch):
    calls = []
    real = bind_stream.finish

    def finish(ctx, errors, refused=None):
        calls.append(list(errors))
        return real(ctx, errors, refused=refused)
    monkeypatch.setattr(bind_stream, "finish", finish)
    return calls


def test_clean_strict_bind_decides_before_the_report_is_written(tiny, monkeypatch, capsys):
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "gate")                                   # the gate is an explicit opt-in
    pf, out = tiny
    seen = _fake(monkeypatch, "clean")
    assert _strict(pf, out) == 0
    assert seen == [(True, True, str(out), False, True)]            # once, gate on, this bind's out, NO bind_report.json on disk yet, types passed in
    rep = _rep(out)
    assert rep["n_errors"] == 0 and rep["adv_stn_src_hop"]["verdict"] == "PASS" and rep["adv_stn_src_hop"]["receipt"] == str(out / "adv_stn_src_hop.json")
    assert json.loads((out / "adv_stn_src_hop.json").read_text())["verdict"] == "PASS"
    topo = json.loads((out / "native_topology.json").read_text())
    assert not topo.get("partial")
    assert "bind: ADV_STN_SRC_HOP WARN ADV-STN-SRC-HOP summary" in capsys.readouterr().out


def test_real_findings_through_cmd_bind(tiny, monkeypatch, capsys):
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "gate")                                   # the gate is an explicit opt-in
    pf, out = tiny
    assert _strict(pf, out) == 0                                     # NOT injected: the real check on the real bind out
    rec = json.loads((out / "adv_stn_src_hop.json").read_text())
    assert rec["verdict"] == "PASS" and rec["mode"] == "gate" and rec["n_fail"] == 0
    assert any("summary" in x for x in rec["lines"]) and _rep(out)["adv_stn_src_hop"]["verdict"] == "PASS"
    assert "bind: ADV_STN_SRC_HOP " in capsys.readouterr().out


def test_a_flag_naming_no_bound_type_refuses_every_type(tiny, monkeypatch, capsys):
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "gate")                                   # the gate is an explicit opt-in
    pf, out = tiny
    _fake(monkeypatch, "flag", typ="not_a_type")
    assert _strict(pf, out) == 1
    rep = _rep(out)
    assert rep["n_errors"] >= 1 and any(e.startswith("ADV_STN_SRC_HOP not_a_type: bus:x") for e in rep["errors"]) and rep["adv_stn_src_hop"]["verdict"] == "FAIL"
    assert not (out / "native_topology.json").exists()               # unattributed: no receipt, nothing is clean
    assert "bind: ADV_STN_SRC_HOP FAIL ADV-STN-SRC-HOP not_a_type" in capsys.readouterr().out


def test_a_flag_on_one_type_refuses_only_that_type(tiny, monkeypatch):
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "gate")                                   # the gate is an explicit opt-in
    pf, out = tiny
    _fake(monkeypatch, "flag", typ="ta")
    fin = _finishes(monkeypatch)
    assert _strict(pf, out) == 1
    topo = json.loads((out / "native_topology.json").read_text())
    assert topo["partial"] and set(topo["refused"]) == {"ta"}        # ts stays clean
    assert any(e.startswith("ADV_STN_SRC_HOP ta:") for e in _rep(out)["errors"])
    assert fin and any(e.startswith("ADV_STN_SRC_HOP ta:") for e in fin[-1])      # bind_stream.finish sees the new errors


def test_warn_opt_out_is_logged_and_lets_the_bind_pass(tiny, monkeypatch, capsys):
    pf, out = tiny
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "warn")
    seen = _fake(monkeypatch, "flag", typ="ta")
    assert _strict(pf, out) == 0
    rep = _rep(out)
    assert rep["n_errors"] == 0 and rep["adv_stn_src_hop"]["verdict"] == "ADVISORY" and seen[0][0] is False
    txt = capsys.readouterr().out
    assert "OPT-OUT (OT_ADV_STN_SRC_HOP_POSTBIND=warn)" in txt and "bind: ADV_STN_SRC_HOP WARN ADV-STN-SRC-HOP ta" in txt
    assert not json.loads((out / "native_topology.json").read_text()).get("partial")


def test_off_opt_out_is_logged(tiny, monkeypatch, capsys):
    pf, out = tiny
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "off")
    seen = _fake(monkeypatch, "flag")
    assert _strict(pf, out) == 0 and seen == []
    assert "post-bind check OFF (OT_ADV_STN_SRC_HOP_POSTBIND=off)" in capsys.readouterr().out
    assert _rep(out)["adv_stn_src_hop"]["verdict"] == "OFF"


def test_non_strict_bind_does_not_call_it_and_says_why(tiny, monkeypatch, capsys):
    pf, out = tiny
    seen = _fake(monkeypatch, "flag")
    assert bind.main(["bind", str(pf), "--out", str(out), "--mem", "4"]) == 0
    assert seen == [] and "adv_stn_src_hop" not in _rep(out) and not (out / "adv_stn_src_hop.json").exists()
    assert "post-bind check SKIPPED: not a --strict bind" in capsys.readouterr().out


def test_scoped_strict_bind_does_not_call_it_and_says_why(tiny, monkeypatch, capsys):
    pf, out = tiny
    seen = _fake(monkeypatch, "flag")
    monkeypatch.setenv("OT_BIND_ONLY_TYPES", "ta")
    _strict(pf, out)
    assert seen == [] and not (out / "adv_stn_src_hop.json").exists()      # no receipt as if checked
    assert "post-bind check SKIPPED: scoped bind" in capsys.readouterr().out


def test_a_bind_that_already_has_errors_does_not_call_it(tiny, monkeypatch, capsys):
    pf, out = tiny
    seen = _fake(monkeypatch, "flag")
    real = bind.Binder.check_types

    def check_types(self):
        real(self)
        self.errors.append("SYNTHETIC_ERROR ta: injected by the test")
    monkeypatch.setattr(bind.Binder, "check_types", check_types)
    assert _strict(pf, out) == 1
    assert seen == [] and not (out / "adv_stn_src_hop.json").exists()
    assert "post-bind check SKIPPED: the bind already has errors" in capsys.readouterr().out


def test_an_exception_in_the_check_is_a_bind_error_under_the_gate(tiny, monkeypatch):
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "gate")                                   # the gate is an explicit opt-in
    pf, out = tiny

    def boom(*a, **k):
        raise RuntimeError("boom")
    monkeypatch.setattr(S, "findings", boom)
    assert _strict(pf, out) == 1
    assert any(e.startswith("ADV_STN_SRC_HOP not checked: RuntimeError") for e in _rep(out)["errors"])


def test_postbind_itself_raising_is_a_bind_error_not_a_clean_report(tiny, monkeypatch):
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "gate")                                   # the gate is an explicit opt-in
    pf, out = tiny
    monkeypatch.setattr(S, "postbind", lambda *a, **k: (_ for _ in ()).throw(RuntimeError("dead")))
    assert _strict(pf, out) == 1
    rep = _rep(out)
    assert rep["n_errors"] == 1 and rep["errors"][0].startswith("ADV_STN_SRC_HOP not checked: RuntimeError: dead")
    monkeypatch.setenv("OT_ADV_STN_SRC_HOP_POSTBIND", "warn")                # an explicit opt-out: logged, the bind passes
    assert _strict(pf, out) == 0


def test_default_unset_env_refuses_nothing_even_with_a_flag(tiny, monkeypatch, capsys):
    pf, out = tiny
    seen = _fake(monkeypatch, "flag", typ="ta")
    assert _strict(pf, out) == 0                                     # env unset: a FLAG is logged, the bind passes
    rep = _rep(out)
    assert seen[0][0] is False and rep["n_errors"] == 0 and rep["adv_stn_src_hop"]["verdict"] == "ADVISORY" and rep["adv_stn_src_hop"]["mode"] == "warn"
    txt = capsys.readouterr().out
    assert "ADVISORY by default" in txt and "bind: ADV_STN_SRC_HOP WARN ADV-STN-SRC-HOP ta" in txt
    assert not json.loads((out / "native_topology.json").read_text()).get("partial")
    assert "ADV-STN-SRC-HOP ta" in "".join(json.loads((out / "adv_stn_src_hop.json").read_text())["lines"])      # in the receipt too


def test_default_check_that_cannot_run_is_logged_not_an_error(tiny, monkeypatch, capsys):
    pf, out = tiny
    monkeypatch.setattr(S, "postbind", lambda *a, **k: (_ for _ in ()).throw(RuntimeError("dead")))
    assert _strict(pf, out) == 0 and _rep(out)["n_errors"] == 0
    assert "post-bind check could not run (RuntimeError: dead)" in capsys.readouterr().out
