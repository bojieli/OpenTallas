"""CANCEL-SEALED (PLATEAU-ECO 12-05): an explicit cancel of a sealed client's kit is a CANCEL, never an OOM retry"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import autopilot as A

K = "/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/866fe34574/items/col_h9_r1__t1__cl49d7a23e__pv62bca836/attempt_6/gen/col_h9_r1__t1__cl49d7a23e__pv62bca836"
SIG = ("2026-12-05T08:52:01-0800 signal 15 from pid 3304722 (python3 /srv/opentallas-scratch2/claude/rt/current/tools/fleet/ot-run --cancel " + K +
       " --all-dirs --reason design; parent 3304718 (timeout 280 x)) -> ot-run pid 3206300 host localhost tag otrun-x STARTED unit oth-u "
       "dir /srv/opentallas-scratch2/claude/ot-jobs: /home/ubuntu/.local/bin/ot-job run --spec-b64 eyJ")
DONE = "2026-12-05T08:52:51-0800 --cancel '" + K + "' reason=design by pid 3304722 parent pid 3304718 (timeout)"


def test_sealed_cancel_lines_name_the_job():
    assert A.cancel_names_job(SIG, K) and A.cancel_names_job(DONE, K)
    other = K.replace("866fe34574", "485bc8164f")
    assert not A.cancel_names_job(SIG, other) and not A.cancel_names_job(DONE, other)
    assert not A.cancel_names_job(SIG, K + "x")
    assert not A.cancel_names_job(DONE.replace(K, "/srv/opentallas-scratch2/claude"), K)      # a root directory names no single job
    assert not A.cancel_names_job("2026-12-05T08:52:01-0800 signal 15 from pid 1 (kill) -> ot-run pid 2 dir /srv/x: y", K)


def test_signals_cancel_classifies_sealed_cancel(tmp_path, monkeypatch):
    p = tmp_path / "signals.log"
    p.write_text(SIG + "\n")
    monkeypatch.setattr(A, "OT_RUN_SIGNALS", p)
    import datetime
    t = datetime.datetime.strptime("2026-12-05T08:00:00-0800", "%Y-%m-%dT%H:%M:%S%z").timestamp()
    assert A.signals_cancel({"path": K, "started": t})
    assert A.signals_cancel({"path": K, "started": t + 7200}) is None                          # an older cancel does not stop a newer attempt


def test_watch_loop_kill_is_not_memory():
    rx = A.pat["oom"] if hasattr(A, "pat") else None
    src = open(A.__file__).read()
    rx = rx or re.search(r'"oom": r"(Error 137[^\n]*)",\n', src)[1]
    assert not re.search(rx, "Killed                  sleep 1")
    assert re.search(rx, "/work/x.sh: line 3: 12 Killed                  openroad -exit")
