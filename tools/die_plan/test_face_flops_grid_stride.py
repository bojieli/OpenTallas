"""QC-DRTMASS 12-06: OT_FF_GRID_STRIDE = "ROWS [COLS]" combs the interior station-grid search of ff_put_near, so a bank seated at one
point spreads over ROWS x COLS times the area instead of a full-density diamond (detail route failed on those diamonds while GRT
rated them routable).  Default since the 12-06 crop proof: every 2nd row (OT_FF_GRID_STRIDE=1 restores the diamond)."""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

SRC = Path(__file__).with_name("face_flops.tcl").read_text()
pytestmark = pytest.mark.skipif(shutil.which("tclsh") is None, reason="tclsh unavailable")


def _between(a, b):
    i = SRC.index(a)
    return SRC[i:SRC.index(b, i)]


SETUP = _between("proc ff_grid_auto {blk cell_dbu2} {", "\nif {[info exists ::env(OT_FF_NS_ROW_STRIDE)]}")
PROC = _between("proc ff_put_near {f x y} {", "\not_ff_tick explicit_reserve_and_landed")
STUB = r'''
proc puts_q args {}
set ff_dbu 1000; set ff_sw 54; set ff_cpitch [expr {$ff_sw * 40}]; set ff_rh 270
set ff_x0 0; set ff_y0 0; set ff_x1 400000; set ff_y1 400000
set ff_gocc [dict create]; set ff_orient [dict create]; set ff_ns_stride 1; set ff_ns_inset 0; set ff_core_boxes {}
proc ff_pair_row_blocked {r} { return 0 }
proc ff_hits_explicit {args} { return 0 }
proc M {m} { switch $m { getWidth {return 1080} getHeight {return 270} } }
proc F {m args} { switch $m { getMaster {return M} getPlacementStatus {return PLACED} getName {return F} default {return {}} } }
'''


def seats(n, env=None, pre=""):
    script = ("".join(f"set ::env({k}) {{{v}}}\n" for k, v in (env or {}).items()) + STUB + SETUP + "\n" + PROC + "\n" + pre +
              f"for {{set k 0}} {{$k < {n}}} {{incr k}} {{ puts \"SEAT [ff_put_near F 200000 200000]\" }}\n"
              "puts \"FALLBACK [expr {[info exists ff_grid_fallback] ? $ff_grid_fallback : 0}]\"\n")
    cp = subprocess.run(["tclsh"], input=script, capture_output=True, text=True)
    return cp, [(int(x), int(y)) for x, y in re.findall(r"SEAT (\d+) (\d+)", cp.stdout)]


def extent(xy):
    return max(x for x, _ in xy) - min(x for x, _ in xy), max(y for _, y in xy) - min(y for _, y in xy)


def test_stride_1_restores_the_full_density_diamond():
    cp, xy = seats(200, {"OT_FF_GRID_STRIDE": "1"})
    assert cp.returncode == 0 and len(set(xy)) == 200, cp.stderr
    assert "station-grid comb" not in cp.stdout and "FALLBACK 0" in cp.stdout
    rows = {y // 270 for _, y in xy}
    assert len(rows) == max(rows) - min(rows) + 1                      # every row of the diamond is used


def test_default_is_every_other_row_and_doubles_the_seat_area():
    cp0, xy0 = seats(200, {"OT_FF_GRID_STRIDE": "1"})
    for env in (None, {"OT_FF_GRID_STRIDE": "2"}):
        cp, xy = seats(200, env)
        assert cp.returncode == 0 and len(set(xy)) == 200, cp.stderr
        assert "station-grid comb: interior seats on every 2 row(s) x every 1 column(s)" in cp.stdout and "FALLBACK 0" in cp.stdout
        assert all((y // 270) % 2 == 0 for _, y in xy)
        (w0, h0), (w, h) = extent(xy0), extent(xy)
        assert (w + 2160) * (h + 270) >= 1.8 * (w0 + 2160) * (h0 + 270)


def test_row_and_column_stride():
    cp, xy = seats(100, {"OT_FF_GRID_STRIDE": "3 2"})
    assert cp.returncode == 0 and len(set(xy)) == 100, cp.stderr
    assert all((y // 270) % 3 == 0 and (x // 2160) % 2 == 0 for x, y in xy)


def test_no_comb_cell_falls_back_to_the_full_grid():
    # every comb cell (even rows) already taken: the register still gets the nearest free cell, counted
    pre = "for {set c 0} {$c < 200} {incr c} { for {set r 0} {$r < 1500} {incr r 2} { dict set ff_gocc \"$c,$r\" 1 } }\n"
    cp, xy = seats(3, {"OT_FF_GRID_STRIDE": "2"}, pre)
    assert cp.returncode == 0 and len(set(xy)) == 3 and "FALLBACK 3" in cp.stdout, cp.stderr
    assert all((y // 270) % 2 == 1 for _, y in xy)


def test_bad_value_is_an_error():
    for v in ("0", "2 x", "17"):
        cp, _ = seats(1, {"OT_FF_GRID_STRIDE": v})
        assert "OT_FF_GRID_STRIDE" in cp.stderr and "want ROWS" in cp.stderr, v      # tclsh on stdin goes on after the error; the flow stops


AUTO = _between("proc ff_grid_auto {blk cell_dbu2} {", "\nset ff_grid_rs 2; set ff_grid_cs 1")
AUTO_STUB = r"""
proc CORE {m} { switch $m { xMin {return 0} yMin {return 0} xMax {return 1000000} yMax {return 1000000} } }
proc MD {m} { switch $m { isBlock {return 0} getName {return DFFHQNx1_ASAP7_75t_R} } }
proc MB {m} { switch $m { isBlock {return 1} getName {return core} getWidth {return 500000} getHeight {return 1000000} } }
proc MX {m} { switch $m { isBlock {return 0} getName {return INVx1_ASAP7_75t_R} } }
proc ID {m} { return MD }
proc IB {m} { return MB }
proc IX {m} { return MX }
proc BLK {m} { switch $m { getCoreArea {return CORE} getInsts {return $::insts} } }
"""


def auto(nff, env=None):
    script = ("".join(f"set ::env({k}) {{{v}}}\n" for k, v in (env or {}).items()) + AUTO_STUB + AUTO +
              f"\nset ::insts [concat IB IX [lrepeat {nff} ID]]\nputs \"ROWS [ff_grid_auto BLK [expr {{2160 * 270.0}}]]\"\n")
    cp = subprocess.run(["tclsh"], input=script, capture_output=True, text=True)
    assert cp.returncode == 0 and not cp.stderr, cp.stderr
    return int(re.search(r"ROWS (\d+)", cp.stdout).group(1)), cp.stdout


def test_auto_rule_rows_2_when_the_block_has_room_else_full_grid():
    # core 1000 x 1000 um, half of it a hard block: 5e5 um2 free; one station cell = 2.16 x 0.27 = 0.5832 um2
    rows, out = auto(100000)                     # R = 5e5 / 58320 = 8.6
    assert rows == 2 and "= 8.6 (limit 3) -> rows 2" in out
    rows, out = auto(400000)                     # R = 2.1: no room, keep every seat
    assert rows == 1 and "-> rows 1" in out
    rows, _ = auto(400000, {"OT_FF_GRID_AUTO_MIN": "2"})
    assert rows == 2


def test_auto_is_the_default_and_never_combs_columns_or_more_than_two_rows():
    assert 'in {"" auto}' in SETUP and "ff_grid_auto [ord::get_db_block]" in SETUP
    assert "? 2 : 1}]" in AUTO                                             # rows 1 or 2 only
    cp, xy = seats(50, {"OT_FF_GRID_STRIDE": "auto"})                      # no database in the stub: falls back to rows 2
    assert cp.returncode == 0 and "not measured" in cp.stdout and all((y // 270) % 2 == 0 for _, y in xy)
    assert len({x for x, _ in xy}) > 1 and "every 1 column(s)" in cp.stdout
