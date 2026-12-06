"""HEADSTOP-1124: ot-run --cancel runs the head's ot-heavy-stop on the host (inline), so a stale host rt cannot weaken a cancel."""
import importlib.machinery, importlib.util, pathlib, subprocess, types
H = pathlib.Path(__file__).parent
l = importlib.machinery.SourceFileLoader("ot_run_head_stop", str(H / "ot-run"))
RUN = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_run_head_stop", l)); l.exec_module(RUN)


def test_cancel_command_carries_the_head_copy(tmp_path):
    f = tmp_path / "ot-heavy-stop"
    f.write_text("import sys\nprint('ot-heavy-stop: HEAD', ' '.join(sys.argv[1:]))\n")
    c = RUN.head_stop_cmd("ot-heavy-stop --unit oth-a; ot-heavy-stop --tag t- >/dev/null 2>&1; echo x", path=str(f))
    assert "ot-heavy-stop --" not in c and c.count("ot_heavy_stop_head --") == 2
    out = subprocess.run(["bash", "-c", c], capture_output=True, text=True).stdout
    assert out.splitlines()[0] == "ot-heavy-stop: HEAD --unit oth-a" and out.splitlines()[-1] == "x"


def test_unrelated_or_unreadable_left_alone(tmp_path):
    assert RUN.head_stop_cmd("docker ps") == "docker ps"
    assert RUN.head_stop_cmd("ot-heavy-stop --unit u", path=str(tmp_path / "missing")) == "ot-heavy-stop --unit u"


def test_host_run_ships_the_real_head_copy(monkeypatch):
    seen = []
    RUN._host_run(lambda a, **k: (seen.append(a), types.SimpleNamespace(stdout="", stderr=""))[1], "epyc11", "ot-heavy-stop --unit oth-x")
    cmd = seen[0][-1]
    assert seen[0][0] == "ssh" and "ot_heavy_stop_head --unit oth-x" in cmd and "base64 -d" in cmd
    import base64, re
    b = re.search(r"printf %s (\S+) \| base64 -d", cmd).group(1)
    assert base64.b64decode(b) == pathlib.Path(RUN.HEAD_STOP).read_bytes()


def test_inline_match_dry_run_reaches_read_only_queries(tmp_path, monkeypatch):
    import os

    log = tmp_path / "commands"
    ledger = tmp_path / "ledger"
    monkeypatch.setenv("OT_KILL_LEDGER_DIR", str(ledger))
    monkeypatch.setenv("STOP_TEST_CALLS", str(log))
    monkeypatch.setenv("PATH", f"{tmp_path}{os.pathsep}{os.environ['PATH']}")
    for name in ("docker", "systemctl"):
        stub = tmp_path / name
        stub.write_text('#!/bin/sh\nprintf "%s %s\\n" "${0##*/}" "$*" >> "$STOP_TEST_CALLS"\n')
        stub.chmod(0o755)
    cmd = RUN.head_stop_cmd("ot-heavy-stop --match example-test-peer --dry-run")
    result = subprocess.run(["bash", "-c", cmd], capture_output=True, text=True, timeout=10)
    assert result.returncode == 1 and result.stderr == ""
    assert "0 scope(s) matched" in result.stdout
    calls = log.read_text().splitlines()
    assert len(calls) == 3
    assert all(call.startswith("docker ps --format ") for call in calls[:2])
    assert calls[2].startswith("systemctl --user list-units ")
    assert not ledger.exists()
