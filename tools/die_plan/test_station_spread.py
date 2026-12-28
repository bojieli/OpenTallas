"""STATION-SPREAD (STATION-FIX-TOOL 12-26): station_spread.tcl is installed by default in new kits (gen_phys) and by
station_spread_install.py in existing ones; the previous POST_GLOBAL_PLACE_TCL keeps running first."""
import os
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys as GP  # noqa: E402
import station_spread_install as SI  # noqa: E402

HERE = Path(__file__).resolve().parent


def test_default_on_and_chains_the_effective_hook(tmp_path):
    cfg = ["export POST_GLOBAL_PLACE_TCL = /work/a.tcl", "export POST_GLOBAL_PLACE_TCL = /work/b.tcl"]
    out = GP.station_spread_lines(cfg, tmp_path, {})
    assert "export OT_STSPREAD_PREV_POST_GPL = /work/b.tcl" in out
    assert out[-1] == "export POST_GLOBAL_PLACE_TCL = /work/station_spread.tcl"
    assert (tmp_path / "station_spread.tcl").read_bytes() == (HERE / "station_spread.tcl").read_bytes()


def test_override_wins_and_off_is_stock():
    cfg = ["override export POST_GLOBAL_PLACE_TCL = /work/o.tcl", "export POST_GLOBAL_PLACE_TCL = /work/b.tcl"]
    out = GP.station_spread_lines(cfg, None, {})
    assert "export OT_STSPREAD_PREV_POST_GPL = /work/o.tcl" in out and out[-1].startswith("override export POST_GLOBAL_PLACE_TCL")
    assert GP.station_spread_lines(cfg, None, {"OT_STSPREAD": "0"}) == []
    assert GP.station_spread_lines(["export POST_GLOBAL_PLACE_TCL = /work/station_spread.tcl"], None, {}) == []   # never twice


def test_knobs_written_through():
    out = GP.station_spread_lines([], None, {"OT_STSPREAD_MIN_BITS": "128", "OT_STSPREAD_SPAN_UM": "200"})
    assert "export OT_STSPREAD_MIN_BITS = 128" in out and "export OT_STSPREAD_SPAN_UM = 200" in out


def test_orpatch_chains_station_spread():
    """the O2 hook (added last) chains station_spread.tcl, which chains the kit's own hook: all three run"""
    cfg = ["export POST_GLOBAL_PLACE_TCL = /work/a.tcl"]
    cfg += GP.station_spread_lines(cfg, None, {})
    o2 = GP.orpatch_post_gpl_lines(cfg, None, {"OT_EST_NET_LAYERS": "1", "OT_GRT_NET_LAYERS": "100 M6-M8"})
    assert "export OT_ORPATCH_PREV_POST_GPL = /work/station_spread.tcl" in o2


def test_install_existing_kit_keeps_mtime_and_refuses_twice(tmp_path):
    cfg = tmp_path / "config.mk"
    body = "export DESIGN_NAME = x\nexport POST_GLOBAL_PLACE_TCL = /work/cons_midflop.tcl\n"
    cfg.write_text(body)
    old = time.time() - 3600
    os.utime(cfg, (old, old))
    assert SI.main([str(tmp_path), "--min-bits", "128"]) == 0
    txt = cfg.read_text()
    assert txt.startswith(body)
    assert "export OT_STSPREAD_MIN_BITS = 128\nexport OT_STSPREAD_PREV_POST_GPL = /work/cons_midflop.tcl\nexport POST_GLOBAL_PLACE_TCL = /work/station_spread.tcl\n" in txt
    assert abs(cfg.stat().st_mtime - old) < 1
    assert (tmp_path / "config.mk.pre_stspread").read_text() == body
    assert (tmp_path / "station_spread.tcl").is_file()
    assert SI.main([str(tmp_path)]) == 2


def test_install_matches_generator_lines():
    cfg = ["override export POST_GLOBAL_PLACE_TCL = /work/o.tcl"]
    assert SI.install_lines(cfg, {})[1:] == GP.station_spread_lines(cfg, None, {})[1:]


def test_tcl_contract():
    """the hook's contract in the source: default rank filter, chain first, FIRM blob seats freed, reach guard, off switch"""
    t = (HERE / "station_spread.tcl").read_text()
    assert "OT_STSPREAD_RE {(^|[./])u_(ist|lpad)_}" in t
    assert t.index("source $::env(OT_STSPREAD_PREV_POST_GPL)") < t.index("proc ot_station_spread")
    assert re.search(r'if \{\$st eq "FIRM" \|\| \$st eq "LOCKED"\} \{ \$x setPlacementStatus PLACED \}', t)
    assert "if {$l1 > $reach && $l1 > $l0} { incr worse; continue }" in t
    assert t.rstrip().endswith('if {[ot_ss_env OT_STSPREAD 1] ne "0"} { ot_station_spread }')


def _mock(tmp_path, on):
    import shutil
    import subprocess
    if not shutil.which("tclsh"):
        import pytest
        pytest.skip("no tclsh")
    env = dict(os.environ, SS_TCL=str(HERE / "station_spread.tcl"), OT_STSPREAD=on, RESULTS_DIR=str(tmp_path))
    r = subprocess.run(["tclsh", str(HERE / "station_spread_mock.tcl")], env=env, capture_output=True, text=True, timeout=300)
    assert r.returncode == 0, r.stderr
    return {ln.split()[0]: [float(v) for v in ln.split()[1:]] for ln in r.stdout.splitlines() if ln.split() and ln.split()[0].isupper()
            and not ln.startswith("OT_")}, r.stdout


def test_blob_opens_across_the_hop_in_bit_order(tmp_path):
    got, log = _mock(tmp_path, "1")
    ys = got["BLOB_Y"]                                   # bits 0, 1, 149, 150, 299 of a 300-bit point blob, travel +x
    assert ys == sorted(ys) and ys[4] - ys[0] > 95       # ~100 um band (300 bits x 0.33 um), bit order kept
    assert abs((ys[0] + ys[4]) / 2 - 1000.0) < 1         # round the pile's own centre
    assert got["BLOB_X"] == [1000.0, 1000.0]             # along-hop coordinate unchanged
    assert got["BLOB_INV_Y"] == [ys[0], ys[4]]           # the per-bit QN inverter moves with its bit
    assert got["SPREAD_Y"] == [1000.0, 1299.0]           # a rank that already keeps the pitch is not touched
    assert got["FAR_MOVED"][0] < 300 and "bits_held_by_reach=270" in log   # 400 um hops: no leg pushed over the 405 um bound
    assert '"moved": 2' in (tmp_path / "station_spread.json").read_text()


def test_control_without_the_hook_the_blob_stays(tmp_path):
    """mutation control: OT_STSPREAD=0 leaves the pile, and the blob test above would fail on it"""
    got, _ = _mock(tmp_path, "0")
    assert got["BLOB_Y"] == [1000.0] * 5
