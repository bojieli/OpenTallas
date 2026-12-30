"""12-30: a private route chain on epyc14 waited for ever ("Could not resolve hostname epyc14"): chain_env dropped OT_SELF_ALIAS, the self-ssh shim
stayed in PATH, and ot-run set the variable only when it had to add the shim."""
import os
import runpy
import subprocess
from pathlib import Path

import kit_wave as KW

FLEET = Path(__file__).resolve().parent.parent / "fleet"
SHIM = FLEET / "selfssh" / "ssh"


def reaches_itself(env):
    r = subprocess.run([str(SHIM), "-o", "BatchMode=yes", "epyc14", "echo", "here"], capture_output=True, text=True, timeout=30,
                       env=dict(env, PATH=env["PATH"] + ":/usr/bin:/bin", HOME=os.environ.get("HOME", "/tmp")))
    return r.stdout.strip() == "here"


def test_chain_client_keeps_the_self_alias(monkeypatch):
    monkeypatch.setattr(os, "environ", {"PATH": "/usr/bin:/bin", "OT_GEN_X": "1"})
    assert KW.self_ssh_env("exact-sole") == "epyc14"
    env = KW.chain_env("L")
    assert "OT_GEN_X" not in env and env["OT_SELF_ALIAS"] == "epyc14" and reaches_itself(env)


def test_inherited_shim_without_the_variable():
    ot_run = runpy.run_path(str(FLEET / "ot-run"), run_name="x")
    for name, fn in (("ot-run", ot_run["self_ssh_local"]), ("kit_wave", KW.self_ssh_env)):
        env = {"PATH": str(SHIM.parent) + ":/usr/bin:/bin"}
        assert fn("exact-sole", env) == "epyc14", name
        assert env["OT_SELF_ALIAS"] == "epyc14" and reaches_itself(env), name
        assert env["PATH"].split(":").count(str(SHIM.parent)) == 1, name
