"""R42 12-10: every freeze / thaw is logged with the unit ids, the time and the reason (freeze.log)"""
import ot_fairshare as F


def test_freeze_and_thaw_are_logged_with_units_and_reason(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "FREEZE_LOG", str(tmp_path / "freeze.log"))
    monkeypatch.setattr(F, "mem_avail_gb", lambda: 123.4)
    calls = []
    monkeypatch.setattr(F, "sh", lambda *a, **k: calls.append(a))
    j = dict(key="k1", units=["oth-ubuntu-1-2", "oth-ubuntu-3-4"], containers=["dpkit-x-1"], threads=8, mem=5e9)
    F.set_job(j, True, "cpu cap 192 thr, rotated")
    F.set_job(j, False, "resume: kept by the plan")
    rows = (tmp_path / "freeze.log").read_text().splitlines()
    assert len(rows) == 2 and " FREEZE key=k1 units=oth-ubuntu-1-2,oth-ubuntu-3-4 containers=dpkit-x-1 " in rows[0] and "reason=cpu cap 192 thr, rotated" in rows[0]
    assert " THAW key=k1 " in rows[1] and "avail_gb=123" in rows[1] and "mem_gb=5.0" in rows[1]
    assert len(calls) == 6          # 2 freezes + 1 pause, then 1 unpause + 2 thaws


def test_a_log_failure_never_blocks_the_freeze(monkeypatch):
    monkeypatch.setattr(F, "FREEZE_LOG", "/nonexistent/dir/freeze.log")
    monkeypatch.setattr(F, "mem_avail_gb", lambda: 1)
    calls = []
    monkeypatch.setattr(F, "sh", lambda *a, **k: calls.append(a))
    F.set_job(dict(key="k", units=["u1"], containers=[], threads=1, mem=0), True, "x")
    assert len(calls) == 1
