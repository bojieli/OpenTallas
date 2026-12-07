import os
import sys
import time
import types

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import autopilot as AP  # noqa: E402


def test_sync_pushes_only_what_the_pullless_host_lacks(tmp_path, monkeypatch):
    monkeypatch.setenv("AP_ADMISSION_PUSH_HOSTS", "epyc14")
    for n in ("aaa", "bbb"):
        (tmp_path / n).mkdir()
        (tmp_path / n / "BUNDLE.json").write_text("{}")
    got = []
    run = lambda *a, **k: types.SimpleNamespace(returncode=0, stdout=str(tmp_path) + "/aaa/BUNDLE.json\n")
    out = AP.sync_admission_pullless(root=tmp_path, run=run, push=lambda d, hub=None: got.append((d.name, hub)) or True)
    assert out == {"epyc14": 1} and got == [("bbb", "epyc14")]


def test_admission_crash_is_retried_unless_a_newer_job_owns_the_kit():
    now = time.time()
    j = dict(status="DONE-CRASH", kind="admission-tools", finished=now - 60, started=now - 100, path="/k/items/x/attempt_2/gen/x")
    st = {"jobs": {"a": j}}
    assert AP.admission_retry_due(st, j, now)
    assert not AP.admission_retry_due(st, dict(j, admission_retries=3), now)
    assert not AP.admission_retry_due(st, dict(j, kind="route-make-fail"), now)
    st["jobs"]["b"] = dict(path="/k/items/x/attempt_3/gen/x", started=now - 10)
    assert not AP.admission_retry_due(st, j, now)
