"""FLOW-HEALTH-1 11-16: the remote gate is placed only on hosts that hold its script, and clones the mirror by IP"""
import importlib.machinery
import importlib.util
import shlex
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(monkeypatch):
    monkeypatch.delenv("MQ_GATE_REMOTE", raising=False)
    monkeypatch.delenv("MQ_REDWATCH_REMOTE", raising=False)
    loader = importlib.machinery.SourceFileLoader("otmq_gr", str(HERE / "ot-merge-queue"))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    m = importlib.util.module_from_spec(spec)
    loader.exec_module(m)
    return m


def test_gate_remote_declares_its_script_and_names_no_localhost(monkeypatch):
    m = load(monkeypatch)
    commands = (
        m.GATE_REMOTE.format(key="claude/x@abc"),
        m.REDWATCH_REMOTE.format(sha="abc", parent="def"),
    )
    for cmd in commands:
        argv = shlex.split(cmd)
        assert argv[argv.index("--needs") + 1] == m.GATE_SCRIPT
        assert m.GATE_SCRIPT in argv[argv.index("--") + 1:]
        hosts = argv[argv.index("--hosts") + 1].split(",")
        assert hosts == ["epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3"]


def test_mirror_is_cloned_by_ip_not_by_the_intel2_alias():
    s = (HERE / "ot-gate-remote").read_text()
    assert "M=intel2:" not in s and "ubuntu@185.8.106.226:" in s
    assert 'hostname -s)" = tolerant-swine ] && M=/srv/opentallas-scratch2/git/OpenTallas.git' in s
