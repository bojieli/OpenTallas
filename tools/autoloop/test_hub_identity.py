"""COORD-MOVE 12-06: autoloop / physloop on a hub that is not intel2: intel2 is remote, units still running there are alive"""
import importlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "autopilot"))
sys.path.insert(0, os.path.join(HERE, "..", "physloop"))
import foreign_drivers as FD  # noqa: E402


class R:
    def __init__(self, rc=0, out=""):
        self.returncode, self.stdout, self.stderr = rc, out, ""


def _registry(tmp_path, monkeypatch, alive):
    monkeypatch.setenv("AP_FOREIGN_DRIVER_HOSTS", "intel2")
    monkeypatch.setenv("AP_FOREIGN_DRIVER_DIR", str(tmp_path))
    (tmp_path / "intel2.json").write_text(json.dumps({"host": "intel2", "t_list": time.time(), "alive": {u: [] for u in alive}}))
    FD._CACHE.clear()


def test_enqueue_reads_old_hub_units_and_clients(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_HUB_NAME", "rtx")
    import autoloop_enqueue as Q
    _registry(tmp_path, monkeypatch, ["al-x-1", "algate-kv-1"])
    calls = []
    monkeypatch.setattr(Q.subprocess, "run", lambda cmd, **kw: calls.append(cmd) or R(3, "inactive\n"))
    assert Q.remote_unit_active("intel2", "al-x-1") is True and not calls            # alive there: no local probe says otherwise
    assert Q.unit_active("algate-kv-1") is True and not calls
    assert Q.remote_unit_active("intel2", "al-gone-2") is False
    assert calls[-1][0] == "ssh" and "intel2" in calls[-1]                            # intel2 is a remote host from this hub
    assert Q.remote_unit_active("rtx", "al-gone-2") is False and calls[-1][0] == "systemctl"
    calls.clear()
    monkeypatch.setattr(Q.subprocess, "run", lambda cmd, **kw: calls.append(cmd) or R(0, "python3 kit_wave.py run-item /a\n" if cmd[0] == "ps" else "ot-run --dir /b -- x\n"))
    got = Q.hub_clients()
    assert any("run-item /a" in x for x in got) and any("--dir /b" in x for x in got)   # this machine's clients AND the old hub's
    monkeypatch.setattr(Q.subprocess, "run", lambda cmd, **kw: R(0, "x\n") if cmd[0] == "ps" else R(255, ""))
    assert Q.hub_clients() is None                                                      # the old hub does not answer: cannot tell
    FD._CACHE.clear()


def test_off_on_the_old_hub(monkeypatch):
    monkeypatch.setenv("OT_HUB_NAME", "intel2")
    monkeypatch.setenv("AP_FOREIGN_DRIVER_HOSTS", "")
    import autoloop_enqueue as Q
    calls = []
    monkeypatch.setattr(Q.subprocess, "run", lambda cmd, **kw: calls.append(cmd) or R(3, "inactive\n"))
    assert Q.remote_unit_active("intel2", "al-x-1") is False and calls[-1][0] == "systemctl"
    monkeypatch.setattr(Q.subprocess, "run", lambda cmd, **kw: calls.append(cmd) or R(0, "ot-run a\n"))
    n = len(calls)
    assert Q.hub_clients() == ["ot-run a"] and len(calls) == n + 1


def test_autoloop_and_adopt_treat_intel2_as_remote_from_a_hub_elsewhere(monkeypatch):
    monkeypatch.setenv("OT_HUB_NAME", "rtx")
    monkeypatch.setenv("AP_FOREIGN_DRIVER_HOSTS", "")
    import autoloop as A
    A = importlib.reload(A)
    assert A.HUB == "rtx" and A.HUB_BUILD == "intel2"
    assert A.otrun_argv("/t", 8, 2)[A.otrun_argv("/t", 8, 2).index("--hosts") + 1] == "intel2"      # never --hosts rtx
    assert A.remote("intel2") and not A.remote("rtx") and not A.remote("localhost")
    import adopt as D
    calls = []
    monkeypatch.setattr(D.subprocess, "run", lambda argv, **kw: calls.append(argv) or R())
    D.sh_host("intel2", "true")
    assert calls[-1][0] == "ssh"
    D.sh_host("", "true")
    assert calls[-1] == ["bash", "-c", "true"]
    monkeypatch.setenv("OT_HUB_NAME", "intel2")
    A = importlib.reload(A)
    assert A.HUB == "intel2" and A.HUB_BUILD == "intel2" and not A.remote("intel2")
    D.sh_host("intel2", "true")
    assert calls[-1] == ["bash", "-c", "true"]


def test_physloop_ledger_unit_alive_on_the_old_hub(tmp_path, monkeypatch):
    import physloop_enqueue as P
    _registry(tmp_path, monkeypatch, ["pl-enq-kv-1"])
    monkeypatch.setattr(P.subprocess, "run", lambda cmd, **kw: R(3, "inactive\n"))
    assert P.unit_active("pl-enq-kv-1") is True
    assert P.unit_active("pl-enq-kv-2") is False
    FD._CACHE.clear()
