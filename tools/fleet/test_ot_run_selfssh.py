import os
import runpy
import subprocess
from pathlib import Path

M = runpy.run_path(str(Path(__file__).with_name("ot-run")), run_name="otrun_selfssh")


def test_own_alias_runs_locally():
    env = {"PATH": "/usr/bin:/bin", "HOME": os.environ["HOME"]}
    assert M["self_ssh_local"]("helped-puma", env) == "intel3"
    assert env["OT_RUN_SELF_ALIAS"] == "intel3"
    r = subprocess.run(["bash", "-c", "ssh -o ConnectTimeout=2 -o BatchMode=yes intel3 'echo here; exit 7'"], env=env, capture_output=True, text=True, timeout=20)
    assert (r.returncode, r.stdout.strip()) == (7, "here")


def test_other_hosts_untouched():
    env = {"PATH": "/usr/bin:/bin"}
    assert M["self_ssh_local"]("renewed-glider", env) is None
    assert env == {"PATH": "/usr/bin:/bin"}
