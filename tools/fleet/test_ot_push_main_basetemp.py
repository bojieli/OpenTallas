import importlib.machinery
import os
import pathlib
import sys

P = str(pathlib.Path(__file__).with_name("ot-push-main"))


def _load():
    ld = importlib.machinery.SourceFileLoader("opm_basetemp", P)
    m = type(sys)("opm_basetemp")
    m.__file__ = P
    ld.exec_module(m) if hasattr(ld, "exec_module") else None
    return ld.load_module()


def _write_pass_xml(cmd):
    """PUSH-GATE R46-19: the gate needs a junit summary; the fake pytest writes a passing one"""
    x = [c for c in cmd if c.startswith("--junitxml=")][0].split("=", 1)[1]
    open(x, "w").write('<testsuites><testsuite><testcase classname="tools.x.test_a" name="test_t"/></testsuite></testsuites>')


def test_each_gate_run_gets_its_own_pytest_basetemp_and_tmpdir(monkeypatch, tmp_path):
    """P-PUSH-GATE-FLAKE: two overlapping gate runs must not share /tmp/pytest-of-<user>"""
    m = _load()
    seen = []
    monkeypatch.setattr(m, "widen_for", lambda *_a, **_k: False)
    monkeypatch.setattr(m, "xdist_workers", lambda *_a, **_k: 0)
    monkeypatch.setattr(m, "test_sources", lambda t: [])
    monkeypatch.setattr(m.S, "run", lambda *a, **k: type("R", (), {"returncode": 0})())

    def fake_once(cmd, timeout):
        bt = cmd[cmd.index("--basetemp") + 1]
        seen.append((bt, os.environ.get("TMPDIR")))
        assert os.path.isdir(os.path.dirname(bt))
        _write_pass_xml(cmd)
        return 0, ""

    monkeypatch.setattr(m, "run_tests_once", fake_once)
    monkeypatch.setenv("OT_PUSH_TMPROOT", str(tmp_path))
    old = os.environ.get("TMPDIR")
    assert m.run_tests(["tools/x/test_a.py"], 60) == 0 and m.run_tests(["tools/x/test_a.py"], 60) == 0
    assert seen[0][0] != seen[1][0] and seen[0][1] != seen[1][1]
    assert all(str(tmp_path) in bt and bt.startswith(tmpd) for bt, tmpd in seen)
    assert not [p for p in tmp_path.iterdir()]            # each run removed its own temp dir
    assert os.environ.get("TMPDIR") == old                  # and restored TMPDIR


def _rt_env(m, monkeypatch, tmp_path):
    monkeypatch.setattr(m, "xdist_workers", lambda *_a, **_k: 0)
    monkeypatch.setattr(m, "test_sources", lambda t: [])
    monkeypatch.setattr(m.S, "run", lambda *a, **k: type("R", (), {"returncode": 0})())
    monkeypatch.setenv("OT_PUSH_TMPROOT", str(tmp_path))


def test_retry_rounds_use_different_basetemp(monkeypatch, tmp_path):
    m = _load()
    _rt_env(m, monkeypatch, tmp_path)
    monkeypatch.setattr(m, "widen_for", lambda *_a, **_k: ["x"])
    seen = []

    def fake_once(cmd, timeout):
        seen.append(cmd[cmd.index("--basetemp") + 1])
        if len(seen) > 1:
            _write_pass_xml(cmd)
        return (1, "boom") if len(seen) == 1 else (0, "")

    monkeypatch.setattr(m, "run_tests_once", fake_once)
    assert m.run_tests(["tools/x/test_a.py"], 60) == 0
    assert len(seen) == 2 and seen[0] != seen[1]


def test_remove_tree_docker_cleanup_when_rmtree_leaves_path(monkeypatch):
    m = _load()
    calls = []
    left = {"n": 1}
    monkeypatch.setattr(m.shutil, "rmtree", lambda p, **k: None)

    def fake_run(cmd, **k):
        calls.append(cmd)
        left["n"] = 0
        return type("R", (), {"returncode": 0})()

    monkeypatch.setattr(m.S, "run", fake_run)
    monkeypatch.setattr(m.os.path, "exists", lambda p: bool(left["n"]))
    m.remove_tree("/x/leftover")
    assert len(calls) == 1 and calls[0][0] == "docker" and "alpine:3" in calls[0] and "/x/leftover:/w" in calls[0]
    assert not any("sudo" in c for c in calls[0])


def test_remove_tree_docker_failure_does_not_raise(monkeypatch, capsys):
    m = _load()
    monkeypatch.setattr(m.shutil, "rmtree", lambda p, **k: None)
    monkeypatch.setattr(m.os.path, "exists", lambda p: True)

    def boom(cmd, **k):
        raise FileNotFoundError("docker")

    monkeypatch.setattr(m.S, "run", boom)
    m.remove_tree("/x/leftover")
    assert "temp leftovers at /x/leftover" in capsys.readouterr().out


def test_default_root_is_scratch_not_tmp_and_stale_own_prefix_is_removed(monkeypatch, tmp_path):
    import time
    m = _load()
    root = tmp_path / "push-tmp"
    monkeypatch.delenv("OT_PUSH_TMPROOT", raising=False)
    assert m.PUSH_TMP_DEFAULT == "/srv/opentallas-scratch2/claude/.push-tmp"
    monkeypatch.setattr(m, "PUSH_TMP_DEFAULT", str(root))
    root.mkdir(mode=0o700)
    old, new, other = root / "ot-push-pytest-old", root / "ot-push-pytest-new", root / "someone-else-old"
    for d in (old, new, other):
        d.mkdir(); (d / "f").write_text("x")
    t = time.time() - 7 * 3600
    os.utime(old, (t, t)); os.utime(other, (t, t))
    assert m.push_tmp_root() == str(root)
    assert not old.exists() and new.exists() and other.exists()      # only own prefix, only >= 6 h
    assert oct(root.stat().st_mode & 0o777) == "0o700"


def test_default_root_created_0700_and_fallback_when_unwritable(monkeypatch, tmp_path):
    m = _load()
    monkeypatch.delenv("OT_PUSH_TMPROOT", raising=False)
    monkeypatch.setattr(m, "PUSH_TMP_DEFAULT", str(tmp_path / "new" / "pt"))
    r = m.push_tmp_root()
    assert r == str(tmp_path / "new" / "pt") and oct(os.stat(r).st_mode & 0o777) == "0o700"
    monkeypatch.setattr(m, "PUSH_TMP_DEFAULT", "/proc/nope/pt")
    assert m.push_tmp_root() is None                                  # falls back to tempfile's default
