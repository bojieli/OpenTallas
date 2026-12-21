from pathlib import Path
import shutil
import subprocess
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cts_row_seed as C  # noqa: E402

ARGS = "export DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer -max_displacement {300 300}\n"


def test_install_is_opt_in_and_preserves_hardlinks(tmp_path, monkeypatch):
    cfg = tmp_path / "config.mk"
    cfg.write_text(ARGS + "export PRE_CTS_TCL = /work/pre_cts.tcl\n")
    saved = cfg.read_bytes()
    (tmp_path / "original").hardlink_to(cfg)
    monkeypatch.delenv("OT_CTS_ROW_SEED", raising=False)
    assert not C.install(tmp_path)
    assert not (tmp_path / C.HOOK).exists()
    monkeypatch.setenv("OT_CTS_ROW_SEED", "1")
    with pytest.raises(ValueError, match="missing"):
        C.install(tmp_path)
    assert cfg.read_bytes() == saved
    (tmp_path / "pre_cts.tcl").write_text("puts ORIGINAL\n")
    assert C.install(tmp_path) and C.install(tmp_path)
    assert (tmp_path / "original").read_bytes() == saved
    assert cfg.read_text().count("override export PRE_CTS_TCL") == 1
    hook = tmp_path / C.HOOK
    assert hook.read_text().startswith("source /work/pre_cts.tcl\n")
    hook.write_text("stale")
    with pytest.raises(ValueError, match="fresh"):
        C.install(tmp_path)


def test_bad_chain_and_other_legalizer(tmp_path, monkeypatch):
    cfg = tmp_path / "config.mk"
    monkeypatch.setenv("OT_CTS_ROW_SEED", "1")
    cfg.write_text(ARGS + "override export DETAIL_PLACEMENT_ARGS =\n")
    assert not C.install(tmp_path)
    cfg.write_text(ARGS + "export PRE_CTS_TCL = /work/pre.tcl | invalid\n")
    with pytest.raises(ValueError, match="literal"):
        C.install(tmp_path)


MOCK = r"""
namespace eval ord {proc get_db_block {} {return block}}
proc block {op} {
    if {$op eq "getInsts"} {return $::instances}
    dict get {getRows row getRegions {} getGroups {} getBlockages {} getDbUnitsPerMicron 1000} $op
}
proc row {op} {dict get {getSite site getDirection HORIZONTAL getOrient R0 getSpacing 2 getBBox span} $op}
proc site {op} {dict get {getName s getClass CORE getWidth 2 getHeight 4} $op}
proc span {op} {dict get {xMin 0 yMin 0 xMax 20 yMax 4} $op}
proc box {x op} {dict get [list xMin $x yMin 0 xMax [expr {$x + 2}] yMax 4] $op}
proc master {op} {dict get {isCore 1 isBlock 0 getSite site getName BUFx8_ASAP7_75t_R} $op}
proc seq {op} {dict get {isCore 1 getName DFFHQNx3_ASAP7_75t_R} $op}
proc clockterm {op} {return clocknet}
proc clocknet {op} {return CLOCK}
proc badterm {op} {return NULL}
proc resetterm {op} {return resetnet}
proc resetnet {op} {return SIGNAL}
proc instance {name x status dnt group m op args} {
    if {$op eq "setLocation"} {puts "MOVE $name $args";return}
    if {$op eq "findITerm"} {
        if {$name eq "clkbuf_nc"} {return badterm}
        if {$name eq "clkbuf_reset" && $args eq "Y"} {return resetterm}
        return clockterm
    }
    dict get [list getName $name getLocation [list $x 0] getPlacementStatus $status \
      getMaster $m getGroup $group isDoNotTouch $dnt getOrient R0 getBBox box$x] $op
}
proc make {name x {status PLACED} {dnt 0} {group NULL} {m master}} {
    interp alias {} box$x {} box $x
    interp alias {} $name {} instance $name $x $status $dnt $group $m
    lappend ::instances $name
}
proc detailed_placement {args} {puts "NATIVE $args";return original}
make clkbuf_old 0
source cts_row_seed.tcl
make clkbuf_fixed 2 FIRM
make clkbuf_protected 4 PLACED 1
make clkbuf_group 6 PLACED 0 region
make clkbuf_sequential 8 PLACED 0 NULL seq
make resetbuf_x 10
make clkbuf_nc 16
make clkbuf_reset 18
"""


@pytest.mark.parametrize("add, moves", [
    ("make clkbuf_1 0; make delaybuf_2 0", ["MOVE clkbuf_1 12 0", "MOVE delaybuf_2 14 0"]),
    ("", []),
])
def test_new_clock_buffers_only_and_restore(tmp_path, monkeypatch, add, moves):
    monkeypatch.setenv("OT_CTS_ROW_SEED", "1")
    (tmp_path / "config.mk").write_text(ARGS)
    assert C.install(tmp_path)
    body = MOCK + add + """
if {[detailed_placement -x {2 3}] ne "original"} {error forwarding}
detailed_placement
if {[info exists ::ot_cts_seed::old]} {error leak}
"""
    (tmp_path / "run.tcl").write_text(body)
    p = subprocess.run(["tclsh", "run.tcl"], cwd=tmp_path, capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    out = p.stdout.splitlines()
    assert [s for s in out if s.startswith("MOVE ")] == moves
    assert out[-2:] == ["NATIVE -x {2 3}", "NATIVE "]
    assert p.stdout.count("OT_CTS_ROW_SEED preparing") == 1


@pytest.mark.skipif(not shutil.which("openroad"), reason="OpenROAD unavailable")
def test_synthetic_openroad_clock_chain(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_CTS_ROW_SEED", "1")
    (tmp_path / "config.mk").write_text(ARGS)
    assert C.install(tmp_path)
    (tmp_path / "case.lef").write_text("""VERSION 5.8 ;
UNITS
 DATABASE MICRONS 1000 ;
END UNITS
LAYER M1
 TYPE ROUTING ;
 DIRECTION HORIZONTAL ;
 PITCH 0.20 ;
 WIDTH 0.1 ;
END M1
SITE test
 CLASS CORE ;
 SIZE 1 BY 1 ;
END test
MACRO BUFx1_ASAP7_75t_R
 CLASS CORE ;
 ORIGIN 0 0 ;
 SIZE 1 BY 1 ;
 SYMMETRY X Y ;
 SITE test ;
 PIN A
 DIRECTION INPUT ;
 USE SIGNAL ;
 PORT
 LAYER M1 ;
 RECT 0.2 0.2 0.3 0.3 ;
 END
 END A
 PIN Y
 DIRECTION OUTPUT ;
 USE SIGNAL ;
 PORT
 LAYER M1 ;
 RECT 0.6 0.2 0.7 0.3 ;
 END
 END Y
END BUFx1_ASAP7_75t_R
END LIBRARY
""")
    (tmp_path / "case.def").write_text("""VERSION 5.8 ;
DESIGN test ;
UNITS DISTANCE MICRONS 1000 ;
DIEAREA ( 0 0 ) ( 1000000 1000 ) ;
ROW r test 0 0 N DO 1000 BY 1 STEP 1000 0 ;
COMPONENTS 1 ;
- clkbuf_original BUFx1_ASAP7_75t_R + PLACED ( 80000 0 ) N ;
END COMPONENTS
END DESIGN
""")
    (tmp_path / "test.tcl").write_text("""
read_lef case.lef
read_def case.def
source cts_row_seed.tcl
set b [ord::get_db_block]
set orig [$b findInst clkbuf_original]
set m [$orig getMaster]
set n [odb::dbNet_create $b testclk]
$n setSigType CLOCK
[$orig findITerm Y] connect $n
for {set i 0} {$i<7} {incr i} {
  set inst [odb::dbInst_create $b $m clkbuf_test_$i]
  $inst setPlacementStatus PLACED
  $inst setLocation 80000 0
  [$inst findITerm A] connect $n
  set n [odb::dbNet_create $b testclk_$i]
  $n setSigType CLOCK
  [$inst findITerm Y] connect $n
}
write_verilog before.v
detailed_placement
check_placement -verbose
if {[$orig getLocation] ne "80000 0"} {error "original buffer displaced"}
write_verilog after.v
""")
    out = subprocess.run(["openroad", "-no_init", "-threads", "1", "-exit", "test.tcl"],
                         cwd=tmp_path, capture_output=True, text=True, timeout=30)
    assert out.returncode == 0, out.stdout + out.stderr
    assert "OT_DPL_ROW_SEED moved 7 of 7" in out.stdout
    assert (tmp_path / "before.v").read_bytes() == (tmp_path / "after.v").read_bytes()


@pytest.mark.parametrize("line", [
    "export PRE_CTS_TCL := /work/pre_cts.tcl",
    "export PRE_CTS_TCL ?= /work/pre_cts.tcl",
    "export PRE_CTS_TCL += /work/pre_cts.tcl",
    "PRE_CTS_TCL = /work/pre_cts.tcl",
    "override export PRE_CTS_TCL = /work/pre_cts.tcl\nexport PRE_CTS_TCL = /work/second.tcl",
    "override export DETAIL_PLACEMENT_ARGS :=",
    "override export DETAIL_PLACEMENT_ARGS =\n" + ARGS,
    "export PRE_CTS_TCL = " + chr(92) + "\n /work/pre_cts.tcl",
    "export OTHER = " + chr(92) + "\n export PRE_CTS_TCL = /work/pre_cts.tcl",
    "export DETAIL_PLACEMENT_ARGS = $(OTHER) -use_diamond_legalizer",
    "ifdef OTHER\nexport PRE_CTS_TCL = /work/pre_cts.tcl\nendif",
])
def test_ambiguous_make_assignment_is_read_only(tmp_path, monkeypatch, line):
    monkeypatch.setenv("OT_CTS_ROW_SEED", "1")
    for name in ("pre_cts.tcl", "second.tcl"):
        (tmp_path / name).write_text("puts ORIGINAL\n")
    (tmp_path / "config.mk").write_text(ARGS + line + "\n")
    before = {p.name: p.read_bytes() for p in tmp_path.iterdir()}
    with pytest.raises(ValueError):
        C.install(tmp_path)
    assert before == {p.name: p.read_bytes() for p in tmp_path.iterdir()}


def test_comments_cannot_select_diamond(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_CTS_ROW_SEED", "1")
    cfg = tmp_path / "config.mk"
    cfg.write_text(ARGS + "export DETAIL_PLACEMENT_ARGS = -other # -use_diamond_legalizer\n")
    saved = cfg.read_bytes()
    assert not C.install(tmp_path)
    assert cfg.read_bytes() == saved
    assert not (tmp_path / C.HOOK).exists()
