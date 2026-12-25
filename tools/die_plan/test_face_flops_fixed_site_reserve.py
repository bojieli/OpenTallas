"""C-FIXEDSITE-FIRM-OVERLAP (QC-R3-TT, QC TT r3c probe2c 11-27: "Fixed-site reservation for u_hr.u_18210/Q overlaps
u_bound.u_rrl_82/q"): the FIRM placers that run before place_fixed_sites.tcl seeds the fixed seats (ff_put_near: face banks,
ft stations, istations, reset_tree.tcl rtr_place relays; landing_placement.tcl: rings / collectors / reader starts) never
take a fixed seat.  Runs the REAL ff_put_near / ff_reserve_explicit / ff_hits_explicit / ff_fixed_site_rects_of and the
REAL cland_occupy / cland_put / cland_put_collector procs in tclsh (OpenDB mocked), on the probe2c geometry.
    python3 -m pytest -q tools/die_plan/test_face_flops_fixed_site_reserve.py"""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
FF = (HERE / "face_flops.tcl").read_text()
LP = (HERE / "landing_placement.tcl").read_text()
pytestmark = pytest.mark.skipif(shutil.which("tclsh") is None, reason="no tclsh")


def _proc(text, name):
    i = text.index(f"proc {name} ")
    return text[i:text.index("\n}\n", i) + 3]


# probe2c fixed seats (r3c, um): the HR pair under u_rrl_82 / u_rrl_82_g and the TL44 cluster under the u_rrl_4..7 4-stack
HR_SEATS = [("u_bound.u_core.u_hr.u_18210/Q$_DFF_PN0_", "DFFASRHQNx1_ASAP7_75t_R", 285.12, 242.73, 287.28, 243.0),
            ("u_bound.u_core.u_hr.u_18231/Q$_DFF_PN0_", "DFFASRHQNx1_ASAP7_75t_R", 285.12, 242.46, 287.28, 242.73)]
TL_SEATS = [("u_bound.u_core.u_1298/_2_", "INVx3_ASAP7_75t_R", 534.6, 156.33, 534.87, 156.6),
            ("u_bound.u_core.u_1299/_2_", "INVx3_ASAP7_75t_R", 536.112, 156.33, 536.382, 156.6),
            ("u_bound.u_core.u_1300/Q$_DFF_PN0_", "DFFASRHQNx1_ASAP7_75t_R", 535.68, 155.79, 537.084, 156.06),
            ("u_bound.u_core.u_1300/_2_", "INVx3_ASAP7_75t_R", 537.732, 156.33, 538.002, 156.6),
            ("u_bound.u_core.u_1301/Q$_DFF_PN0_", "DFFASRHQNx1_ASAP7_75t_R", 537.3, 155.79, 538.704, 156.06),
            ("u_bound.u_core.u_1301/_2_", "INVx3_ASAP7_75t_R", 539.352, 156.33, 539.622, 156.6)]


def _seat_tcl(seats):
    return "set ::ot_fixed_sites {\n" + "\n".join(f"  {{{{{n}}} {{{m}}} {a} {b} {c} {d}}}" for n, m, a, b, c, d in seats) + "\n}\n"


# station grid of a 552.96 x 518.4 um TT outline: row 0.27 um, site 0.054 um, column pitch 1.08 um (one DFFHQNx1 = 2 columns)
FF_MOCK = r'''
proc flop {args} {
  switch -- [lindex $args 0] {
    getMaster { return master } getPlacementStatus { return PLACED } setPlacementStatus { return } setOrient { return }
    getName { return f } setLocation { set ::loc [lrange $args 1 2]; return }
  }
}
proc master {args} { switch -- [lindex $args 0] { getWidth { return 2160 } getHeight { return 270 } } }
proc ff_pair_row_blocked {r} { return 0 }
set ff_gocc {}; set ff_x0 0; set ff_y0 0; set ff_x1 552960; set ff_y1 518400; set ff_rh 270; set ff_sw 54; set ff_cpitch 1080
set ff_orient {}; set ff_ns_stride 1; set ff_ns_inset 0; set ff_dbu 1000; set ff_core_boxes {}
set ff_explicit_occ {}
proc overlaps {x y w h rects} {
  foreach r $rects { lassign $r a b c d; if {$x < $c && $a < $x + $w && $y < $d && $b < $y + $h} { return 1 } }
  return 0
}
'''


def _ff_run(body):
    put = FF[FF.index("proc ff_put_near {f x y} {"):FF.index("ot_ff_tick explicit_reserve_and_landed")]
    procs = "".join(_proc(FF, n) for n in ("ff_reserve_explicit", "ff_hits_explicit", "ff_fixed_site_rects_of",
                                            "ff_reserve_fixed_sites", "ff_core_hit", "ff_core_boxes_of"))
    r = subprocess.run(["tclsh"], input=FF_MOCK + procs + put + body, text=True, capture_output=True)
    assert r.returncode == 0 and not r.stderr, r.stdout + r.stderr
    return r.stdout.split("\n")


def test_seat_rows_convert_to_dbu_rects():
    out = _ff_run(_seat_tcl(HR_SEATS[:1]) + "puts [ff_fixed_site_rects_of $::ot_fixed_sites 1000]\nputs [ff_fixed_site_rects_of {} 1000]\n")
    assert out[0] == "{285120 242730 287280 243000}" and out[1] == ""


def test_without_the_reserve_the_relay_lands_on_the_seat():
    """the probe2c failure: u_rrl_82 asked at its plan xy (286.176, 242.976) takes the HR seat u_18210 sits on"""
    out = _ff_run(_seat_tcl(HR_SEATS) + "set s [ff_fixed_site_rects_of $::ot_fixed_sites 1000]\n"
                  "lassign [ff_put_near flop 286176 242976] x y\nputs \"$x $y [overlaps $x $y 2160 270 $s]\"\n")
    assert out[0].endswith(" 1"), out


def test_reserved_seats_are_never_taken_by_the_relay_pair():
    out = _ff_run(_seat_tcl(HR_SEATS) + "set s [ff_fixed_site_rects_of $::ot_fixed_sites 1000]\nputs [ff_reserve_fixed_sites $s]\n"
                  "set bad 0; set far 0\nforeach k {rrl_82 rrl_82_g} { lassign [ff_put_near flop 286176 242976] x y\n"
                  "  if {[overlaps $x $y 2160 270 $s]} {incr bad}; if {abs($x-286176)+abs($y-242976) > 5000} {incr far} }\nputs \"$bad $far\"\n")
    assert out[0] == "2" and out[1] == "0 0", out


def test_tl44_four_stack_and_its_twins_clear_every_seat():
    """u_rrl_4..7 + u_srl_4..6 asked at one xy (536.16, 156.576) inside the TL44 seat cluster: all 7 land clear of the 6 seats"""
    out = _ff_run(_seat_tcl(TL_SEATS) + "set s [ff_fixed_site_rects_of $::ot_fixed_sites 1000]\nff_reserve_fixed_sites $s\n"
                  "set n 0; set bad 0\nfor {set i 0} {$i < 7} {incr i} { set xy [ff_put_near flop 536160 156576]; if {$xy eq \"\"} continue\n"
                  "  incr n; lassign $xy x y; if {[overlaps $x $y 2160 270 $s]} {incr bad} }\nputs \"$n $bad\"\n")
    assert out[0] == "7 0", out


def test_hook_reserves_before_the_placers_and_is_opt_out():
    i_proc = FF.index("proc ff_hits_explicit {x y w h} {")
    i_set = FF.index("set ff_fixed_site_rects [ff_fixed_site_rects_of $::ot_fixed_sites $ff_dbu]")
    assert i_proc < i_set
    # both ff_put_near searches (NS face bank and the spiral) consult the explicit footprints
    body = _proc(FF, "ff_put_near")
    assert body.count("ff_hits_explicit $cx $cy $w") == 2
    assert 'OT_FF_FIXED_SITE_RESERVE) ne "0"' in FF and "[file exists /work/place_fixed_sites_data.tcl]" in FF
    # the reset relays (reset_tree.tcl) and the landing hook are sourced after the reservation
    assert FF.index("source /work/reset_tree.tcl") > i_set


# ---- landing_placement.tcl: rings / collectors / reader starts --------------------------------------------------------
def _lp_procs():
    put = re.search(r"proc cland_put \{i rect tag \{sp \{\}\} \{cur 0\}\} \{\n.*?\n\}\n", LP, re.S).group(0)
    occ = re.search(r"proc cland_occupy \{x y w h\} \{\n.*?\n\}\n", LP, re.S).group(0)
    grow = re.search(r"proc cland_put_grow \{i rect tag kind\} \{\n.*?\n\}\n", LP, re.S).group(0)
    coll = re.search(r"proc cland_put_collector \{i rect tag \{kind collector\}\} \{\n.*?\n\}\n", LP, re.S).group(0)
    exits = re.search(r"proc cland_macro_exits \{cx cy hx hy\} \{\n.*?\n\}\n", LP, re.S).group(0)
    return occ + put + grow + exits + coll


def _lp_seat_block():
    i = LP.index("if {[info exists ::ff_fixed_site_rects]} {")
    return LP[i:LP.index("\n}\n", i) + 3]


LP_MOCK = r"""
set ff_x0 0; set ff_y0 0; set ff_x1 40000; set ff_y1 10800; set ff_rh 270; set ff_sw 54; set ff_dbu 1000
set ff_orient [dict create]; for {set r 0} {$r < 40} {incr r} { dict set ff_orient [expr {$r*270}] R0 }
set cland_done {}; set cland_n 0; set cland_cursor {}; set cland_fh [open /dev/null w]
set cland_occ [dict create]
if {![info exists ::ff_blk]} { proc blk0 {op args} { return {} }; set ::ff_blk blk0 }
set ::loc {}
proc m0 {op args} { switch $op { getWidth { return 2160 } getHeight { return 270 } isBlock { return 0 } getName { return DFFx1 } } }
proc c0 {op args} { switch $op { getName { return u_cland_collect_rst_rl_1/q } getMaster { return m0 }
  getPlacementStatus { return PLACED } setLocation { set ::loc $args } default {} } }
%(SEATS)s
%(BLOCK)s
if {[catch {cland_put_collector c0 {17.84 3.24 22.16 7.56} collector:rst_rl_1} e]} { puts "ERR $e" } else { puts "LOC $::loc" }
"""

# seats over the whole collector window except its east 2.16 um: rows 12..27 (3.24..7.56 um), x 17.84..20.00 um
LP_SEATS = "set ::ff_fixed_site_rects {" + " ".join(f"{{17840 {r * 270} 20000 {(r + 1) * 270}}}" for r in range(12, 28)) + "}"


def _lp_run(seats, block):
    r = subprocess.run(["tclsh"], input=_lp_procs() + LP_MOCK % dict(SEATS=seats, BLOCK=block), capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout


def test_collector_without_the_occupancy_takes_a_seat():
    out = _lp_run(LP_SEATS, "")
    x, y = map(int, re.search(r"LOC (\d+) (\d+)", out).groups())
    assert x < 20000 and 3240 <= y < 7560, out


def test_collector_with_the_occupancy_clears_every_seat():
    out = _lp_run(LP_SEATS, _lp_seat_block())
    x, y = map(int, re.search(r"LOC (\d+) (\d+)", out).groups())
    assert x >= 20000 or not (3240 <= y < 7560), out


def test_landing_occupies_seats_after_the_row_gaps():
    assert LP.index("cland_occupy_row_gaps [$ff_blk getRows]\n") < LP.index("if {[info exists ::ff_fixed_site_rects]} {")
