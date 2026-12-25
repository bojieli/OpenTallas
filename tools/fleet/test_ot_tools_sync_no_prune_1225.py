"""DELETION STOP 12-25: a switch must not remove old versions unless somebody sets OT_RT_KEEP by hand."""
import importlib.util
import os
from importlib.machinery import SourceFileLoader
from pathlib import Path


def load(monkeypatch, tmp_path, keep=None):
    monkeypatch.setenv("MQ_HOME", str(tmp_path / "mq"))
    monkeypatch.delenv("OT_RT_KEEP", raising=False)
    if keep is not None:
        monkeypatch.setenv("OT_RT_KEEP", keep)
    ld = SourceFileLoader("ots_np", str(Path(__file__).with_name("ot-tools-sync")))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("ots_np", ld))
    ld.exec_module(m)
    return m


def snaps(root):
    for i in range(6):
        d = root / f"{i:012x}"
        d.mkdir(parents=True)
        os.utime(d, (1e9 + i, 1e9 + i))
    return root


def test_nothing_is_removed_by_default(monkeypatch, tmp_path):
    m = load(monkeypatch, tmp_path)
    assert m.KEEP == 0
    root, gone = snaps(tmp_path / "rt"), []
    assert m.prune_snapshots(root, text="", rm=gone.append) == [] and not gone and len(list(root.iterdir())) == 6


def test_set_by_hand_it_still_works(monkeypatch, tmp_path):
    m = load(monkeypatch, tmp_path, keep="3")
    monkeypatch.setattr(m, "refs_text", lambda *a, **k: "")
    monkeypatch.setattr(m, "live_reference_text", lambda *a, **k: "")
    root, gone = snaps(tmp_path / "rt"), []
    m.prune_snapshots(root, text="", rm=gone.append)
    assert [d.name for d in gone] == [f"{i:012x}" for i in (2, 1, 0)]


def test_a_switch_asks_before_it_scans_the_hosts():
    s = Path(__file__).with_name("ot-tools-sync").read_text()
    assert "if prune_allowed(notes) and KEEP > 0:" in s
