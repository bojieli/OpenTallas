"""A latch data pin tied to a constant launches nothing (QC-R3-LOCKUP 11-29).

cbf_q00 stopped its TT GRT insertion gate with "ot_ps_related: unresolved sequential launch clock for
u_lk_nk_u_t_0_0_tap/q[379]$_DLATCH_N_/D": the pin is a TIELO-driven latch D, and OpenSTA still lists its "D -> Q" arc,
marked "Disabled by constant". The report text below is the asap7lock OpenROAD output on that DB. Stubbed OpenSTA in tclsh.
"""
from pathlib import Path
import subprocess

SRC = Path(__file__).with_name("pair_skew.tcl")

DEAD = "D -> Q Latch D to Q enable CLK v\n  Disabled by constant\n  ^ -> ^ 0.00:0.00 disabled\n  v -> v 0.00:0.00 disabled\n"
LIVE = "D -> Q Latch D to Q enable CLK v\n  ^ -> ^ 10.00:12.00\n  v -> v 11.00:13.00\n"
OTHER = "D -> Q Latch D to Q enable CLK v\n  Disabled by user\n  ^ -> ^ 0.00:0.00 disabled\n"


def run(report):
    body = r"""
set ::ot_ps_lib_only 1
source @SOURCE@
set report {@REPORT@}
puts [ot_ps_arcs_all_constant $report]
""".replace("@SOURCE@", str(SRC)).replace("@REPORT@", report)
    p = subprocess.run(["tclsh"], input=body, text=True, capture_output=True)
    assert p.returncode == 0 and not p.stderr, p.stderr
    return p.stdout.strip()


def test_constant_latch_data_is_capture_only():
    assert run(DEAD) == "1"


def test_empty_report_still_capture_only():
    assert run("") == "1"


def test_live_or_mixed_arc_stays_held():
    assert run(LIVE) == "0"
    assert run(DEAD + LIVE) == "0"
    assert run(LIVE + DEAD) == "0"


def test_non_constant_disable_and_unknown_text_stay_held():
    assert run(OTHER) == "0"
    assert run("some unexpected message\n") == "0"
