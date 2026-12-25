"""RETIRED-HOSTS-1122 (FLOW-OPS-R2): autopilot never ssh's a retired build host; auto-resign rows on one become SKIP, not WAIT for ever."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import autopilot as AP  # noqa: E402
import auto_resign as AR  # noqa: E402


def test_rpy_and_rbash_never_ssh_a_retired_host(monkeypatch, tmp_path):
    monkeypatch.setattr(AP, "AP_DIR", tmp_path)
    (tmp_path / "kit_wave.json").write_text('{"retired_hosts":["epyc2","intel1"]}')
    calls = []
    monkeypatch.setattr(AP, "sh", lambda *a, **k: calls.append(a) or (0, "", ""))
    for h in ("epyc1", "epyc2", "epyc3", "epyc4", "epyc5", "epyc6", "intel1"):
        assert AP.rpy(h, "print(1)", {})["error"].startswith("RETIRED-HOST")
        assert AP.rbash(h, "true")[0] == 255
    assert calls == []
    AP.rpy("epyc10", "print(1)", {})
    assert calls                                   # a live host is still probed


def test_judge_skips_retired_host_rows():
    act, why = AR.judge({"die": "s81", "name": "x", "host": "epyc4"}, {"error": "RETIRED-HOST epyc4: retired build host"}, {}, {})
    assert act == "SKIP" and why.startswith("RETIRED-HOST")
    act, _ = AR.judge({"die": "s81", "name": "x", "host": "epyc7"}, {"error": "probe rc 255: timeout"}, {}, {})
    assert act == "WAIT"

def test_archive_keeps_receipt_and_skips_retired_origin_without_contacting_it(monkeypatch, tmp_path):
    monkeypatch.setattr(AP, "AP_DIR", tmp_path)
    (tmp_path / "kit_wave.json").write_text('{"retired_hosts":["epyc2"]}')

    def unexpected(*args, **kwargs):
        raise AssertionError("retired origin must not be probed or relocated")

    monkeypatch.setattr(AP, "save_state", lambda st: None)
    monkeypatch.setattr(AP, "log", lambda msg: None)
    monkeypatch.setattr(AP, "resolve_provenance", unexpected)
    monkeypatch.setattr(AP, "rpy", unexpected)
    receipt = {"verdict": "SIGNED", "tt_wns": 78.78}
    job = {"id": "953e3d03dbab", "status": "SIGNED", "host": "epyc2", "probe": "epyc2",
           "archive_retry_at": 9e10, "die": "s81_head", "type": "hd_ctl_n", "signoff": receipt}
    AP.archive({"jobs": {job["id"]: job}}, job)
    assert job["status"] == "SIGNED-NOT-ARCHIVED"
    assert job["signoff"] == receipt
    assert "local archive origin retired: epyc2" in job["history"][-1][2]
