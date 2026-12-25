"""Exercise the sealed-macro PG jog on native OpenDB stack13 geometry."""

import os
from pathlib import Path
import shutil
import subprocess

import pytest


HERE = Path(__file__).resolve().parent
STACK = HERE.parents[1] / "physical" / "common_flow" / "stack13"
MACRO = """VERSION 5.8 ;
MACRO sealed
  CLASS BLOCK ;
  ORIGIN 0 0 ;
  SIZE 10 BY 30 ;
  SYMMETRY X Y ;
  PIN VDD
    DIRECTION INOUT ;
    USE POWER ;
    PORT
      LAYER M5 ;
      RECT 1.940 5 2.060 25 ;
    END
  END VDD
  PIN VSS
    DIRECTION INOUT ;
    USE GROUND ;
    PORT
      LAYER M5 ;
      RECT 6.940 5 7.060 25 ;
    END
  END VSS
  OBS
    LAYER M6 ;
    RECT 2.860 5 3.010 25 ;
  END
END sealed
END LIBRARY
"""
SEED = """VERSION 5.8 ;
DIVIDERCHAR "/" ;
BUSBITCHARS "[]" ;
DESIGN pg_jog ;
UNITS DISTANCE MICRONS 1000 ;
DIEAREA ( 0 0 ) ( 80000 80000 ) ;
VIAS 2 ;
- via5_6_120_288_1_2_58_322
  + VIARULE M6_M5 + CUTSIZE 24 288 + LAYERS M5 V5 M6
  + CUTSPACING 34 34 + ENCLOSURE 19 0 0 0 + ROWCOL 1 2 ;
- via6_7_288_288_4_1_322_66
  + VIARULE M7_M6 + CUTSIZE 288 32 + LAYERS M6 V6 M7
  + CUTSPACING 34 34 + ENCLOSURE 0 29 0 0 + ROWCOL 4 1 ;
END VIAS
COMPONENTS 1 ;
- u sealed + FIXED ( 30000 35000 ) N ;
END COMPONENTS
SPECIALNETS 2 ;
- VDD ( u VDD ) + USE POWER ;
- VSS ( u VSS ) + USE GROUND ;
END SPECIALNETS
END DESIGN
"""
JOG = """read_lef stack13.lef
read_lef macro.lef
read_def seed.def
source pg_macro_jog.tcl

set block [ord::get_db_block]
set m7 [[ord::get_db_tech] findLayer M7]
foreach {net_name centers} {VDD {{30500 288} {31600 200} {32700 288}} VSS {{32300 288} {38500 288}}} {
    set net [$block findNet $net_name]
    set wire [odb::dbSWire_create $net ROUTED]
    foreach strap $centers {
        lassign $strap center width
        odb::dbSBox_create $wire $m7 [expr {$center-$width/2}] 35000 [expr {$center+$width/2}] 65000 STRIPE
    }
}

set ::env(OT_PG_JOG_MIN_M6OBS) 1
ot_pg_macro_jog

foreach {net_name} {VDD VSS} {
    set net [$block findNet $net_name]
    foreach wire [$net getSWires] {
        foreach shape [$wire getWires] {
            if {[$shape isVia]} {
                set via [$shape getBlockVia]
                puts "JOG $net_name [$via getName] [$shape getViaXY]"
                set boxes {}
                foreach box [$via getBoxes] {
                    lappend boxes [list [[$box getTechLayer] getName] [$box xMin] [$box yMin] [$box xMax] [$box yMax]]
                }
                foreach box [lsort $boxes] { puts "FOOTPRINT [$via getName] $box" }
            } else {
                puts "STRIPE $net_name [[$shape getTechLayer] getName] [$shape xMin] [$shape yMin] [$shape xMax] [$shape yMax]"
            }
        }
    }
}
foreach name {via5_6_120_288_1_2_58_322 via6_7_288_288_4_1_322_66} {
    set params [[$block findVia $name] getViaParams]
    puts "SEED $name [$params getNumCutRows] [$params getNumCutCols]"
}
puts "JOG_DONE"
"""


@pytest.mark.parametrize("enabled", [False, True])
def test_jog_uses_single_cuts_and_keeps_the_fallback_same_net_seat(tmp_path, enabled):
    openroad = shutil.which("openroad")
    docker = shutil.which("docker")
    if not (openroad or docker):
        pytest.skip("OpenROAD and Docker are unavailable")
    (tmp_path / "macro.lef").write_text(MACRO)
    (tmp_path / "seed.def").write_text(SEED)
    (tmp_path / "jog.tcl").write_text(JOG)
    shutil.copyfile(STACK / "stack13.lef", tmp_path / "stack13.lef")
    shutil.copyfile(HERE / "pg_macro_jog.tcl", tmp_path / "pg_macro_jog.tcl")
    env = dict(os.environ)
    env.pop("OT_PG_JOG", None)
    if not enabled:
        env["OT_PG_JOG"] = "0"
    if openroad:
        command = [openroad]
    else:
        command = [
            docker, "run", "--rm", "--network", "none", "--memory", "1g",
            "-u", f"{os.getuid()}:{os.getgid()}", "-e", "OT_PG_JOG",
            "-v", f"{tmp_path}:/fixture:ro", "-w", "/fixture", "openroad/orfs:asap7lock",
            "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad",
        ]
    result = subprocess.run(
        [*command, "-no_init", "-threads", "1", "-exit", "jog.tcl"],
        cwd=tmp_path, env=env, capture_output=True, text=True, timeout=90,
    )
    assert result.returncode == 0 and "JOG_DONE" in result.stdout, result.stdout + result.stderr
    lines = result.stdout.splitlines()
    assert "SEED via5_6_120_288_1_2_58_322 1 2" in lines
    assert "SEED via6_7_288_288_4_1_322_66 4 1" in lines

    base = {
        "STRIPE VDD M7 30356 35000 30644 65000",
        "STRIPE VDD M7 31500 35000 31700 65000",
        "STRIPE VDD M7 32556 35000 32844 65000",
        "STRIPE VSS M7 32156 35000 32444 65000",
        "STRIPE VSS M7 38356 35000 38644 65000",
    }
    assert {ln for ln in lines if ln.startswith("STRIPE ") and " M7 " in ln} == base
    jogs = [ln for ln in lines if ln.startswith("JOG ")]
    bridges = {ln for ln in lines if ln.startswith("STRIPE ") and " M6 " in ln}
    if not enabled:
        assert not jogs and not bridges
        return
    assert "OT_PG_JOG u (sealed) orient=R0 m6obs=1 jogs=2 miss=0" in lines
    assert sorted(jogs) == [
        "JOG VDD via5_6_120_288_1_1_58_322 32000 40400",
        "JOG VDD via6_7_288_288_1_1_322_66 30500 40400",
        "JOG VSS via5_6_120_288_1_1_58_322 37000 40400",
        "JOG VSS via6_7_288_288_1_1_322_66 38500 40400",
    ]
    assert bridges == {
        "STRIPE VDD M6 30470 40256 32012 40544",
        "STRIPE VSS M6 36988 40256 38530 40544",
    }
    assert {ln for ln in lines if ln.startswith("FOOTPRINT ")} == {
        "FOOTPRINT via5_6_120_288_1_1_58_322 M5 -60 -144 60 144",
        "FOOTPRINT via5_6_120_288_1_1_58_322 M6 -12 -144 12 144",
        "FOOTPRINT via5_6_120_288_1_1_58_322 V5 -12 -144 12 144",
        "FOOTPRINT via6_7_288_288_1_1_322_66 M6 -144 -144 144 144",
        "FOOTPRINT via6_7_288_288_1_1_322_66 M7 -144 -16 144 16",
        "FOOTPRINT via6_7_288_288_1_1_322_66 V6 -144 -16 144 16",
    }
