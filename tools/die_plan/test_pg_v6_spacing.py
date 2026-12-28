"""pg_v6_spacing.tcl: supply vias with V6 rows at 34 nm go to 46 nm inside the same M6 height; others are untouched."""
import shutil
import subprocess
from pathlib import Path

import pytest

import m1v1_wire

HERE = Path(__file__).resolve().parent

STUB = """
namespace eval ord {proc get_db_block {} {return block}}
proc block {cmd args} { if {$cmd eq "getDbUnitsPerMicron"} {return 1000}; return $::vias }
proc cut {cmd} { return $::cutname }
# a via: rows cols xsp ysp yh enc; params object edits a copy until setViaParams
proc mkvia {name rows cols xsp ysp bottom {layer V6}} {
  array set ::v$name [list rows $rows cols $cols xsp $xsp ysp $ysp h 32 w 32 bot $bottom xb 2 xt 2 layer $layer]
  proc $name {cmd args} [string map [list @ $name] {
    switch $cmd { hasParams {return 1} getName {return @} getViaParams {array unset ::p; array set ::p [array get ::v@]; return params}
                  setViaParams {array set ::v@ [array get ::p]} }
  }]
}
proc params {cmd args} {
  switch $cmd {
    getCutLayer {return layer_} getNumCutRows {return $::p(rows)} getNumCutCols {return $::p(cols)}
    getXCutSpacing {return $::p(xsp)} getYCutSpacing {return $::p(ysp)} getYCutSize {return $::p(h)}
    getYBottomEnclosure {return $::p(bot)} setYCutSpacing {set ::p(ysp) [lindex $args 0]}
    setYBottomEnclosure {set ::p(bot) [lindex $args 0]} setNumCutRows {set ::p(rows) [lindex $args 0]}
    getXCutSize {return $::p(w)} getXBottomEnclosure {return $::p(xb)} getXTopEnclosure {return $::p(xt)}
    setXBottomEnclosure {set ::p(xb) [lindex $args 0]} setXTopEnclosure {set ::p(xt) [lindex $args 0]}
    setNumCutCols {set ::p(cols) [lindex $args 0]} setXCutSpacing {set ::p(xsp) [lindex $args 0]}
  }
}
proc layer_ {cmd} {return $::p(layer)}
"""


def run(tmp_path, body):
    (tmp_path / "t.tcl").write_text(STUB + body)
    return subprocess.run(["tclsh", str(tmp_path / "t.tcl")], capture_output=True, text=True)


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_narrow_rows_are_respaced_once_and_others_left(tmp_path):
    tcl = HERE / "pg_v6_spacing.tcl"
    r = run(tmp_path, "mkvia a 4 1 34 34 29\nmkvia ok 4 1 46 46 11\nmkvia other 4 1 34 34 29 V5\nset ::vias {a ok other}\n"
            "source {%s}\nsource {%s}\nputs \"END $va(ysp) $va(bot) $vok(ysp) $vother(ysp)\"\n" % (tcl, tcl))
    assert r.returncode == 0, r.stderr
    assert r.stdout.split("END ")[1].split() == ["46", "11", "46", "34"]
    assert r.stdout.count("vias changed: 1") == 1 and r.stdout.count("vias changed: 0") == 1


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_a_box_too_low_for_four_rows_loses_one(tmp_path):
    # via6_7_288_269 on QC tiles: 4 rows at 34 nm in a 269 nm M6 box; at 46 nm only 3 fit: (269 - 188) / 2 = 40
    r = run(tmp_path, "mkvia a 4 1 34 34 19\nset ::vias {a}\nsource {%s}\nputs \"END $va(rows) $va(ysp) $va(bot)\"\n"
            % (HERE / "pg_v6_spacing.tcl"))
    assert r.returncode == 0, r.stderr
    assert r.stdout.split("END ")[1].split() == ["3", "46", "40"]


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_a_box_too_low_for_one_row_stops(tmp_path):
    r = run(tmp_path, "mkvia a 2 1 34 34 -25\nset ::vias {a}\nsource {%s}\n" % (HERE / "pg_v6_spacing.tcl"))
    assert r.returncode and "not one row fits" in r.stderr


def test_wire_copies_the_via_file(tmp_path):
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\n")
    m1v1_wire.install(tmp_path)
    assert (tmp_path / "pg_v6_spacing.tcl").read_bytes() == (HERE / "pg_v6_spacing.tcl").read_bytes()
    assert "pg_v6_spacing.tcl" in (tmp_path / "m1v1_route_rules.tcl").read_text()


def test_regstrip_copies_the_via_file():
    assert '"$T/pg_v6_spacing.tcl"' in (HERE / "regstrip" / "flow.sh").read_text()


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_columns_at_34_nm_drop_one_and_keep_the_boxes(tmp_path):
    # via6_7_192_288_4_3 on QC tiles: 3 columns span 164 nm; at 46 nm two fit inside it, both enclosures grow 27
    r = run(tmp_path, "mkvia a 4 3 34 34 29\nset ::vias {a}\nsource {%s}\n"
            "puts \"END $va(cols) $va(xsp) $va(xb) $va(xt) $va(rows) $va(ysp) $va(bot)\"\n" % (HERE / "pg_v6_spacing.tcl"))
    assert r.returncode == 0, r.stderr
    assert r.stdout.split("END ")[1].split() == ["2", "46", "29", "29", "4", "46", "11"]
