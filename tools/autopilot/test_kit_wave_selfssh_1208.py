"""intel3 / epyc14 cannot ssh to themselves by name: kit_wave runs those probes locally."""
import os, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_wave as KW  # noqa: E402

SHIM = HERE.parent / "fleet" / "selfssh" / "ssh"


def run(args, **kw):
    return subprocess.run([str(SHIM)] + args, capture_output=True, text=True, env=dict(os.environ, OT_SELF_ALIAS="intel3"), timeout=30, **kw)


def test_own_alias_runs_locally_with_options_and_stdin():
    r = run(["-o", "BatchMode=yes", "-o", "ConnectTimeout=20", "intel3", "echo $((1+1)); cat"], input="in\n")
    assert r.returncode == 0 and r.stdout == "2\nin\n"
    r = run(["-n", "intel3", "cat; echo done"], input="ignored\n")
    assert r.stdout == "done\n"
    assert run(["intel3", "exit 3"]).returncode == 3


def test_env_only_on_the_listed_hosts():
    env = {"PATH": "/usr/bin"}
    assert KW.self_ssh_env("loved-redfish", env) is None and env == {"PATH": "/usr/bin"}
    assert KW.self_ssh_env("helped-puma", env) == "intel3" and env["PATH"].split(":")[0].endswith("fleet/selfssh")
