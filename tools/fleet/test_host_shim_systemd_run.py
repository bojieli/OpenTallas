"""The systemd-run shim kept in tools/fleet/host-shims (TOOLFIX 12-23): wraps `systemd-run --user CMD` in `sg docker -c` only when the user manager has no docker group."""
import shlex
from pathlib import Path

import pytest

SRC = (Path(__file__).parent / "host-shims" / "systemd-run").read_text()
HEAD, TAIL = SRC.split('if "--user" in args', 1)
TAIL = 'if "--user" in args' + TAIL


class Exec(Exception):
    pass


def shim(argv, manager_docker, env=None, monkeypatch=None):
    import os
    import sys
    seen = {}
    ns = {"__name__": "shim"}
    monkeypatch.setattr(sys, "argv", ["systemd-run"] + argv)
    for k in ("OT_SDR_PLAIN",):
        monkeypatch.delenv(k, raising=False)
    for k, v in (env or {}).items():
        monkeypatch.setenv(k, v)

    def fake_execv(path, a):
        seen["path"], seen["argv"] = path, a
        raise Exec

    monkeypatch.setattr(os, "execv", fake_execv)
    exec(HEAD, ns)
    ns["manager_has_docker"] = lambda: manager_docker
    with pytest.raises(Exec):
        exec(TAIL, ns)
    return seen


def test_manager_without_docker_wraps_the_command_in_sg_docker(monkeypatch):
    s = shim(["--user", "--scope", "-q", "--unit=u1", "--", "bash", "-c", "echo 'a b'; exit 3"], False, monkeypatch=monkeypatch)
    a = s["argv"]
    assert s["path"] == "/usr/bin/systemd-run" and a[:5] == ["/usr/bin/systemd-run", "--user", "--scope", "-q", "--unit=u1"]
    i = a.index("/usr/bin/sg")
    assert a[i:i + 3] == ["/usr/bin/sg", "docker", "-c"] and shlex.split(a[i + 3]) == ["bash", "-c", "echo 'a b'; exit 3"], a      # quoting preserved


def test_option_values_before_the_command_are_not_taken_for_the_command(monkeypatch):
    a = shim(["--user", "-p", "MemoryMax=1G", "--unit", "x", "python3", "-I", "t.py"], False, monkeypatch=monkeypatch)["argv"]
    assert a[:7] == ["/usr/bin/systemd-run", "--user", "-p", "MemoryMax=1G", "--unit", "x", "/usr/bin/sg"] and shlex.split(a[-1]) == ["python3", "-I", "t.py"], a


def test_plain_exec_when_manager_has_docker_or_switched_off_or_not_user(monkeypatch):
    base = ["--user", "--scope", "--", "true"]
    assert shim(base, True, monkeypatch=monkeypatch)["argv"] == ["/usr/bin/systemd-run"] + base
    assert shim(base, False, env={"OT_SDR_PLAIN": "1"}, monkeypatch=monkeypatch)["argv"] == ["/usr/bin/systemd-run"] + base
    system = ["--scope", "--", "true"]
    assert shim(system, False, monkeypatch=monkeypatch)["argv"] == ["/usr/bin/systemd-run"] + system
