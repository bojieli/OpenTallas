import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import autopilot as AP  # noqa: E402


def test_kit_on_its_gen_host_is_not_lost(monkeypatch):
    j = dict(runner="/nope/run_kit.sh", path="/nope/kit", host="epyc10")
    monkeypatch.setattr(AP, "sh", lambda *a, **k: (0, "", ""))
    assert AP.kit_lost(j) == ""
    monkeypatch.setattr(AP, "sh", lambda *a, **k: (255, "", "ssh: unreachable"))
    assert AP.kit_lost(j) == ""
    monkeypatch.setattr(AP, "sh", lambda *a, **k: (1, "", ""))
    assert "and on epyc10" in AP.kit_lost(j)
    assert "missing on the hub" in AP.kit_lost(dict(j, host="localhost"))


def test_requeue_waits_for_classification_then_submits_once(tmp_path, monkeypatch):
    monkeypatch.setattr(AP, "AP_DIR", tmp_path)
    monkeypatch.setattr(AP, "DRY", False)
    monkeypatch.setattr(AP, "hub_procs", lambda p: [])
    monkeypatch.setattr(AP, "save_state", lambda st: None)
    got = []
    monkeypatch.setattr(AP, "submit", lambda st, j, note="": got.append(j["id"]))
    st = {"jobs": {"a": dict(id="a", path="/k/a", status="RUNNING"), "b": dict(id="b", path="/k/b", status="DONE-CRASH")}}
    (tmp_path / "requeue_once.txt").write_text("a\nb\n")
    AP.requeue_pass(st)
    assert got == ["b"] and (tmp_path / "requeue_once.txt").read_text() == "a\n"
