"""PG-FAST 12-07: the union-find fast pass is strict, and only the nets it proves skip PSM."""
import array
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent


@pytest.fixture(scope="module")
def uf(tmp_path_factory):
    if not shutil.which("g++"):
        pytest.skip("no g++")
    out = tmp_path_factory.mktemp("uf") / "pg_uf"
    subprocess.check_call(["g++", "-O2", "-o", str(out), str(HERE / "pg_uf.cpp")])

    def run(recs):
        a = array.array("i")
        for r in recs:
            a.extend(r)
        p = out.parent / "t.bin"
        p.write_bytes(a.tobytes())
        txt = subprocess.run([str(out), str(p)], capture_output=True, text=True, check=True).stdout
        return {k: int(v) for k, v in (x.split("=") for x in txt.split())}
    return run


# record: x0 y0 x1 y1 layer kind group
def test_via_joins_layers_and_corner_contact_does_not_join(uf):
    assert uf([(0, 0, 100, 10, 1, 0, -1), (50, 0, 60, 10, 1, 0, 0), (50, 0, 60, 10, 2, 0, 0), (50, 0, 90, 10, 2, 0, -1)])["components"] == 1
    assert uf([(0, 0, 100, 10, 1, 0, -1), (50, 0, 60, 10, 2, 0, -1)])["components"] == 2      # other layer, no via
    assert uf([(0, 0, 100, 10, 1, 0, -1), (100, 10, 200, 20, 1, 0, -1)])["components"] == 2   # a corner point only
    assert uf([(0, 0, 100, 10, 1, 0, -1), (100, 0, 200, 10, 1, 0, -1)])["components"] == 1    # a shared edge


def test_a_pin_needs_one_box_on_the_grid(uf):
    grid = (0, 0, 100, 10, 1, 0, -1)
    assert uf([grid, (0, 0, 10, 10, 1, 1, 0), (500, 0, 510, 10, 1, 1, 0)])["untouched"] == 0
    assert uf([grid, (500, 0, 510, 10, 1, 1, 0), (600, 0, 610, 10, 1, 1, 0), (0, 0, 10, 10, 1, 1, 1)])["untouched"] == 1


def test_only_proven_nets_skip_psm():
    tcl = (HERE / "pg_connectivity.tcl").read_text()
    py = (HERE / "pg_connectivity.py").read_text()
    assert "lsearch -exact $pg_fast_ok $name" in tcl and "check_power_grid {*}$args" in tcl
    assert "rm -f /out/fast_ok.txt" in py and 'od / "fast_ok.txt"' in py            # a failed or stale fast pass proves nothing
