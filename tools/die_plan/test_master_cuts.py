"""master_cuts: the data file, the hook and the script's step on a stand-in for the layout database (COORD 12-25: a new LEF does nothing after floorplan)"""
import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import master_cuts as M  # noqa: E402

LEF = """VERSION 5.8 ;
MACRO core
  CLASS BLOCK ;
  SIZE 2.000 BY 1.000 ;
  PIN a
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M4 ;
        RECT 0.000 0.100 0.200 0.124 ;
    END
  END a
  OBS
    LAYER M4 ;
      RECT 0.300 0.000 2.000 1.000 ;
%s  END
END core
END LIBRARY
"""
CUT = "    LAYER V4 ;\n      RECT 0.100 0.100 0.124 0.124 ;\n      RECT 0.500 0.100 0.524 0.124 ;\n"


def sha(t):
    return hashlib.sha256(t.encode()).hexdigest()


@pytest.fixture
def kit(tmp_path):
    k, v = tmp_path / "kit", tmp_path / "ready"
    (k / "macros").mkdir(parents=True)
    old, new = LEF % "", LEF % CUT
    (k / "macros/core.lef").write_text(old)
    (v / sha(old)[:12]).mkdir(parents=True)
    (v / sha(old)[:12] / "core.lef").write_text(new)
    (v / "manifest.tsv").write_text("folder\tname\tbase_sha256\tnew_sha256\tdb_sha256\n" + "\t".join((sha(old)[:12], "core.lef", sha(old), sha(new), "d" * 64)) + "\n")
    return k, v


def test_prep_takes_the_proven_view_for_the_present_and_for_an_exchanged_file(kit):
    k, v = kit
    assert M.prep(k, v) == 0
    want = (k / M.DATA).read_text()
    assert want.splitlines()[0] == "M core 2000 1000" and "O V4 100 100 124 124" in want and "P a M4 0 100 200 124" in want
    (k / "macros/core.lef").write_text(LEF % CUT)          # the red control of COORD: files swapped, the database still old
    (k / M.DATA).unlink()
    assert M.prep(k, v) == 0 and (k / M.DATA).read_text() == want


def test_prep_reports_a_view_that_was_never_compared(kit):
    k, v = kit
    (k / "macros/two.lef").write_text((LEF % "").replace("core", "two"))
    said = []
    assert M.prep(k, v, said.append) == 0 and any(s.startswith("not listed") for s in said)
    old = (k / "macros/core.lef").read_text()
    (k / "macros/core.lef").write_text(old + "\n")
    with pytest.raises(ValueError, match="no core with a proven view"):
        M.prep(k, v)


def test_prep_stops_on_a_changed_hand_out_file(kit):
    k, v = kit
    next(v.glob("*/core.lef")).write_text("x")
    with pytest.raises(ValueError, match="listed sha256"):
        M.prep(k, v)


def test_hook_keeps_the_kits_own_hook_and_the_file_time(kit):
    k, v = kit
    M.prep(k, v)
    cfg = k / "config.mk"
    cfg.write_text("export PRE_GLOBAL_ROUTE_TCL = /work/a.tcl\noverride export PRE_GLOBAL_ROUTE_TCL = /work/b.tcl\n")
    os.utime(cfg, (1000, 1000))
    assert M.hook(k) == 0 and M.hook(k) == 0
    assert cfg.stat().st_mtime == 1000 and cfg.read_text().count(M.HOOK) == 1
    assert cfg.read_text().rstrip().endswith("/work/" + M.HOOK)
    ls = (k / M.HOOK).read_text().splitlines()
    assert ls[1:] == ["source /work/master_cuts.tcl", "source /work/b.tcl"] and (k / "master_cuts.tcl").is_file()


FAKE = r"""
# a stand-in for the odb: one master 'core' with one pin; boxes are lists {layer x1 y1 x2 y2}
set ::obs {{M4 300 0 2000 1000}}; set ::pins {{M4 0 100 200 124}}; set ::size {2000 1000}
proc box {l args} { switch -- [lindex $args 0] { getTechLayer {return [list layer [lindex $l 0]]} xMin {return [lindex $l 1]} yMin {return [lindex $l 2]} xMax {return [lindex $l 3]} yMax {return [lindex $l 4]} } }
proc layer {n a} { switch -- $a { getName {return $n} getType {return [expr {[string match V* $n] ? "CUT" : "ROUTING"}]} } }
proc lib {a} { return 1000 }
proc mpin {a} { set r {}; foreach b $::pins {lappend r [list box $b]}; return $r }
proc mterm {a} { switch -- $a { getName {return a} getMPins {return mpin} } }
proc master {a} { switch -- $a { getName {return core} getLib {return lib} getWidth {return [lindex $::size 0]} getHeight {return [lindex $::size 1]} getMTerms {return mterm} getObstructions { set r {}; foreach b $::obs {lappend r [list box $b]}; return $r } } }
proc tech {a n} { return [list layer $n] }
proc db {a n} { return [expr {$n eq "core" ? "master" : "NULL"}] }
namespace eval ord { proc get_db {} {return db}; proc get_db_tech {} {return tech} }
namespace eval odb { proc dbBox_create {m l args} { lappend ::obs [concat [$l getName] $args] } }
# the real objects are single words; here they are command prefixes
rename unknown _unknown; proc unknown {c args} { if {[llength $c] > 1} { return [uplevel 1 $c $args] }; uplevel 1 [list _unknown $c {*}$args] }
"""


def run_tcl(k, body):
    t = k / "t.tcl"
    t.write_text(FAKE + body)
    return subprocess.run(["tclsh", str(t)], capture_output=True, text=True, env=dict(os.environ, OT_MC_DATA=str(k / M.DATA)))


@pytest.mark.skipif(not shutil.which("tclsh"), reason="tclsh")
def test_step_adds_only_what_is_missing_and_refuses_another_view(kit):
    k, v = kit
    M.prep(k, v)
    src = f"source {HERE / 'master_cuts.tcl'}\n"
    r = run_tcl(k, src + "puts \"N [llength $::obs]\"; otmc::run $::env(OT_MC_DATA) 1; puts \"N [llength $::obs]\"\n")
    assert r.returncode == 0, r.stderr
    assert "2 blockages added" in r.stdout and r.stdout.count("N 3") == 2 and " 0 changed, 0 blockages added" in r.stdout
    for change in ("set ::pins {{M4 0 100 400 124}}", "set ::size {2000 1001}", "lappend ::obs {M5 0 0 5 5}", "lappend ::pins {M4 0 300 200 324}", "set ::pins {}"):
        r = run_tcl(k, change + f"\nset n [llength $::obs]; if {{![catch {{{src.strip()}}} e]}} {{puts ACCEPTED}}; puts $e; puts \"SAME [expr {{$n == [llength $::obs]}}]\"\n")
        assert "ACCEPTED" not in r.stdout and "nothing was changed" in r.stdout and "SAME 1" in r.stdout, (change, r.stdout, r.stderr)


def test_script_reads_back_before_it_exchanges_the_file():
    s = (HERE / "master_cuts.sh").read_text()
    assert subprocess.run(["bash", "-n", str(HERE / "master_cuts.sh")]).returncode == 0
    assert s.index("KIT IN USE") < s.index("or apply.log") < s.index("or readback.log") < s.index('mv "$B/$N.odb"')
