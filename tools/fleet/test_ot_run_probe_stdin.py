"""Placement SSH must leave piped bytes intact for the admitted command."""

import os
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
FAKE_SSH = r"""
import re
import sys

cmd = sys.argv[-1]
data = sys.stdin.buffer.read()
if "OT_RUN_EXIT" in cmd:
    tag = re.search(r"OT_RUN_EXIT (\S+)", cmd)[1]
    print("ot-heavy: admitted on fake as oth-fixture after 1 s", file=sys.stderr)
    print(f"OT_RUN_EXIT {tag} 0", file=sys.stderr)
    sys.stdout.buffer.write(data)
elif "ot-heavy-reconcile --free" in cmd:
    print('{"disk_gb": 400}')
elif "echo \"1 $p\"" in cmd:
    print("1 /fixture/input")
else:
    print("fixture")
"""
RUN = r"""
import importlib.machinery
import importlib.util
import sys

loader = importlib.machinery.SourceFileLoader("test_ot_run_input", sys.argv[1])
module = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
loader.exec_module(module)
host, row = module.probe("fake", "/fixture")
assert host == "fake" and row["disk_gb"] == 400, row
assert module.needs_probe(host, ["/fixture/input"]) == {"/fixture/input": True}
assert module.ssh_sh(host, "placement query").stdout.strip() == "fixture"
assert module.run(host, 1, ["cat"], quiet=True) == (0, True)
"""


def test_placements_leave_binary_input_for_the_admitted_job(tmp_path):
    ssh = tmp_path / "ssh"
    ssh.write_text("#!" + sys.executable + "\n" + FAKE_SSH)
    ssh.chmod(0o700)
    payload = bytes(range(256)) * 512
    env = dict(os.environ, PATH=os.pathsep.join((str(tmp_path), os.environ["PATH"])))
    result = subprocess.run(
        [sys.executable, "-c", RUN, str(HERE / "ot-run")],
        cwd=HERE, env=env, input=payload, capture_output=True, timeout=20,
    )
    assert result.returncode == 0, result.stderr.decode(errors="replace")
    assert result.stdout == payload
