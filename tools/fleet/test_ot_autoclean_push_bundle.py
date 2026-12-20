"""PR #123 review: what ot-autoclean push() ships to a host must be importable THERE.

ot_delete_guard.py loads sibling modules by path from its own directory at import (not_record.py, ot_marker.py).  push() copies the guard
into a bare tools dir on the host, so a sibling it does not also copy makes every host run die on FileNotFoundError at import.  These tests
run the real push() against a stub remote, unpack the tar it would send, and import the pushed guard in an isolated interpreter."""
import importlib.util
import io
import os
import re
import subprocess
import sys
import tarfile
import tempfile
import types

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "ot-autoclean.py")
spec = importlib.util.spec_from_file_location("ot_autoclean_pushbundle", SCRIPT)
ac = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ac)


class StubRemote:
    def __init__(self):
        self.sent = None

    def host(self, h, cmd, inp=None, binary=False, **kw):
        self.sent = inp
        return types.SimpleNamespace(returncode=0, stderr=b"")


def make_driver(tmp, script=SCRIPT):
    d = object.__new__(ac.Driver)
    d.a = types.SimpleNamespace(coord=os.path.join(tmp, "coord-none"))      # no kit_wave.json: the protected list is skipped
    d.r = StubRemote()
    d.script = script
    d.tools = "~/tools-x"
    d.rstate = "~/state-x"
    d.py = "python3 -I x"
    snap = os.path.join(tmp, "snap")
    os.makedirs(snap, exist_ok=True)
    open(os.path.join(snap, "meta.json"), "w").write("{}")
    return d, snap


def pushed_tools(tmp, script=SCRIPT):
    d, snap = make_driver(tmp, script)
    ok, _ = d.push("h1", snap)
    assert ok
    out = os.path.join(tmp, "unpacked")
    os.makedirs(out)
    with tarfile.open(fileobj=io.BytesIO(d.r.sent)) as tf:
        tf.extractall(out)
    return os.path.join(out, "tools")


def test_the_pushed_guard_imports_on_a_host_that_has_only_the_pushed_files():
    with tempfile.TemporaryDirectory() as tmp:
        tools = pushed_tools(tmp)
        r = subprocess.run([sys.executable, "-I", "-c",
                            "import sys; sys.path.insert(0, sys.argv[1]); import ot_delete_guard as g; print(g.NotRegular.__name__)", tools],
                           capture_output=True, text=True, cwd=tmp)
        assert r.returncode == 0, r.stderr
        assert r.stdout.strip() == "NotRegular"


def test_every_module_the_guard_loads_by_path_is_in_the_shipped_list():
    """discovery: a third sibling added to the guard fails here until push() ships it."""
    src = open(os.path.join(HERE, "ot_delete_guard.py")).read()
    siblings = set(re.findall(r'spec_from_file_location\(\s*"[a-z_]+"\s*,\s*os\.path\.join\(os\.path\.dirname\(os\.path\.realpath\(__file__\)\)\s*,\s*"([a-z_]+\.py)"', src))
    assert {"not_record.py", "ot_marker.py"} <= siblings, siblings           # the regex still finds the known two (not a vacuous scan)
    assert siblings <= set(ac.GUARD_SIBLINGS), (siblings, ac.GUARD_SIBLINGS)


def test_push_ships_every_listed_sibling_next_to_the_guard():
    with tempfile.TemporaryDirectory() as tmp:
        tools = pushed_tools(tmp)
        have = set(os.listdir(tools))
        assert {"ot_delete_guard.py", "ot-autoclean.py", *ac.GUARD_SIBLINGS} <= have, have


def test_push_refuses_when_a_guard_sibling_is_missing_fail_closed():
    """a copy of the tool dir without ot_marker.py: push() raises instead of shipping a guard that cannot import."""
    with tempfile.TemporaryDirectory() as tmp:
        fleet = os.path.join(tmp, "fleet")
        os.makedirs(fleet)
        for n in ("ot-autoclean.py", "ot_delete_guard.py", "not_record.py", "ot_marker.py", "wt-reaper.py"):
            p = os.path.join(HERE, n)
            if os.path.exists(p):
                os.symlink(p, os.path.join(fleet, n))
        script = os.path.join(fleet, "ot-autoclean.py")
        assert pushed_tools(os.path.join(tmp, "ok"), script)                     # control: complete dir pushes
        os.unlink(os.path.join(fleet, "ot_marker.py"))
        os.makedirs(os.path.join(tmp, "bad"))
        d, snap = make_driver(os.path.join(tmp, "bad"), script)
        try:
            d.push("h1", snap)
        except RuntimeError as e:
            assert "ot_marker.py missing" in str(e)
        else:
            raise AssertionError("push shipped a guard whose sibling is missing")
        assert d.r.sent is None
