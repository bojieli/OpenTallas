"""ot-fleet-hold: dirs stay held between the steps of a chain, evidence is kept on failure, --while-pid attaches to a live chain."""
import os
import subprocess
import sys
import time
from pathlib import Path

TOOL = str(Path(__file__).resolve().parent / "ot-fleet-hold")


def env(tmp_path):
    return dict(os.environ, OT_EVIDENCE_ROOT=str(tmp_path / "hub"), OT_FLEET_HOLD_POLL="0.2")


def test_holds_dir_across_steps_and_keeps_evidence_of_a_failed_chain(tmp_path):
    d = tmp_path / "lane" / "work"
    d.mkdir(parents=True)
    # the step runs with cwd "/" and never names the dir between steps: only the helper's descriptor shows it is in use
    chain = 'readlink /proc/$PPID/fd/* > "%s/seen"; echo x > "%s/grt.log"; exit 7' % (d, d)
    r = subprocess.run([sys.executable, TOOL, "--dir", str(d), "--lane", "L", "--evidence", str(d / "*.log"), "--", "bash", "-c", chain],
                       env=env(tmp_path), cwd="/")
    assert r.returncode == 7
    assert str(d) in (d / "seen").read_text().split()
    kept = list((tmp_path / "hub").rglob("grt.log"))
    assert len(kept) == 1 and "lanes/evidence/L/" in str(kept[0])


def test_while_pid_holds_a_dir_created_late_and_ends_with_the_chain(tmp_path):
    d = tmp_path / "later"
    chain = subprocess.Popen(["sleep", "3"])
    h = subprocess.Popen([sys.executable, TOOL, "--dir", str(d), "--while-pid", str(chain.pid)], env=env(tmp_path))
    d.mkdir()
    deadline = time.time() + 2.5
    got = False
    while time.time() < deadline and not got:
        fds = "/proc/%d/fd" % h.pid
        got = any(os.path.realpath(os.path.join(fds, f)) == str(d) for f in os.listdir(fds))
        time.sleep(0.1)
    assert got
    chain.wait()
    assert h.wait(timeout=10) == 0
