"""ot_kill_ledger: every stop leaves who / why / when; ot-heavy-stop records before it stops"""
import importlib.machinery
import importlib.util
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ot_kill_ledger as KL  # noqa: E402


def test_record_find_and_classes(tmp_path, capsys):
    p = str(tmp_path / "l.jsonl")
    r = KL.record(who="noprog_watchdog", why="no 2 % fall of GRT overflow in 6 h", unit="oth-ubuntu-1-2", target="/srv/k/gen/t", tool="ot-heavy-stop", path=p, now=1000.0)
    assert r["cls"] == "design" and r["who"] == "noprog_watchdog" and r["host"] and r["caller"]
    out = capsys.readouterr().out
    assert out.startswith(KL.MARK) and KL.parse_marks("x\n" + out)[0]["unit"] == "oth-ubuntu-1-2"
    r2 = KL.record(unit="oth-ubuntu-3-4", path=p, echo=False, now=2000.0)                     # nobody named, no reason: recorded as such
    assert r2["why"] == "unspecified" and r2["cls"] == "unknown" and (r2["who"].startswith("unnamed") or r2["who"])
    assert KL.find(unit="oth-ubuntu-1-2", path=p)["why"].startswith("no 2 %")
    assert KL.find(target="/srv/k/gen/t/run", path=p)["unit"] == "oth-ubuntu-1-2"
    assert KL.find(unit="oth-ubuntu-9-9", path=p) is None and KL.find(unit="oth-ubuntu-1-2", since=1500, path=p) is None
    assert KL.classify("host reboot") == "infra" and KL.classify("hung 2h17") == "hang" and KL.classify("x", "drain") == "drain"
    assert "stopped by noprog_watchdog" in KL.one_line(r)


def load_stop():
    loader = importlib.machinery.SourceFileLoader("ot_heavy_stop_t", str(HERE / "ot-heavy-stop"))
    spec = importlib.util.spec_from_loader("ot_heavy_stop_t", loader)
    m = importlib.util.module_from_spec(spec)
    loader.exec_module(m)
    return m


def test_ot_heavy_stop_records_who_and_why_before_stopping(tmp_path, monkeypatch, capsys):
    m = load_stop()
    led = tmp_path / "ot-kill-ledger.jsonl"
    monkeypatch.setattr(m.KL, "LEDGER", str(led))
    order = []
    monkeypatch.setattr(m, "sh", lambda *a, **k: "")
    monkeypatch.setattr(m, "units", lambda: ["oth-ubuntu-7-8"])
    monkeypatch.setattr(m, "scope_pids", lambda u: [4242])
    monkeypatch.setattr(m, "proc_text", lambda p: "bash run_kit.sh /srv/x/kit route")
    monkeypatch.setattr(m, "unit_tags", lambda u, pids, rows: [])
    monkeypatch.setattr(m, "stop_labelled", lambda *a, **k: ([], []))

    def fake_run(cmd, **kw):
        order.append(("stop", led.exists() and led.read_text().count("\n")))
        return type("R", (), {"returncode": 0, "stdout": "", "stderr": ""})()
    monkeypatch.setattr(m.subprocess, "run", fake_run)
    assert m.main(["--match", "/srv/x/kit", "--who", "LANE-X", "--reason", "design: DRT diverged"]) == 0
    recs = [json.loads(x) for x in led.read_text().splitlines()]
    assert len(recs) == 1 and recs[0]["unit"] == "oth-ubuntu-7-8" and recs[0]["who"] == "LANE-X" and recs[0]["cls"] == "design" and recs[0]["target"] == "/srv/x/kit"
    assert order and order[0][1] == 1                                         # the line was written BEFORE the first stop command
    assert "OT-KILL-LEDGER" in capsys.readouterr().out
    # no --reason: still recorded, as unspecified, with the caller chain
    assert m.main(["--unit", "oth-ubuntu-7-8"]) == 0
    r = json.loads(led.read_text().splitlines()[-1])
    assert r["why"] == "unspecified" and r["caller"]
    # a dry run stops nothing and records nothing
    n = len(led.read_text().splitlines())
    m.main(["--dry-run", "--unit", "oth-ubuntu-7-8"])
    assert len(led.read_text().splitlines()) == n
