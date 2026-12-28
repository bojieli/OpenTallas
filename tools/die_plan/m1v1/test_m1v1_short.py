"""The shared M1/V1 short deck must keep corner slivers and must pass its planted control."""
import re, shutil, subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent


def test_no_bare_polygons_before_selection():
    deck = (HERE / "short.lydrc").read_text()
    assert not re.search(r"\.polygons\.(not_)?interacting\([^\n]*\.output", deck.replace("m1long = ", "#"))
    assert deck.count(".polygons(1.dbu).not_interacting(") == 2
    assert "projection_limits(0, 1.dbu)" in deck and ".not_interacting(m1long)" not in deck


def test_planted_control(tmp_path):
    klayout = shutil.which("klayout")
    probe = tmp_path / "probe.py"
    probe.write_text("import pya\n")
    if not klayout or subprocess.run([klayout, "-b", "-r", str(probe)], capture_output=True).returncode:
        pytest.skip("no working klayout here; run control.py in the asap7lock image")
    r = subprocess.run([klayout, "-b", "-r", str(HERE / "control.py"), "-rd", "deck=" + str(HERE / "short.lydrc"),
                        "-rd", "work=" + str(tmp_path)], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
