"""a planned restart keeps paused jobs paused; the marker works once and only when fresh"""
import os
import time
import ot_fairshare as F


def test_marker(tmp_path, monkeypatch):
    m = tmp_path / "keep-paused"
    monkeypatch.setattr(F, "KEEP", str(m))
    assert not F.keep_paused()
    m.write_text("")
    assert F.keep_paused() and not m.exists()
    m.write_text("")
    assert not F.keep_paused(now=time.time() + 600) and not m.exists()
