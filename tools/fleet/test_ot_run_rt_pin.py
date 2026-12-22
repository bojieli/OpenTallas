"""TOOLSTALE-GATE-RT-1123 (COORD 16:3x): every ot-run unit starts with OT_TOOLSTALE_RT pinned to the rt/<sha> rt/current named at unit start, so a
TOOLSTALE / plan_gate_pre --ref-tools auto check hours later compares against that rt, not the one rt/current moved to."""
import importlib.machinery
import importlib.util
import os
import pathlib
import subprocess

HERE = pathlib.Path(__file__).resolve().parent


def load():
    loader = importlib.machinery.SourceFileLoader("ot_run_rt_pin", str(HERE / "ot-run"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
    loader.exec_module(m)
    return m


def _sh(frag, env=None):
    return subprocess.run(["bash", "-c", frag + 'echo "ENV=${OT_TOOLSTALE_RT:-}"; bash -c \'echo "CHILD=${OT_TOOLSTALE_RT:-}"\''],
                          capture_output=True, text=True, env=dict(env or {}, PATH=os.environ["PATH"]))


def test_unit_pins_the_current_rt_at_start_and_children_inherit_it(tmp_path):
    m = load()
    for sha in ("aaaa11112222", "bbbb33334444"):
        (tmp_path / sha / "tools").mkdir(parents=True)
    (tmp_path / "current").symlink_to(tmp_path / "aaaa11112222")
    m.RT_PIN_ROOTS = (str(tmp_path / "missing"), str(tmp_path))
    r = _sh(m.rt_pin_sh("otrun-x-1-2", caller=""), env={"OT_TOOLSTALE_RT": "/stale/login/value"})
    want = str((tmp_path / "aaaa11112222").resolve())
    assert f"ENV={want}" in r.stdout and f"CHILD={want}" in r.stdout
    assert m.rt_pin_line(r.stderr.strip(), "otrun-x-1-2") == (want, "current")
    assert m.rt_pin_line(r.stderr.strip(), "otrun-other") is None


def test_caller_pin_is_passed_through_unchanged(tmp_path, monkeypatch):
    m = load()
    pin = tmp_path / "cccc55556666"
    (pin / "tools").mkdir(parents=True)
    monkeypatch.setenv("OT_RT_CURRENT", "/srv/x/claude/rt/dddd77778888")     # a caller's global rt_pin is not the TOOLSTALE pin
    monkeypatch.setenv("OT_TOOLSTALE_RT", str(pin))
    r = _sh(m.rt_pin_sh("t1"))
    assert f"CHILD={pin}" in r.stdout
    assert m.rt_pin_line(r.stderr.strip(), "t1") == (str(pin), "caller")


def _host(tmp_path, m):
    """a fake job host: rt roots <tmp>/scratch2/rt and <tmp>/scratch3/rt-data, current -> aaaa11112222 under scratch2"""
    r2, r3 = tmp_path / "scratch2" / "rt", tmp_path / "scratch3" / "rt"
    (r2 / "aaaa11112222" / "tools").mkdir(parents=True)
    (r2 / "current").symlink_to(r2 / "aaaa11112222")
    (r2 / "a7d1f9b649e8" / "tools").mkdir(parents=True)               # the pinned sha lives under scratch2 on this host
    m.RT_PIN_ROOTS = (str(r2), str(r3))
    return r2, r3


def test_pin_given_under_another_root_resolves_to_the_same_sha_not_to_current(tmp_path, monkeypatch):
    """PR-REVIEW #719 harmful case: epyc7 holds a7d1f9b649e8 under scratch2, the caller named the scratch3 form: the SAME rt is used, never rt/current"""
    m = load(); r2, r3 = _host(tmp_path, m)
    monkeypatch.setenv("OT_TOOLSTALE_RT", str(r3) + "-data/a7d1f9b649e8")
    r = _sh(m.rt_pin_sh("t1"))
    assert f"CHILD={r2}/a7d1f9b649e8" in r.stdout and r.returncode == 0
    assert m.rt_pin_line(r.stderr.strip(), "t1") == (f"{r2}/a7d1f9b649e8", "caller-root")


def test_pin_found_nowhere_stops_the_unit_with_its_own_exit_code(tmp_path, monkeypatch):
    m = load(); _host(tmp_path, m)
    monkeypatch.setenv("OT_TOOLSTALE_RT", str(tmp_path / "scratch3" / "rt" / "93dbd9a5e38e"))
    monkeypatch.delenv("OT_RUN_RT_FALLBACK", raising=False)
    r = subprocess.run(["bash", "-c", m.rt_pin_sh("t1") + "echo AFTER-PIN"], capture_output=True, text=True, env={"PATH": os.environ["PATH"]})
    assert r.returncode == m.RT_PIN_EXIT == 97 and "AFTER-PIN" not in r.stdout          # the command after the pin never runs
    assert "OT_RUN_RTPIN-NOTFOUND t1" in r.stderr and "93dbd9a5e38e" in r.stderr and "OT_RUN_RTPIN t1" not in r.stderr
    assert "aaaa11112222" not in r.stdout + r.stderr                                    # rt/current was NOT substituted


def test_current_only_with_the_explicit_switch_and_the_record_names_both(tmp_path, monkeypatch):
    m = load(); r2, r3 = _host(tmp_path, m)
    pin = str(tmp_path / "scratch3" / "rt" / "93dbd9a5e38e")
    monkeypatch.setenv("OT_TOOLSTALE_RT", pin)
    monkeypatch.setenv("OT_RUN_RT_FALLBACK", "current")
    r = _sh(m.rt_pin_sh("t1"))
    want = str((r2 / "aaaa11112222").resolve())
    assert r.returncode == 0 and f"CHILD={want}" in r.stdout
    assert f"OT_RUN_RTPIN-FALLBACK t1 requested={pin} used={want}" in r.stderr
    monkeypatch.setenv("OT_RUN_RT_FALLBACK", "yes")                                     # anything but 'current' is not the switch
    assert _sh(m.rt_pin_sh("t1")).returncode == m.RT_PIN_EXIT


def test_client_turns_the_lines_into_a_refusal_and_a_status_record():
    s = (HERE / "ot-run").read_text()
    assert 'state["refused"] = (f"the pinned rt' in s and "RT_PIN_EXIT" in s and 'rt_pin_requested=_req' in s


def test_no_rt_leaves_it_unset_and_never_fails(tmp_path):
    m = load()
    m.RT_PIN_ROOTS = (str(tmp_path),)
    r = _sh(m.rt_pin_sh("t2", caller=""))
    assert r.returncode == 0 and "CHILD=\n" in r.stdout and r.stderr == ""


def test_remote_command_carries_the_pin_before_ot_heavy(monkeypatch):
    m = load()
    seen = {}

    class P:
        stderr = iter([b"OT_RUN_RTPIN TAG /srv/opentallas-scratch2/claude/rt/aaaa11112222 current\n"])

        def __init__(self, argv, **kw):
            seen["remote"] = argv[-1]
            tag = argv[-1].split("--tag ")[1].split()[0]
            self.stderr = iter([f"OT_RUN_RTPIN {tag} /srv/opentallas-scratch2/claude/rt/aaaa11112222 current\n".encode()])

        def wait(self):
            return 255

        def kill(self):
            pass
    monkeypatch.delenv("OT_TOOLSTALE_RT", raising=False)
    monkeypatch.setattr(m.subprocess, "Popen", P)
    monkeypatch.setattr(m, "_OTS", None)
    m.run("h", 1, ["true"], quiet=True)
    r = seen["remote"]
    assert r.index("export OT_TOOLSTALE_RT=") < r.index("/usr/local/bin/ot-heavy")
    assert "OT_RT_CURRENT" not in r          # the global tool-root variable is never set by the scheduler (source-tree PRE runs)
