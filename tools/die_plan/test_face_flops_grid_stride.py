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


SETUP = _between("set ff_grid_rs 2; set ff_grid_cs 1", "\nif {[info exists ::env(OT_FF_NS_ROW_STRIDE)]}")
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
