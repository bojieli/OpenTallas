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
  array set ::v$name [list rows $rows cols $cols xsp $xsp ysp $ysp h 32 bot $bottom layer $layer]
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
    setYBottomEnclosure {set ::p(bot) [lindex $args 0]}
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
def test_rows_that_do_not_fit_stop(tmp_path):
    r = run(tmp_path, "mkvia a 4 1 34 34 20\nset ::vias {a}\nsource {%s}\n" % (HERE / "pg_v6_spacing.tcl"))
    assert r.returncode and "do not fit" in r.stderr


def test_wire_copies_the_via_file(tmp_path):
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\n")
    m1v1_wire.install(tmp_path)
    assert (tmp_path / "pg_v6_spacing.tcl").read_bytes() == (HERE / "pg_v6_spacing.tcl").read_bytes()
    assert "pg_v6_spacing.tcl" in (tmp_path / "m1v1_route_rules.tcl").read_text()
