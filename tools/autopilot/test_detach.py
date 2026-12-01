"""S81-BIND 11-30: background jobs started by a oneshot service run in their own unit and are tracked by unit state."""
import subprocess

import detach
import ot_build_hub as H
from test_ot_build_hub import CFG, fleet  # noqa: F401  (fixture)


class R:
    def __init__(self, rc=0, out="", err=""):
        self.returncode, self.stdout, self.stderr = rc, out, err


def test_in_service():
    pre = "0::/user.slice/user-1000.slice/user@1000.service/"
    assert detach.in_service(pre + "app.slice/autopilot.service\n", env={})
    assert not detach.in_service("0::/user.slice/user-1000.slice/session-3.scope\n", env={})
    assert not detach.in_service(pre + "app.slice/tmux.scope\n", env={})
    assert not detach.in_service(env={"PYTEST_CURRENT_TEST": "x"})


def test_popen_in_service_uses_its_own_unit(tmp_path):
    calls = []

    def run(argv, **kw):
        calls.append(argv)
        return R(out="77\n") if argv[0] == "systemctl" else R()
    log = tmp_path / "l"
    with open(log, "w") as f:
        p = detach.Popen(["python3", "x.py", "a$b"], unit="u1", run=run, service=True, stdout=f,
                         env={"OT_LANE": "L", "SECRET": "s", "KW_LOCK_HELD": "1"}, start_new_session=True)
    c = calls[0]
    assert (p.unit, p.pid) == ("u1", 77) and c[0] == "systemd-run" and "--unit=u1" in c
    assert f"--property=StandardOutput=append:{log}" in c and "--setenv=OT_LANE=L" in c
    assert not any("SECRET" in a or "KW_LOCK_HELD" in a for a in c) and c[-1] == "a$$b"


def test_popen_reports_a_refused_unit():
    try:
        detach.Popen(["x"], unit="u", run=lambda a, **k: R(1, err="exists"), service=True)
    except OSError as e:
        assert "exists" in str(e)
    else:
        raise AssertionError("no OSError")


def test_popen_outside_a_service_is_popen():
    p = detach.Popen(["true"], service=False)
    assert isinstance(p, subprocess.Popen) and p.wait() == 0


def test_unit_alive():
    assert detach.unit_alive("u", run=lambda a, **k: R(0, "active\n"))
    assert detach.unit_alive("u", run=lambda a, **k: R(3, "activating\n"))
    assert not detach.unit_alive("u", run=lambda a, **k: R(3, "inactive\n"))
    assert not detach.unit_alive("u", run=lambda a, **k: R(3, "failed\n"))
    assert detach.unit_alive("u", run=lambda a, **k: R(1, ""))                         # bus error: never a duplicate


def test_wave_rebind_runs_in_a_unit_and_follows_it(fleet, monkeypatch):  # noqa: F811
    st, live, started = {}, {"v": True}, []

    def spawn(cmd, unit=None, **kw):
        started.append(unit)
        kw["stdout"].write(fleet.eff(0))
        return detach.Unit(unit, 5)
    monkeypatch.setattr(H.detach, "Popen", spawn)
    monkeypatch.setattr(H.detach, "unit_alive", lambda u: live["v"])
    monkeypatch.setattr(H, "_alive", lambda pid: False)                                # the pid says nothing: the unit decides
    r = H.wave_rebind(CFG, "kv", st, now=10, run=fleet.run)
    assert r["state"] == "STARTED" and r["unit"] == "ot-autobind-kv" and started == ["ot-autobind-kv"]
    assert H.wave_rebind(CFG, "kv", st, now=20, run=fleet.run)["state"] == "RUNNING" and len(started) == 1
    live["v"], fleet.stale = False, False
    assert H.wave_rebind(CFG, "kv", st, now=30, run=fleet.run)["state"] == "FRESH"


def test_wave_rebind_does_not_duplicate_a_live_unit_the_state_lost(fleet, monkeypatch):  # noqa: F811
    st, live = {}, {"v": True}
    monkeypatch.setattr(H.detach, "in_service", lambda *a, **k: True)
    monkeypatch.setattr(H.detach, "unit_alive", lambda u: live["v"])
    monkeypatch.setattr(H.detach, "Popen", lambda *a, **k: (_ for _ in ()).throw(AssertionError("started a duplicate")))
    r = H.wave_rebind(CFG, "kv", st, now=10, run=fleet.run)
    assert r["state"] == "RUNNING" and r["superseded"]
    live["v"], fleet.stale = False, False
    assert H.wave_rebind(CFG, "kv", st, now=20, run=fleet.run)["state"] == "FRESH"
