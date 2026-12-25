"""Scalar landing pins on M7 are drawn 32 nm wide (80 before 2026-12-25), and a core whose 32 nm pin misses the parent's M7
track stops the kit (kit_preflight macro_pin_track).

    python3 -m pytest -q tools/die_plan/test_landing_pin_width.py
"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_preflight as KP  # noqa: E402
import landing_contract as LC  # noqa: E402
import pin_gap_rules as PR  # noqa: E402
import test_pin_track as TT  # noqa: E402

M7_TABLE_NM = (32, 160, 288, 416, 544)      # LEF58_WIDTHTABLE of M7, asap7_tech_1x_201209.lef
WIDTH, HEIGHT = map(float, LC.pin_size("M7").split())


def test_width_is_in_the_lef_table():
    assert round(WIDTH * 1000) in M7_TABLE_NM and round(LC.PIN_W_UM * 1000) not in M7_TABLE_NM
    assert HEIGHT == LC.PIN_H_UM


@pytest.mark.parametrize("width_nm, gap_nm, legal", [(80, 48, False), (round(WIDTH * 1000), 96, True)])
def test_neighbouring_control_pins(width_nm, gap_nm, legal):
    """kv3_pv_v5e ft6_i / ft3_i: centres 128 nm apart.  80 nm pins are the control: 48 nm apart, 72 needed."""
    a, b = [(c - width_nm / 2, 2440, c + width_nm / 2, 2872) for c in (91232, 91360)]
    gap, _, need = PR.pair_gap_wide_nm(a, b, "M7")
    assert gap == gap_nm and (gap >= need) is legal


@pytest.mark.parametrize("dx_um, ok", [(0.0, True), (0.064, True), (0.024, False), (0.006, False), (0.032, False)])
def test_core_whose_landing_pin_misses_the_track_stops_the_kit(tmp_path, dx_um, ok):
    kit, plan = TT._kit(tmp_path, 6.4 + dx_um, 6.4)
    lef, = (kit / "macros").glob("*.lef")
    old = "RECT 2.064 5.932 2.096 6.432 ;"                    # pin b of the fixture, centre 2.080: on the M7 track at dx 0
    text = lef.read_text()
    assert text.count(old) == 1
    lef.write_text(text.replace(old, f"RECT {2.080 - WIDTH / 2:.4f} 5.932 {2.080 + WIDTH / 2:.4f} {5.932 + HEIGHT:.4f} ;"))
    errors = KP.macro_pin_track(kit, plan=plan)
    assert (errors == []) is ok, errors
    if not ok:
        assert "M7" in " ".join(errors)
