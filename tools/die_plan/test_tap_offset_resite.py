import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tap_offset_resite as R  # noqa: E402


def row(v, tol=10.0):
    return {"TT": v, "FF": v, "tol": tol}


def base():
    return {"clock": {"tap_offset": {"per_port_ps": {"A": {"clk": row(1.0), "clk_t1": row(50.0), "clk_t2": row(60.0),
                                                           "clk_t3": row(70.0), "clk_t4": row(80.0)}}},
                      "tap_window": {"per_port_ps": {"A": {"clk": 11.0, "clk_t1": 22.0}}, "per_type_ps": {"A": 200.0}}}}


BS = {"clk": (0, 0), "clk_t1": (100, 0), "clk_t2": (200, 0), "clk_t3": (300, 0), "clk_t4": (400, 0)}


def test_renumbered_tap_takes_the_row_of_its_site_and_core_rows_stay():
    new = {"clock": {"tap_offset": {"per_port_ps": {"H": {"clk": row(1.0), "clk_c0": row(-300.0)}}}}}
    rep = R.resite(new, base(), {"clk": (100, 2), "clk_t1": (0, 0)}, BS, {"clk_c0"}, "H", "A")
    got = new["clock"]["tap_offset"]["per_port_ps"]["H"]
    assert got["clk"] == row(50.0) and got["clk_t1"] == row(1.0) and got["clk_c0"] == row(-300.0)
    assert [r[3] for r in rep] == ["SITE", "SITE"]
    assert new["clock"]["tap_window"]["per_port_ps"]["H"] == {"clk": 22.0, "clk_t1": 11.0}


def test_new_type_off_site_is_estimated_with_a_cautious_tol():
    new = {"clock": {}}
    rep = R.resite(new, base(), {"clk": (150, 40)}, BS, set(), "H", "A")
    got = new["clock"]["tap_offset"]["per_port_ps"]["H"]["clk"]
    assert rep[0][3] == "ESTIMATE" and 1.0 < got["FF"] < 80.0 and got["tol"] >= 10.0
    assert new["clock"]["tap_window"]["per_port_ps"]["H"]["clk"] == 200.0     # unlisted neighbours charge the type value


def test_unmeasured_base_is_refused():
    b = base(); b["clock"]["tap_offset"]["per_port_ps"]["A"] = {"clk": row(1.0)}
    try:
        R.resite({"clock": {}}, b, {"clk": (0, 0)}, BS, set(), "H", "A")
    except SystemExit:
        return
    raise AssertionError("accepted")


def test_resite_stamps_the_new_grid_and_arms_the_gen_phys_guard():
    new = {"clock": {}, "partition_types": {"H": {"clock": {}}}}
    R.resite(new, base(), {"clk": (100, 2), "clk_t1": (0, 0)}, BS, set(), "H", "A", stamp_sites={"clk": (100.0, 2.0), "clk_t1": (0.0, 0.0)})
    assert new["clock"]["tap_offset"]["sites_required"] == ["H"]
    assert new["partition_types"]["H"]["clock"]["tap_sites_um"] == {"clk": [100.0, 2.0], "clk_t1": [0.0, 0.0]}
