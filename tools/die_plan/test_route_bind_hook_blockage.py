"""HOOK-BLOCKAGE gate (COORD 12-24): the router check refuses a database that still holds placement blockages of the rowless_block hook."""
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import route_bind as RB  # noqa: E402
from test_route_bind_check_exempt import Check, CLEAN_LOG  # noqa: E402,F401


def test_the_check_script_counts_the_hooks_blockages_by_its_record_and_names_the_line():
    t = RB.CHECK_TCL
    assert "OT_HOOK_BLOCKAGES" in t and "ot_rowless_boxes" in t and "ot_rowless_fixed" in t and t.index("OT_HOOK_BLOCKAGES") < t.index("OT_OBS ")


def test_tcl_counts_only_blockages_in_the_record(tmp_path):
    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("tclsh unavailable")
    mock = r"""
namespace eval ::ord {proc get_db_block {} {return BLK}}
namespace eval ::odb {}
set ::PROP [dict create ot_rowless_boxes "1,2,3,4" ot_rowless_fixed "9,9,10,10;5,5,6,6"]
proc ::odb::dbStringProperty_find {b n} { if {[dict exists $::PROP $n]} { proc ::P_$n {m} "return \[dict get \$::PROP $n\]"; return ::P_$n }; return NULL }
proc bb {n x0 y0 x1 y1} { proc ::$n {m} "switch \$m { xMin {return $x0} yMin {return $y0} xMax {return $x1} yMax {return $y1} }" }
proc bk {n box} { proc ::$n {m} "return $box" }
bb B1 1 2 3 4; bb B2 9 9 10 10; bb B3 7 7 8 8; bk K1 B1; bk K2 B2; bk K3 B3
proc BLK {m} { return {K1 K2 K3} }
"""
    s = tmp_path / "hb.tcl"
    s.write_text(mock + RB.HOOK_BLK_TCL)
    p = subprocess.run([tclsh, str(s)], capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    assert "OT_HOOK_BLOCKAGES 2\n" in p.stdout


def test_a_log_with_hook_blockages_is_refused_and_a_log_with_none_is_not(tmp_path, monkeypatch):
    c = Check(tmp_path, monkeypatch)
    orig = RB.run_logged
    for n, refused in ((0, False), (1, True), (3, True)):
        def runner(cmd, log, n=n):
            work = Path(next(a.split("source=")[1].split(",")[0] for a in cmd if "target=/w" in a))
            (work / "check.drc.rpt").write_text("")
            (work / "after.odb").write_text("copy of the database")
            Path(log).write_text("OT_OBSTRUCTIONS 0\nOT_HOOK_BLOCKAGES %d\n%sOT_CHECK_DONE\n" % (n, CLEAN_LOG))
            return 0
        if refused:
            with pytest.raises(RB.Refused) as e:
                RB.check_only(c.p, "img", runner=runner, mem=8)
            assert "hook blockage left" in str(e.value)
        else:
            RB.check_only(c.p, "img", runner=runner, mem=8)


def run_with_log(tmp_path, monkeypatch, lines):
    c = Check(tmp_path, monkeypatch)

    def runner(cmd, log, lines=lines):
        work = Path(next(a.split("source=")[1].split(",")[0] for a in cmd if "target=/w" in a))
        (work / "check.drc.rpt").write_text("")
        (work / "after.odb").write_text("copy of the database")
        Path(log).write_text("OT_OBSTRUCTIONS 0\n%s%sOT_CHECK_DONE\n" % (lines, CLEAN_LOG))
        return 0
    return RB.check_only(c.p, "img", runner=runner, mem=8)


def test_a_check_log_without_the_count_line_is_refused(tmp_path, monkeypatch):
    with pytest.raises(RB.Refused) as e:
        run_with_log(tmp_path, monkeypatch, "")
    assert "no OT_HOOK_BLOCKAGES line" in str(e.value)


@pytest.mark.parametrize("lines", ["OT_HOOK_BLOCKAGES 0\nOT_HOOK_BLOCKAGES 2\n", "OT_HOOK_BLOCKAGES 2\nOT_HOOK_BLOCKAGES 0\n"])
def test_every_count_line_counts_not_the_first_or_the_last(tmp_path, monkeypatch, lines):
    with pytest.raises(RB.Refused) as e:
        run_with_log(tmp_path, monkeypatch, lines)
    assert "hook blockage left" in str(e.value)


def test_an_error_text_instead_of_a_count_is_no_count(tmp_path, monkeypatch):
    with pytest.raises(RB.Refused) as e:
        run_with_log(tmp_path, monkeypatch, "OT_HOOK_BLOCKAGES ERROR invalid command\n")
    assert "no OT_HOOK_BLOCKAGES line" in str(e.value)


@pytest.mark.parametrize("junk", ["XOT_HOOK_BLOCKAGES 5\n", "note OT_HOOK_BLOCKAGES 5\n", "OT_HOOK_BLOCKAGES 5 extra\n", "OT_HOOK_BLOCKAGES5\n",
                                  "puts OT_HOOK_BLOCKAGES 5\n", "OT_HOOK_BLOCKAGES  -3\n"])
def test_text_that_merely_contains_the_key_is_not_the_count(tmp_path, monkeypatch, junk):
    with pytest.raises(RB.Refused) as e:                           # alone it is no count line at all
        run_with_log(tmp_path, monkeypatch, junk)
    assert "no OT_HOOK_BLOCKAGES line" in str(e.value) and "hook blockage left" not in str(e.value)
    run_with_log(tmp_path, monkeypatch, "OT_HOOK_BLOCKAGES 0\n" + junk)    # beside a true zero count it neither counts nor refuses


def test_a_count_line_with_trailing_blanks_still_counts(tmp_path, monkeypatch):
    with pytest.raises(RB.Refused) as e:
        run_with_log(tmp_path, monkeypatch, "OT_HOOK_BLOCKAGES 2  \n")
    assert "holds 2 placement" in str(e.value)


def test_exactly_one_leftover_blockage_is_refused_with_its_count(tmp_path, monkeypatch):
    with pytest.raises(RB.Refused) as e:
        run_with_log(tmp_path, monkeypatch, "OT_HOOK_BLOCKAGES 1\n")
    assert "holds 1 placement" in str(e.value)


def test_a_db_without_the_properties_counts_zero_and_passes(tmp_path, monkeypatch):
    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("tclsh unavailable")
    mock = r"""
namespace eval ::ord {proc get_db_block {} {return BLK}}
namespace eval ::odb {}
proc ::odb::dbStringProperty_find {b n} { return NULL }
proc bb {n x0 y0 x1 y1} { proc ::$n {m} "switch \$m { xMin {return $x0} yMin {return $y0} xMax {return $x1} yMax {return $y1} }" }
proc bk {n box} { proc ::$n {m} "return $box" }
bb B1 1 2 3 4; bk K1 B1
proc BLK {m} { return {K1} }
"""
    s = tmp_path / "hbn.tcl"
    s.write_text(mock + RB.HOOK_BLK_TCL)
    p = subprocess.run([tclsh, str(s)], capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    assert p.stdout == "OT_HOOK_BLOCKAGES 0\n"
    run_with_log(tmp_path / "run", monkeypatch, p.stdout)            # the same count through check_only: zero is no refusal
