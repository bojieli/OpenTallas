"""FLOW-SPEED 11-30: the tick memos (flow canary config once per tick, kit_wave.json once per version, a runtime snapshot's file list once)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import autopilot as A  # noqa: E402
import kit_wave as KW  # noqa: E402


def test_canary_config_is_read_once_inside_a_tick_only(monkeypatch):
    calls = []
    monkeypatch.setattr(A, "REPO_FILES", None)
    monkeypatch.setattr(A, "sh", lambda argv, **k: calls.append(argv) or (0, json.dumps({"watch": ["a"], "watch_exclude": ["b"]}), ""))
    monkeypatch.setattr(A, "TICK_REPO_MEMO", {})
    assert A.flow_watch() == ["a"] and A.flow_exclude() == ["b"] and A.flow_plans() == {} and len(calls) == 1
    A.read_repo("docs/x"), A.read_repo("docs/x")
    assert len(calls) == 3                                          # every other file is read each time
    monkeypatch.setattr(A, "TICK_REPO_MEMO", None)
    A.flow_watch(), A.flow_watch()
    assert len(calls) == 5


def test_a_failed_read_is_not_remembered(monkeypatch):
    answers = [(1, "", "busy"), (0, '{"watch": ["a"]}', "")]
    monkeypatch.setattr(A, "REPO_FILES", None)
    monkeypatch.setattr(A, "sh", lambda argv, **k: answers.pop(0))
    monkeypatch.setattr(A, "TICK_REPO_MEMO", {})
    assert A.flow_watch() is None and A.flow_watch() == ["a"]


def test_stops_off_follows_a_changed_config(tmp_path, monkeypatch):
    monkeypatch.setattr(A, "AP_DIR", tmp_path)
    monkeypatch.setattr(A, "_STOPS_CFG", {})
    assert A.stops_off_for("s81") is False                          # no config
    (tmp_path / "kit_wave.json").write_text(json.dumps({"stops_off": True}))
    assert A.stops_off_for("s81") is True and A.stops_off_for("s81") is True
    new = tmp_path / "new.json"
    new.write_text(json.dumps({"stops_off": False}))
    new.replace(tmp_path / "kit_wave.json")
    assert A.stops_off_for("s81") is False


def test_only_a_runtime_snapshot_keeps_its_file_list(tmp_path, monkeypatch):
    monkeypatch.setattr(KW, "_EXEC_FILES", {})
    for root, kept in ((tmp_path / "rt" / ("a" * 12), True), (tmp_path / "checkout", False)):
        (root / "tools/die_plan").mkdir(parents=True)
        (root / "tools/die_plan/one.tcl").write_text("#\n")
        assert [p.name for p in KW.exec_tools_files(root)] == ["one.tcl"]
        (root / "tools/die_plan/two.tcl").write_text("#\n")
        assert [p.name for p in KW.exec_tools_files(root)] == (["one.tcl"] if kept else ["one.tcl", "two.tcl"])
