"""TOOL-CAS: a --cow gate run as a DECLARED action builds its one namespace from OT_DECLARED_INPUTS (user namespaces do not nest here)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import row_gate_cow as COW  # noqa: E402


def test_default_root_is_the_host_read_only():
    assert COW.root_mounts({}) == ["--ro-bind", "/", "/"]
    assert COW.root_mounts({"OT_DECLARED_INPUTS": "not json"}) == ["--ro-bind", "/", "/"]


def test_declared_root_binds_only_system_and_declared_paths():
    m = COW.root_mounts({"OT_DECLARED_INPUTS": json.dumps(["/srv/a/src", "/srv/a/rt", "rel/ignored"])})
    assert ["--ro-bind", "/", "/"] != m[:3] and "/" not in [m[i + 1] for i, x in enumerate(m) if x == "--ro-bind"]
    assert ["--ro-bind", "/srv/a/src", "/srv/a/src"] == m[m.index("/srv/a/src") - 1:m.index("/srv/a/src") + 2]
    assert "/srv/a/rt" in m and "rel/ignored" not in m and "--ro-bind-try" in m
