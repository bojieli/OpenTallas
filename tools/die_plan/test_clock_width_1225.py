"""CLOCK-WIDTH 12-25: a clock rule whose wire width the router's width table does not have (2x on M4 / M5 = 48 nm, M4.W.3 / M5.W.3) stops; legal ones pass."""
import re
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import core_plan_to_infra as C  # noqa: E402

STUB = """
namespace eval ord {proc get_db_tech {} {return tech}}
proc tech {m n} {return $n}
foreach {n w} {M3 18 M4 24 M5 24} {proc $n {m} "if {\\$m eq {getWidth}} {return $w}; return $w"}
proc blk {m n} {if {[info exists ::made]} {return nd}; return NULL}
proc create_ndr {args} {set ::made 1; puts "MADE $args"}
proc nd {args} {return {}}
set ::ot_ci_b blk; set ::ot_ci_u 1000
"""


def ndr(w, layers="M4 M5"):
    """runs the width check and the rule of core_infra.tcl on layer objects with their real widths, up to create_ndr"""
    src = (HERE / "core_infra.tcl").read_text()
    a = src.index("set ::ot_ci_clock_widths")
    body = src[a:src.index("\n}\n", src.index("proc ot_ci_clock_ndr", a)) + 3]
    r = subprocess.run(["tclsh"], input=STUB + body + "\nputs \"RC [catch {ot_ci_clock_ndr r %s 2 {%s}} m] $m\"\n" % (w, layers), capture_output=True, text=True, timeout=30)
    return r.stdout + r.stderr


@pytest.mark.parametrize("w,layers,nm", [(2, "M4 M5", 48), (4, "M4 M5", 96), (3, "M4 M5", 72), (2, "M3 M4 M5", 36)])
def test_widths_outside_the_table_stop(w, layers, nm):
    out = ndr(w, layers)
    assert "RC 1 OT_CORE_INFRA_CLOCK_WIDTH" in out and f"{layers.split()[0]} clock wires of {nm} nm" in out and "MADE" not in out


@pytest.mark.parametrize("w,layers", [(1, "M4 M5"), (5, "M4 M5"), (1, "M3 M4 M5")])
def test_widths_in_the_table_make_the_rule(w, layers):
    out = ndr(w, layers)
    assert "MADE" in out and "OT_CORE_INFRA_CLOCK_WIDTH" not in out


@pytest.mark.parametrize("text,want", [("none", None), ("1,2", (1, 2)), ("5,1", (5, 1))])
def test_converter_accepts(text, want):
    assert C.parse_ndr(text) == want


@pytest.mark.parametrize("text", ["2,2", "4,2", "3,1", "2", "x,y"])
def test_converter_refuses(text):
    with pytest.raises(SystemExit):
        C.parse_ndr(text)


def test_converter_has_no_silent_default():
    r = subprocess.run([sys.executable, str(HERE / "core_plan_to_infra.py"), "p", "--sites", "s", "--module", "m", "--out", "o"], capture_output=True, text=True, timeout=60)
    assert r.returncode == 2 and "--ndr" in r.stderr


def test_planner_offers_only_the_normal_width():
    assert re.search(r'^WIRE_MENU = \("std",\)', (HERE / "core_family_slice.py").read_text(), re.M)
