"""Native OpenDB controls for the HGI V6 local reset split."""
import os
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
OPENROAD = os.getenv("OPENROAD_BIN") or shutil.which("openroad")
Q = "u_bound.u_rrl_401/q$_DFF_P_"
INV = "u_bound.u_rrl_401/_1_"
SINKS = [f"u_bound.u_ft_ft2_o_{i}/eq$_DFF_PN0_" for i in (6, 7)]
BUF = "BUFx6f_ASAP7_75t_L"
NOT = "INVx3_ASAP7_75t_R"
DFF = "DFFASRHQNx1_ASAP7_75t_R"
FF = "DFFHQNx3_ASAP7_75t_R"


def fixture(where, fault):
    lef = """VERSION 5.8 ;
BUSBITCHARS "[]" ;
DIVIDERCHAR "/" ;
UNITS
 DATABASE MICRONS 1000 ;
END UNITS
MANUFACTURINGGRID 0.001 ;
LAYER M1
 TYPE ROUTING ;
 DIRECTION HORIZONTAL ;
 PITCH 0.2 ;
 WIDTH 0.08 ;
 SPACING 0.08 ;
END M1
SITE core
 CLASS CORE ;
 SYMMETRY Y ;
 SIZE 1 BY 1 ;
END core
"""
    for master in [FF, DFF, NOT, BUF, "FILL"]:
        kind = "CORE SPACER" if master == "FILL" else "CORE"
        width = 2 if master == NOT else 1
        lef += f"""MACRO {master}
 CLASS {kind} ;
 ORIGIN 0 0 ;
 SIZE {width} BY 1 ;
 SYMMETRY X Y ;
 SITE core ;
"""
        for pin in (["QN"] if master == FF else ["RESETN"] if master == DFF else
                    [] if master == "FILL" else ["A", "Y", "VDD", "VSS"]):
            direction = {"Y": "OUTPUT", "QN": "OUTPUT", "VDD": "INOUT", "VSS": "INOUT"}.get(pin, "INPUT")
            use = {"VDD": "POWER", "VSS": "GROUND"}.get(pin, "SIGNAL")
            lef += f""" PIN {pin}
  DIRECTION {direction} ;
  USE {use} ;
  PORT
   LAYER M1 ;
   RECT 0.1 0.4 0.3 0.6 ;
  END
 END {pin}
"""
        lef += f"END {master}\n"
    (where/"mini.lef").write_text(lef+"END LIBRARY\n")
    comps = [(Q, FF, 60), (INV, NOT, 1120), ("place238879", BUF, 1150),
             (SINKS[0], DFF, 5), (SINKS[1], DFF, 6), ("fill0", "FILL", 8),
             ("fill1", "FILL", 10 if fault == "gap" else 9)]
    comps.extend((f"buf{i}", NOT if i == 4 and fault == "logic" else BUF, 80+i*60) for i in range(15))
    netlist = [(Q, "QN", "buf0", "A")]
    netlist.extend((f"buf{i}", "Y", f"buf{i+1}" if i < 14 else INV, "A") for i in range(15))
    text = f"""VERSION 5.8 ;
DIVIDERCHAR "/" ;
BUSBITCHARS "[]" ;
DESIGN test ;
UNITS DISTANCE MICRONS 1000 ;
DIEAREA ( 0 0 ) ( 1200000 100000 ) ;
ROW R0 core 0 60000 N DO 1200 BY 1 STEP 1000 0 ;
COMPONENTS {len(comps)} ;
"""
    for name, master, x in comps:
        status = "FIXED" if fault == "fixed" and name == "fill0" else "PLACED"
        if fault == "distant" and name == SINKS[1]:
            x = 1100
        text += f"- {name} {master} + {status} ( {x*1000} 60000 ) N ;\n"
    text += "END COMPONENTS\nSPECIALNETS 2 ;\n"
    text += "- VDD ( * VDD ) + USE POWER ;\n- VSS ( * VSS ) + USE GROUND ;\nEND SPECIALNETS\nNETS 17 ;\n"
    for i, (a, pin, dst, term) in enumerate(netlist):
        text += f"- n{i} ( {a} {pin} ) ( {dst} {term} ) + USE SIGNAL + ROUTED M1 ( 100 60500 ) ( 12000 * ) ;\n"
    text += f"- rst ( {INV} Y ) ( {SINKS[0]} RESETN ) ( {SINKS[1]} RESETN )"
    if fault != "missing_remote":
        text += " ( place238879 A )"
    text += " + USE SIGNAL + ROUTED M1 ( 100 60500 ) ( 12000 * ) ;\nEND NETS\nEND DESIGN\n"
    (where/"mini.def").write_text(text)


@pytest.mark.skipif(not OPENROAD, reason="OpenROAD unavailable")
@pytest.mark.parametrize("fault", ["", "gap", "logic", "missing_remote", "fixed", "distant"])
def test_native(tmp_path, fault):
    fixture(tmp_path, fault)
    shutil.copy(HERE/"post_route_drv/hgi_v6_reset.tcl", tmp_path)
    script = """read_lef mini.lef
read_def mini.def
source hgi_v6_reset.tcl
set b [ord::get_db_block]
"""
    if fault:
        why = {"distant": "distant FT2 sink", "fixed": "no exact local spacer span",
               "gap": "no exact local spacer span", "logic": "unexpected reset chain master",
               "missing_remote": "unexpected connections on rst"}[fault]
        script += f"""
if {{![catch {{hgi_v6_reset::split}} msg] || $msg ne "{why}"}} {{error "wrong rejection $msg"}}
if {{[$b findInst v6_ft2_rst_inv] ne "NULL" || [$b findInst fill0] eq "NULL"}} {{error mutated}}
"""
    else:
        script += """
if {[hgi_v6_reset::split] ne {n0 rst v6_ft2_rst_local}} {error selected}
set i [$b findInst v6_ft2_rst_inv]
if {[$i getLocation] ne {8000 60000}} {error site}
foreach p {VDD VSS A Y} n {VDD VSS n0 v6_ft2_rst_local} {
 if {[[[$i findITerm $p] getNet] getName] ne $n} {error "connection $p"}
}
foreach n {n0 rst} {if {[[$b findNet $n] getWire] ne "NULL"} {error stale}}
if {[$b findInst fill0] ne "NULL" || [$b findInst fill1] ne "NULL"} {error filler}
if {[llength [[$b findNet n0] getITerms]] != 3} {error source}
if {[llength [[$b findNet rst] getITerms]] != 2} {error remote}
if {[llength [[$b findNet v6_ft2_rst_local] getITerms]] != 3} {error local}
if {[[$b findNet n7] getWire] eq "NULL"} {error unrelated}
if {![catch {hgi_v6_reset::split} msg] || $msg ne "existing split"} {error double}
"""
    script += 'puts "RESET TEST PASS"\n'
    script_path = tmp_path/"test.tcl"
    script_path.write_text(script)
    run = subprocess.run([OPENROAD, "-threads", "1", "-no_init", "-exit", str(script_path)],
                         cwd=tmp_path, capture_output=True, text=True)
    assert not run.returncode and "RESET TEST PASS" in run.stdout, run.stdout + run.stderr
