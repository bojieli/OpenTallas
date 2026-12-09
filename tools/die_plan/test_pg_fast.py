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


def test_floating_stubs_without_pin_or_terminal_are_accepted(uf):
    grid = [(0, 0, 1000, 10, 1, 0, -1), (0, 0, 10, 10, 1, 2, -1)]
    pin, stub = (500, 0, 510, 10, 1, 1, 0), (0, 500, 10, 510, 1, 0, -1)
    r = uf(grid + [pin, stub])
    assert (r["components"], r["untouched"], r["bad"]) == (2, 0, 0)
    assert uf(grid + [pin, stub, (0, 500, 10, 510, 1, 1, 1)])["bad"] == 1       # a pin on the stub
    assert uf(grid + [pin, (0, 500, 10, 510, 1, 2, -1)])["bad"] == 1            # a block terminal on the stub


def test_the_pg_checker_is_mandatory_in_a_kit_bundle_but_never_stops_a_run(tmp_path):
    import sys
    sys.path.insert(0, str(HERE))
    import signoff as S
    assert set(S.PG_BUNDLE) <= set(S.SIGNOFF_BUNDLE)
    for name in S.SIGNOFF_BUNDLE:
        if name not in S.PG_BUNDLE:
            (tmp_path / name).write_text("x")
    with pytest.raises(ValueError, match="pg_connectivity.py"):
        S.signoff_bundle_sources(tmp_path)
    S.signoff_bundle_sources(tmp_path, running=True)


def test_the_die_bay_check_scripts_are_mandatory_in_a_kit_bundle(tmp_path):
    import sys
    sys.path.insert(0, str(HERE))
    import signoff as S
    assert set(S.BAYS_BUNDLE) <= set(S.SIGNOFF_BUNDLE)
    for name in S.SIGNOFF_BUNDLE:
        if name not in S.BAYS_BUNDLE:
            (tmp_path / name).write_text("x")
    with pytest.raises(ValueError, match="die_bays.py") as e:
        S.signoff_bundle_sources(tmp_path)                       # generation time: loud, naming both
    assert "die_real_block_check.py" in str(e.value)
    with pytest.raises(ValueError, match="incomplete .*tool bundle"):
        S.copy_signoff_bundle(tmp_path / "kit", source=tmp_path)
    S.signoff_bundle_sources(tmp_path, running=True)             # a RUN of a refreshed signoff.py falls back to rt/current
    for name in S.BAYS_BUNDLE:
        (tmp_path / name).write_text("x")
    S.signoff_bundle_sources(tmp_path)


def test_signoff_code_never_defaults_to_sudo(monkeypatch):
    """NO-SUDO 12-09: every docker default of signoff.py is plain `docker` (or $SIGNOFF_DOCKER), so it runs under ot-run's job shim"""
    import inspect
    import re
    import sys
    sys.path.insert(0, str(HERE))
    import signoff as S
    src = inspect.getsource(S)
    assert not re.search(r"\bsudo\b", src), re.findall(r".*sudo.*", src)[:3]
    assert S.DOCKER_DEFAULT == "docker" or S.DOCKER_DEFAULT == __import__("os").environ.get("SIGNOFF_DOCKER")
    for fn in (S.run_short_scan, S.run_pg_connectivity, S.run_die_bays, S.stage1_record, S.drc_truth_check, S.run_corner, S.bind_route):
        assert inspect.signature(fn).parameters["docker"].default == S.DOCKER_DEFAULT, fn.__name__
