import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import merged_drc_record as M  # noqa: E402

CORE = dict(die=[0, 0, 10, 10], bterms={"a": dict(use="SIGNAL", rects=[["M4", 0, 1, 0.1, 1.1]])},
            pg={"POWER": [["M5", 1, 0, 1.2, 10]], "GROUND": [["M5", 2, 0, 2.2, 10]]})


def view(**pins):
    p = {"a": dict(use="SIGNAL", rects=[["M4", 0, 1, 0.1, 1.1]])}
    p.update(pins)
    return dict(size=[10, 10], origin=[0, 0], pins=p, obs=[])


def test_uncovered_area():
    assert M.uncovered_area((0, 0, 2, 2), [(0, 0, 1, 2), (1, 0, 2, 2)]) == 0
    assert abs(M.uncovered_area((0, 0, 2, 2), [(0, 0, 1, 2)]) - 2) < 1e-9
    assert abs(M.uncovered_area((0, 0, 2, 2), []) - 4) < 1e-9


def test_pin_match():
    assert M.pin_match(view(), CORE) == (1, 1)
    assert M.pin_match(view(a=dict(use="SIGNAL", rects=[["M4", 0, 5, 0.1, 5.1]])), CORE) == (0, 1)
    assert M.pin_match(dict(view(), size=[11, 10]), CORE)[0] == 0


def test_false_pg_ports():
    good = view(VDD=dict(use="POWER", rects=[["M5", 1, 0, 1.2, 10]]))
    assert M.false_pg_ports(good, CORE)["false"] == 0
    stale = view(VDD=dict(use="POWER", rects=[["M5", 1, 0, 1.2, 10], ["M5", 3, 0, 3.2, 10]]),
                 VSS=dict(use="GROUND", rects=[["M5", 1, 0, 1.2, 10]]))          # VSS port on the core's VDD strap
    got = M.false_pg_ports(stale, CORE)
    assert got["ports"] == 3 and got["false"] == 2 and got["by_layer"] == {"M5": 2}


def test_generated_masters():
    assert M.generated("ot_sram_1r1w2c_64x546_m1") and M.generated("ot_rom_4096x72_m8")
    assert not M.generated("ot_s81_sstn_base566") and not M.generated("ot_s81_kp4_dchn")
