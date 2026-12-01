"""C-LANDRSV-EXACTBANK: an OT_LAND_RESERVE window blocks the implicit station spiral, not an exact packed plan bank."""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
FF = (HERE / "face_flops.tcl").read_text()


def _proc(name):
    return re.search(r"^proc %s \{.*?\n\}\n" % name, FF, re.S | re.M).group(0)


def test_land_windows_use_the_land_reservation_and_the_bank_check_skips_them():
    block = FF[FF.index("OT_LAND_RESERVE: landing_placement.tcl has no cland_groups list"):FF.index("OT_LAND_RESERVE reserved $ff_lr_n")]
    assert "ff_reserve_land $ff_lr_a" in block and "ff_reserve_explicit" not in block
    assert "ff_hits_plan" in (HERE / "kit_istations.py").read_text()


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_tcl_window_is_soft_for_the_plan_and_hard_for_the_spiral(tmp_path):
    t = tmp_path / "t.tcl"
    t.write_text("set ff_explicit_occ {}; set ff_y0 0; set ff_rh 1080\n" +
                 "".join(_proc(n) for n in ("ff_reserve_explicit", "ff_hits_explicit", "ff_reserve_land", "ff_hits_plan")) +
                 "ff_reserve_land 0 0 17280 17280\nff_reserve_explicit 40000 0 5616 1080\n"
                 "puts \"[ff_hits_explicit 100 1080 5616 1080] [ff_hits_plan 100 1080 5616 1080] "
                 "[ff_hits_explicit 40100 0 5616 1080] [ff_hits_plan 40100 0 5616 1080] [ff_hits_plan 60000 0 100 1080]\"\n")
    assert subprocess.check_output(["tclsh", str(t)], text=True).split() == ["1", "0", "1", "1", "0"]
