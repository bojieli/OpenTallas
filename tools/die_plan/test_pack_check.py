"""QC-DRTMASS 12-06: pack_check.tcl predicts a mass detail-route failure from the placed database (net-box wire demand per 5.7 um bin);
sourced by grt_pre.tcl before global route, advisory unless OT_PACK_CHECK_STOP=1."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent

STUB = r'''
namespace eval ord { proc get_db_block {} { return BLK } }
proc BLK {m args} { switch $m { getDbUnitsPerMicron {return 1000} getInsts {return $::insts} getNets {return $::nets} } }
proc MS {m} { switch $m { getName {return DFFHQNx1_ASAP7_75t_R} getType {return CORE} isBlock {return 0} getWidth {return 1080} getHeight {return 270} getMTermCount {return 5} } }
proc TAP {m} { switch $m { getName {return TAPCELL_ASAP7_75t_R} getType {return CORE_WELLTAP} isBlock {return 0} getWidth {return 108} getHeight {return 270} getMTermCount {return 2} } }
proc MM {m} { switch $m { getName {return mac} getType {return BLOCK} isBlock {return 1} getWidth {return 57000} getHeight {return 57000} getMTermCount {return 50} } }
proc mkinst {name master x y} { proc $name {m args} [format { switch $m { getMaster {return %s} isPlaced {return 1} getLocation {return {%d %d}} getBBox {return BB_%s} } } $master $x $y $name]
  proc BB_$name {m} [format { switch $m { xMin {return %d} yMin {return %d} xMax {return %d} yMax {return %d} } } $x $y [expr {$x + 57000}] [expr {$y + 57000}]]
  lappend ::insts $name }
proc mknet {name x0 y0 x1 y1} { proc $name {m} [format { switch $m { isSpecial {return 0} getITermCount {return 2} getBTermCount {return 0} getTermBBox {return RB_%s} } } $name]
  proc RB_$name {m} [format { switch $m { xMin {return %d} yMin {return %d} xMax {return %d} yMax {return %d} } } $x0 $y0 $x1 $y1]
  lappend ::nets $name }
set ::insts {}; set ::nets {}
'''


def run(tmp_path, body, env=None):
    tcl = tmp_path / "t.tcl"
    tcl.write_text(STUB + body + f"\nsource {HERE / 'pack_check.tcl'}\nputs \"RET [ot_pack_check grt]\"\n")
    import os
    e = {k: v for k, v in os.environ.items() if not k.startswith("OT_PACK")}
    e.pop("REPORTS_DIR", None)
    e.update(env or {})
    return subprocess.run(["tclsh", str(tcl)], capture_output=True, text=True, timeout=300, env=e)


# one row of 20 bins (114 um), 300 nets whose boxes are one cell row high: 300 x 5.7 um of horizontal wire per bin against
# 5.7 x 5.7 x (1/0.039 + 1/0.048) = 1510 um of M2+M4 track -> demand 1.13 in 20 bins; cells packed at density 1.0 in the same bins
PACKED = '''
for {set k 0} {$k < 300} {incr k} { mknet N$k 0 0 114000 270 }
for {set r 0} {$r < 21} {incr r} { for {set c 0} {$c < 105} {incr c} { mkinst I${r}_$c MS [expr {$c * 1080}] [expr {$r * 270}] } }
mkinst T0 TAP 200000 200000
mkinst MAC0 MM 300000 300000
for {set k 0} {$k < 400} {incr k} { mknet NM$k 300000 300000 357000 300270 }
'''
SPARSE = '''
for {set k 0} {$k < 30} {incr k} { mknet N$k 0 0 114000 270 }
for {set c 0} {$c < 10} {incr c} { mkinst I$c MS [expr {$c * 10800}] 0 }
'''

needs_tclsh = pytest.mark.skipif(not shutil.which("tclsh"), reason="needs tclsh")


@needs_tclsh
def test_packed_cluster_is_predicted_and_macro_bins_do_not_count(tmp_path):
    r = run(tmp_path, PACKED, {"OT_PACK_HBINS": "20", "REPORTS_DIR": str(tmp_path)})
    assert r.returncode == 0, r.stderr
    line = [l for l in r.stdout.splitlines() if l.startswith("OT_PACK_CHECK stage=grt")][0]
    assert "hot_bins=20 " in line and "verdict=PACKED" in line          # the 400 nets over the macro add no hot bin
    assert "RET PACKED 20 " in r.stdout
    j = json.loads((tmp_path / "pack_check_grt.json").read_text())
    assert j["verdict"] == "PACKED" and j["hot_bins"] == 20 and j["dense_bins"] >= 18 and j["worst"][0]["hot_bins"] >= 10
    assert "OT_PACK_CHECK worst 57 um windows" in r.stdout


@needs_tclsh
def test_default_limit_is_the_calibrated_300_and_advisory(tmp_path):
    r = run(tmp_path, PACKED)
    assert r.returncode == 0 and "verdict=OK (PACKED = hot_bins >= 300 or vertical >= 600" in r.stdout      # 20 hot bins: far under the limit
    r = run(tmp_path, PACKED, {"OT_PACK_HBINS": "20"})
    assert r.returncode == 0 and "verdict=PACKED" in r.stdout                           # advisory: PACKED does not stop


@needs_tclsh
def test_stop_mode_and_off_switch(tmp_path):
    r = run(tmp_path, PACKED, {"OT_PACK_HBINS": "20", "OT_PACK_CHECK_STOP": "1"})
    assert r.returncode != 0 and "OT_PACK_CHECK: 20 bins" in r.stderr
    r = run(tmp_path, PACKED, {"OT_PACK_HBINS": "20", "OT_PACK_CHECK_STOP": "1", "OT_PACK_CHECK": "0"})
    assert r.returncode == 0 and "OT_PACK_CHECK off" in r.stdout


@needs_tclsh
def test_vertical_demand_counts_too(tmp_path):
    body = "for {set k 0} {$k < 320} {incr k} { mknet N$k 0 0 270 114000 }\nmkinst I0 MS 0 0\n"     # 320 x 5.7 um vertical against 1589 um of M3+M5
    r = run(tmp_path, body, {"OT_PACK_VBINS": "20"})
    assert r.returncode == 0 and "hot_bins=0 " in r.stdout and "vertical >= 1.0 of M3+M5: 20)" in r.stdout and "verdict=PACKED" in r.stdout


@needs_tclsh
def test_sparse_block_is_ok(tmp_path):
    r = run(tmp_path, SPARSE, {"OT_PACK_HBINS": "1"})
    assert r.returncode == 0 and "hot_bins=0 " in r.stdout and "verdict=OK" in r.stdout


def test_grt_pre_sources_the_check_guarded_and_generators_stage_it():
    s = (HERE / "grt_pre.tcl").read_text()
    i = s.index("source [file join $gp_dir pack_check.tcl]")
    assert i < s.index("source [file join $gp_dir vclk_corner.tcl]")            # before any repair / global route of the stage
    assert "catch {ot_pack_check grt}" in s and 'string match "OT_PACK_CHECK:*"' in s   # only its own STOP verdict is an error
    for f in ("gen_phys.py", "core_flow.py"):
        assert '"pack_check.tcl"' in (HERE / f).read_text(), f
