"""GEN-LINT-JOIN 12-24: kit_gen_lint --mark-pending / --join-pending and rtl_lint.gen_lint_state."""
import json
import sys
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_gen_lint as GL  # noqa: E402
import rtl_lint  # noqa: E402


@pytest.fixture
def kd(tmp_path):
    (tmp_path / "rtl").mkdir()
    (tmp_path / "rtl" / "a.sv").write_text("module a; endmodule\n")
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = a\nexport VERILOG_FILES = /work/rtl/a.sv\n")
    return tmp_path


def rec(v="PASS"):
    return dict(schema="x", kit="", verdict=v, checks={}, issues=[] if v == "PASS" else ["bad"])


def test_mark_pending_writes_the_hash_and_drops_an_older_verdict(kd):
    (kd / "gen_lint.json").write_text(json.dumps(dict(verdict="PASS", rtl_hash=rtl_lint.rtl_hash(kd))))
    GL.mark_pending(kd)
    p = json.loads((kd / "LINT_PENDING").read_text())
    assert p["state"] == "queued" and p["rtl_hash"] == rtl_lint.rtl_hash(kd) and not (kd / "gen_lint.json").exists()
    assert rtl_lint.gen_lint_state(kd)[0] == 2


def test_join_pending_pass_writes_the_verdict_with_the_hash_before_the_marker_goes(kd, monkeypatch):
    GL.mark_pending(kd)
    seen = {}

    def lint(*a, **k):
        seen["state"] = json.loads((kd / "LINT_PENDING").read_text())["state"]
        return rec()
    monkeypatch.setattr(GL, "lint", lint)
    out = GL.join_pending(kd)
    assert seen["state"] == "running" or (kd / "gen_lint.json").exists()
    assert out["verdict"] == "PASS" and not (kd / "LINT_PENDING").exists() and not (kd / "FAIL_PREFLOOR").exists()
    assert rtl_lint.gen_lint_state(kd)[0] == 0 and json.loads((kd / "gen_lint.json").read_text())["rtl_hash"] == rtl_lint.rtl_hash(kd)


def test_join_pending_fail_marks_the_kit(kd, monkeypatch):
    GL.mark_pending(kd)
    monkeypatch.setattr(GL, "lint", lambda *a, **k: rec("FAIL"))
    GL.join_pending(kd)
    assert "FAIL_PREFLOOR gen_lint" in (kd / "FAIL_PREFLOOR").read_text() and rtl_lint.gen_lint_state(kd)[0] == 1 and not (kd / "LINT_PENDING").exists()


def test_a_crashed_lint_is_a_fail_verdict_not_a_pass(kd, monkeypatch):
    GL.mark_pending(kd)

    def boom(*a, **k):
        raise RuntimeError("yosys vanished")
    monkeypatch.setattr(GL, "lint", boom)
    out = GL.join_pending(kd)
    assert out["verdict"] == "FAIL" and "yosys vanished" in out["issues"][0] and rtl_lint.gen_lint_state(kd)[0] == 1


def test_rtl_that_changes_while_the_lint_runs_is_a_fail(kd, monkeypatch):
    GL.mark_pending(kd)

    def lint(*a, **k):
        (kd / "rtl" / "a.sv").write_text("module a; wire x; endmodule\n")
        return rec()
    monkeypatch.setattr(GL, "lint", lint)
    assert GL.join_pending(kd)["verdict"] == "FAIL"


def test_the_heartbeat_keeps_a_running_lint_alive(kd, monkeypatch):
    GL.mark_pending(kd)
    monkeypatch.setattr(GL, "HEARTBEAT_S", 0.05)
    beats = []

    def lint(*a, **k):
        time.sleep(0.4)
        beats.append(json.loads((kd / "LINT_PENDING").read_text()))
        return rec()
    monkeypatch.setattr(GL, "lint", lint)
    GL.join_pending(kd)
    assert beats[0]["state"] == "running" and beats[0]["beat"] > time.time() - 5


def test_state_rules(kd):
    h = rtl_lint.rtl_hash(kd)
    now = time.time()
    P = kd / "LINT_PENDING"
    assert rtl_lint.gen_lint_state(kd)[0] == 1                                      # nothing
    P.write_text(json.dumps(dict(state="running", rtl_hash=h, beat=now - 700)))
    assert rtl_lint.gen_lint_state(kd)[0] == 1                                      # dead
    P.write_text(json.dumps(dict(state="running", rtl_hash=h, beat=now - 100)))
    assert rtl_lint.gen_lint_state(kd)[0] == 2
    P.write_text(json.dumps(dict(state="queued", rtl_hash=h, marked=now - 5 * 3600)))
    assert rtl_lint.gen_lint_state(kd)[0] == 1                                      # queued too long
    P.write_text(json.dumps(dict(state="queued", rtl_hash=h, marked=now - 3600)))
    assert rtl_lint.gen_lint_state(kd)[0] == 2
    P.write_text(json.dumps(dict(state="queued", rtl_hash="0" * 64, marked=now)))
    assert rtl_lint.gen_lint_state(kd)[0] == 1                                      # pending for other RTL
    P.write_text("{not json")
    assert rtl_lint.gen_lint_state(kd)[0] == 1
    P.unlink()
    (kd / "gen_lint.json").write_text(json.dumps(dict(verdict="PASS", rtl_hash=h)))
    assert rtl_lint.gen_lint_state(kd)[0] == 0
    (kd / "gen_lint.json").write_text(json.dumps(dict(verdict="PASS")))
    assert rtl_lint.gen_lint_state(kd)[0] == 1                                      # no hash
    (kd / "gen_lint.json").write_text(json.dumps(dict(verdict="PASS", rtl_hash="2" * 64)))
    assert rtl_lint.gen_lint_state(kd)[0] == 1                                      # other RTL
    (kd / "gen_lint.json").write_text(json.dumps(dict(verdict="FAIL", rtl_hash=h)))
    assert rtl_lint.gen_lint_state(kd)[0] == 1


def test_the_plain_gen_lint_run_also_writes_the_hash(kd, monkeypatch):
    monkeypatch.setattr(GL, "lint", lambda *a, **k: dict(rec(), kit=str(kd), checks={}))
    assert GL.main([str(kd), "--no-yosys"]) == 0
    assert json.loads((kd / "gen_lint.json").read_text())["rtl_hash"] == rtl_lint.rtl_hash(kd)


def test_a_change_of_config_mk_alone_changes_the_rtl_hash_and_the_old_pass_no_longer_counts(tmp_path):
    """PR-REVIEW-4: defines / parameters live in config.mk; a PASS for other defines is not a PASS for this kit"""
    (tmp_path / "rtl").mkdir()
    (tmp_path / "rtl" / "a.sv").write_text("module a; endmodule\n")
    cfg = tmp_path / "config.mk"
    cfg.write_text("export DESIGN_NAME = a\nexport VERILOG_FILES = /work/rtl/a.sv\n")
    h = rtl_lint.rtl_hash(tmp_path)
    (tmp_path / "gen_lint.json").write_text(json.dumps(dict(verdict="PASS", issues=[], rtl_hash=h)))
    assert rtl_lint.gen_lint_state(tmp_path)[0] == 0
    cfg.write_text("export DESIGN_NAME = a\nexport VERILOG_FILES = /work/rtl/a.sv\nexport VERILOG_DEFINES = -DX\n")
    assert rtl_lint.rtl_hash(tmp_path) != h and rtl_lint.gen_lint_state(tmp_path)[0] != 0
