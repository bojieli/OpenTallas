"""FLEET-HEALTH 12-05: an export without a DEF is not queued (it died NOT-RUN on every run)."""
import merged_drc_queue as q


def test_has_def(tmp_path):
    assert not q.has_def(str(tmp_path))
    (tmp_path / "6_final.def.zst").write_bytes(b"x")
    assert q.has_def(str(tmp_path))


def test_pending_skips_export_without_def(tmp_path, monkeypatch):
    monkeypatch.setattr(q.G, "mgd_needed", lambda s, since: True)
    monkeypatch.setattr(q, "retry_ready", lambda u, rows, units: True)
    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    (tmp_path / "b" / "6_final.def").write_text("x")
    units = [dict(die="d", element=n, dir=str(tmp_path / n), odb_sha=n * 8, record="", signoff={}) for n in "ab"]
    assert [u["element"] for u in q.pending(units, [])] == ["b"]
