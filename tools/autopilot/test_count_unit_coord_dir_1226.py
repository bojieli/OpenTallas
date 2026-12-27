"""The hourly count units name the coordination checkout: without it the counter of an rt tree stops (require_lanes)."""
import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
COUNTER = HERE.parent / "fleet" / "release_tree_plan.py"
UNITS = {"systemd/count-hourly.service": None,
         "systemd/count-hourly-hub.service.d/40-coord-dir.conf": "/srv/opentallas-scratch2/claude/hub-coord"}
GUARD = ("import importlib.util as u, sys; sp = u.spec_from_file_location('rtp', sys.argv[1]); "
         "m = u.module_from_spec(sp); sp.loader.exec_module(m); m.require_lanes(); print(m.COORD_DIR)")


def unit_env(name, home):
    lines = (HERE / name).read_text().splitlines()
    env = dict(l.split("=", 2)[1:] for l in lines if l.startswith("Environment="))
    return {k: v.replace("%h", str(home)) for k, v in env.items()}


def guard(env):
    base = {k: v for k, v in os.environ.items() if k != "OT_COORD_DIR"}
    return subprocess.run([sys.executable, "-c", GUARD, str(COUNTER)], env={**base, **env},
                          capture_output=True, text=True, timeout=120)


@pytest.mark.parametrize("name", sorted(UNITS))
def test_unit_names_the_coordination_checkout(name, tmp_path):
    env = unit_env(name, tmp_path)
    if UNITS[name]:
        assert env["OT_COORD_DIR"] == UNITS[name]
    else:
        assert env["OT_COORD_DIR"] == env["COUNT_COORD"] == str(tmp_path / "coord")
        (tmp_path / "coord" / "lanes").mkdir(parents=True)
        r = guard(env)
        assert r.returncode == 0, r.stderr[-2000:]


def test_guard_still_stops_without_it():
    r = guard({})
    assert r.returncode != 0 and "has no lanes/" in r.stderr
