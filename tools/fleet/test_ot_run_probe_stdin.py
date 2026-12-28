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


HELD = r"""
import importlib.machinery
import importlib.util
import subprocess
import sys

loader = importlib.machinery.SourceFileLoader("test_ot_run_held", sys.argv[1])
module = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
loader.exec_module(module)
module.hold_stdin()
# any child started without a stdin of its own (the 12-26 thief was a policy ssh) must find nothing to read
assert subprocess.run([sys.executable, "-c", "import sys; print(len(sys.stdin.buffer.read()))"], capture_output=True, text=True).stdout.strip() == "0"
assert module.run("fake", 1, ["cat"], quiet=True) == (0, True)
"""


def test_every_other_child_is_kept_off_the_piped_stream(tmp_path):
    ssh = tmp_path / "ssh"
    ssh.write_text(f"#!{sys.executable}\n" + FAKE_SSH)
    ssh.chmod(0o755)
    env = dict(os.environ, PATH=f"{tmp_path}{os.pathsep}{os.environ['PATH']}")
    payload = bytes(range(256)) * 20000
    r = subprocess.run([sys.executable, "-c", HELD, str(HERE / "ot-run")], input=payload, capture_output=True, env=env, timeout=60)
    assert r.returncode == 0, r.stderr.decode()[-2000:]
    assert r.stdout == payload


def test_main_holds_stdin_first_and_the_job_gets_it():
    src = (HERE / "ot-run").read_text()
    assert "def main():\n    self_ssh_local()\n    hold_stdin()\n" in src
    assert "host, remote], stderr=subprocess.PIPE, **({} if JOB_STDIN is None else dict(stdin=JOB_STDIN)))" in src


RELOAD = r"""
import importlib.machinery
import importlib.util
import os
import sys

loader = importlib.machinery.SourceFileLoader("test_ot_run_reload_input", sys.argv[1])
module = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
loader.exec_module(module)
module.log_signal = lambda *a, **k: None
rt = sys.argv[2]
module.hold_stdin()
assert os.read(0, 1) == b""          # held aside
successor = lambda exe, argv, env: os.write(1, open(0, "rb", closefd=False).read())   # what the exec'd ot-run finds on fd 0
assert module.reexec_if_runtime_changed(0.0, argv=[], real=rt + "/" + "a" * 12 + "/tools/fleet/ot-run", execv=successor, env={})
"""


def test_the_runtime_reload_hands_the_piped_stream_to_the_successor(tmp_path):
    rt = tmp_path / "claude" / "rt"   # the layout RT_RE matches
    new = rt / ("b" * 12) / "tools" / "fleet"
    new.mkdir(parents=True)
    (new / "ot-run").write_text("")
    (rt / "current").symlink_to("b" * 12)
    env = dict(os.environ)
    env.pop("OT_RUN_NO_RELOAD", None)
    payload = bytes(range(256)) * 4096
    r = subprocess.run([sys.executable, "-c", RELOAD, str(HERE / "ot-run"), str(rt)], input=payload, capture_output=True, env=env, timeout=60)
    assert r.returncode == 0, r.stderr.decode()[-2000:]
    assert r.stdout == payload
