"""ROWLESS 12-24: plan key rowless_block -> three chained hooks.  The Tcl is run under tclsh against a small mock of the odb API (a core with one cut row)."""
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys as G  # noqa: E402

CFG = ("export PRE_GLOBAL_PLACE_TCL = /work/face_flops.tcl\nexport PRE_DETAIL_PLACE_TCL = /work/dpl_unstick_chain.tcl\n"
       "export POST_DETAIL_PLACE_TCL = /work/post_dpl_stnreach_chain.tcl\n")


def kit(tmp, cfg=CFG):
    (tmp / "config.mk").write_text(cfg)
    return tmp


def test_key_absent_writes_nothing_and_keeps_config_bytes(tmp_path):
    kit(tmp_path)
    before = (tmp_path / "config.mk").read_bytes()
    assert G.install_rowless_block(tmp_path, "t", {}) is None and G.install_rowless_block(tmp_path, "t", {"rowless_block": None}) is None
    assert (tmp_path / "config.mk").read_bytes() == before and sorted(p.name for p in tmp_path.iterdir()) == ["config.mk"]


def test_each_hook_chains_the_kits_own_hook_of_its_slot(tmp_path):
    kit(tmp_path)
    assert G.install_rowless_block(tmp_path, "t", {"rowless_block": {}}) == ("rowless_block_pre.tcl", "rowless_block_release.tcl", "rowless_block_post.tcl")
    pre, rel, post = [(tmp_path / n).read_text() for n in ("rowless_block_pre.tcl", "rowless_block_release.tcl", "rowless_block_post.tcl")]
    assert "source /work/face_flops.tcl" in pre and "source /work/dpl_unstick_chain.tcl" in rel and "source /work/post_dpl_stnreach_chain.tcl" in post
    assert "dpl_unstick" not in pre and "face_flops" not in rel and "@GBASE@" not in pre and "@DBASE@" not in rel and "@PCHAIN@" not in post and "@ENV@" not in pre + rel + post
    cfg = (tmp_path / "config.mk").read_text()
    for var, f in (("PRE_GLOBAL_PLACE_TCL", "pre"), ("PRE_DETAIL_PLACE_TCL", "release"), ("POST_DETAIL_PLACE_TCL", "post")):
        assert f"override export {var} = /work/rowless_block_{f}.tcl" in cfg
    assert "set ::env(OT_ROWLESS_MINW) 1.08" in pre and "set ::env(OT_ROWLESS_MAXN) 20000" in pre and "set ::env(OT_ROWLESS_FIXED) 1" in rel


def test_a_kit_without_hooks_has_nothing_to_chain_and_the_values_come_from_the_key(tmp_path):
    kit(tmp_path, "export X = 1\n")
    G.install_rowless_block(tmp_path, "t", {"rowless_block": {"minw_um": 2.16, "maxn": 50, "fixed": False}})
    pre, rel, post = [(tmp_path / n).read_text() for n in ("rowless_block_pre.tcl", "rowless_block_release.tcl", "rowless_block_post.tcl")]
    assert "source /work/" not in pre and "@GBASE@" not in pre and "@DBASE@" not in rel and "@PCHAIN@" not in post
    assert "OT_ROWLESS_MINW) 2.16" in pre and "OT_ROWLESS_MAXN) 50" in pre and "OT_ROWLESS_FIXED) 0" in rel


@pytest.mark.parametrize("bad", [{"minw_um": 0}, {"maxn": 0}, {"colour": 1}, "yes"])
def test_bad_values_are_refused(bad):
    with pytest.raises(ValueError):
        G.rowless_block_cfg({"rowless_block": bad})


MOCK = r"""
namespace eval ::ord {}
namespace eval ::odb {}
set ::created {}
set ::destroyed {}
proc obj {name d} { set ::OBJ($name) $d; proc $name {m args} {
    set n [lindex [info level 0] 0]; if {[dict exists $::OBJ($n) $m]} { return [dict get $::OBJ($n) $m] }; error "$n: no method $m" } }
proc ::ord::get_db_block {} { return BLK }
proc ::odb::dbBlockage_create {b x0 y0 x1 y1} { lappend ::created [list $x0 $y0 $x1 $y1]; return bk[llength $::created] }
proc ::odb::dbBlockage_destroy {b} { lappend ::destroyed $b }
obj CORE {xMin 0 xMax 100000 yMin 0 yMax 20000}
obj BB0 {xMin 0 xMax 40000 yMin 0 yMax 10000}
obj BB1 {xMin 60000 xMax 100000 yMin 0 yMax 10000}
obj BB2 {xMin 0 xMax 100000 yMin 10000 yMax 20000}
obj ROW0 {getBBox BB0}
obj ROW1 {getBBox BB1}
obj ROW2 {getBBox BB2}
obj BLK {getDbUnitsPerMicron 1000 getCoreArea CORE getRows {ROW0 ROW1 ROW2} getInsts {} getBlockages {}}
"""


def run_tcl(script, tmp):
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    (tmp / "mock.tcl").write_text(MOCK + script)
    r = subprocess.run(["tclsh", str(tmp / "mock.tcl")], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stdout + r.stderr
    return r.stdout


def pre_run(tmp, minw=1.08, maxn=20000, rows_extra=""):
    kit(tmp, "export PRE_GLOBAL_PLACE_TCL = " + str(tmp / "kit_pre.tcl") + "\n")
    (tmp / "kit_pre.tcl").write_text('puts "KIT_PRE_RAN"\n')
    G.install_rowless_block(tmp, "t", {"rowless_block": {"minw_um": minw, "maxn": maxn}})
    hook = (tmp / "rowless_block_pre.tcl").read_text().replace("/work/", str(tmp) + "/")
    return run_tcl(rows_extra + hook + "\nputs \"CREATED $::created\"\n", tmp)


def test_pre_hook_blocks_exactly_the_cut_row_gap_and_runs_the_kits_hook_first(tmp_path):
    out = pre_run(tmp_path)
    assert out.index("KIT_PRE_RAN") < out.index("OT_ROWLESS core")
    assert "CREATED {40000 0 60000 10000}" in out and "created 1 blockage(s)" in out
    assert "core-rows-macros-blocked = 0.000 % of core" in out
    assert (tmp_path / "rowless_boxes.txt").read_text().split() == ["40000", "0", "60000", "10000"]


def test_a_row_segment_narrower_than_minw_counts_as_row_less(tmp_path):
    out = pre_run(tmp_path, minw=50.0)             # 50 um: the two 40 um row segments are too narrow to count, so the whole lower band is one blockage
    assert "CREATED {0 0 100000 10000}" in out and "created 1 blockage(s)" in out


CUT2 = "obj BB2 {xMin 0 xMax 40000 yMin 10000 yMax 20000}\n"      # the upper row is cut too: two blockages


def test_more_boxes_than_maxn_does_nothing_and_says_so(tmp_path):
    out = pre_run(tmp_path, maxn=2, rows_extra=CUT2)
    assert "created 2 blockage(s)" in out and "{40000 0 60000 10000}" in out and "{40000 10000 100000 20000}" in out
    (tmp_path / "x").mkdir()
    out = pre_run(tmp_path / "x", maxn=1, rows_extra=CUT2)
    assert "boxes exceeded: hook does nothing" in out and out.strip().endswith("CREATED")


MACRO = ("obj MAST {isBlock 1}\nobj MBB {xMin 40000 xMax 60000 yMin 0 yMax 10000}\nobj INST {getMaster MAST getBBox MBB}\n"
         "obj BLK {getDbUnitsPerMicron 1000 getCoreArea CORE getRows {ROW0 ROW1 ROW2} getInsts {INST} getBlockages {}}\n")


def test_area_under_a_macro_is_not_blocked(tmp_path):
    out = pre_run(tmp_path, rows_extra=MACRO)
    assert "macros 200 " in out and "created" not in out.replace("OT_ROWLESS created", "") and "CREATED \n" in out + "\n"
    assert "core-rows-macros-blocked = 0.000 % of core" in out


def test_release_hook_removes_only_its_own_blockages_then_runs_the_kits_hook(tmp_path):
    kit(tmp_path, "export PRE_DETAIL_PLACE_TCL = " + str(tmp_path / "kit_dpl.tcl") + "\n")
    (tmp_path / "kit_dpl.tcl").write_text('puts "KIT_DPL_RAN"\n')
    G.install_rowless_block(tmp_path, "t", {"rowless_block": {"fixed": False}})
    (tmp_path / "rowless_boxes.txt").write_text("40000 0 60000 10000\n")
    hook = (tmp_path / "rowless_block_release.tcl").read_text().replace("/work/", str(tmp_path) + "/")
    mock = ("obj BBA {xMin 40000 xMax 60000 yMin 0 yMax 10000}\nobj BBB {xMin 1 xMax 2 yMin 3 yMax 4}\nobj BKA {getBBox BBA}\nobj BKB {getBBox BBB}\n"
            "obj BLK {getDbUnitsPerMicron 1000 getCoreArea CORE getRows {ROW0 ROW1 ROW2} getInsts {} getBlockages {BKA BKB}}\n")
    out = run_tcl(mock + hook + "\nputs \"DESTROYED $::destroyed\"\n", tmp_path)
    assert "released 1 blockage(s)" in out and "DESTROYED BKA" in out and "BKB" not in out.split("DESTROYED")[1]
    assert out.index("released") < out.index("KIT_DPL_RAN") and "off rows after global placement: 0 of 0" in out
