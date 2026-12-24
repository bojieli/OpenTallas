"""QC-ARM4 12-24: rows_qc_suc_arm4.py moves stale old-east/old-north-face station ends to the grown face and balances bank seats;
check_qc_suc_arm4.py refuses a plan that keeps a stale end, a long hop or a seat in a core."""
import copy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check_qc_suc_arm4 as C  # noqa: E402
import rows_qc_suc_arm4 as A  # noqa: E402

T = "t"


def plan():
    t = dict(outline_um=[1520.64, 1477.44], clock={"taps": [1]},
             hard_cores=[dict(inst="core", origin_um=[500, 500], orient="R0", outline_um=[100, 100])],
             internal_stations=[
                 dict(conn="bus:x_a_i", from_um=[1226.88, 50.0], to_um=[200.0, 50.0], regs_um=[[1200.0, 50.0], [900.0, 50.0], [600.0, 50.0]]),
                 dict(conn="bus:x_b_o", from_um=[100.0, 700.0], to_um=[700.0, 1399.68], regs_um=[[300.0, 700.0], [700.0, 900.0], [700.0, 1100.0]])],
             relay_sites={"u_ist_x_b_o_0/q[0]": [300.0, 700.0], "u_ist_x_b_o_1/q[0]": [700.0, 900.0], "other": [1.0, 1.0]})
    return {"partition_types": {T: t}}


def moved():
    p = plan(); t = p["partition_types"][T]; rep = {}
    A.estation(t, t["outline_um"][0], rep, A.R.boxes(t, "."), 300.0)
    return p, rep


def test_east_and_north_ends_move():
    p, _ = moved(); s = p["partition_types"][T]["internal_stations"]
    assert s[0]["from_um"] == [1520.64, 50.0] and s[1]["to_um"] == [700.0, 1477.44]


def test_regs_keep_count_and_seats_follow():
    p, rep = moved(); t = p["partition_types"][T]
    assert [len(s["regs_um"]) for s in t["internal_stations"]] == [3, 3] and rep["estation_seats_moved"] == 2
    assert t["relay_sites"]["other"] == [1.0, 1.0] and t["relay_sites"]["u_ist_x_b_o_1/q[0]"] != [700.0, 900.0]


def test_checker_passes_moved_and_refuses_stale():
    p, _ = moved(); ref = plan()
    bad, _ = C.check(p, T, ref, ".", 405.0, validate=False)
    assert bad == [], bad
    stale = copy.deepcopy(p); stale["partition_types"][T]["internal_stations"][0]["from_um"] = [1226.88, 50.0]
    assert any("old east face" in b for b in C.check(stale, T, ref, ".", 405.0, False)[0])
    stale = copy.deepcopy(p); stale["partition_types"][T]["internal_stations"][1]["to_um"] = [700.0, 1399.68]
    assert any("old north face" in b for b in C.check(stale, T, ref, ".", 405.0, False)[0])


def test_checker_refuses_long_hop_and_core_reg_and_foreign_key():
    p, _ = moved(); ref = plan()
    long_ = copy.deepcopy(p); long_["partition_types"][T]["internal_stations"][0]["regs_um"] = [[1500.0, 50.0], [1400.0, 50.0], [1300.0, 50.0]]
    assert any("hop" in b for b in C.check(long_, T, ref, ".", 405.0, False)[0])
    core = copy.deepcopy(p); core["partition_types"][T]["internal_stations"][0]["regs_um"][0] = [550.0, 550.0]
    assert any("hard core" in b for b in C.check(core, T, ref, ".", 405.0, False)[0])
    foreign = copy.deepcopy(p); foreign["partition_types"][T]["relay_sites"]["other"] = [2.0, 2.0]
    assert any("(c)" in b for b in C.check(foreign, T, ref, ".", 405.0, False)[0])


def test_checker_refuses_seat_outside_outline():
    p, _ = moved(); ref = plan()
    out = copy.deepcopy(p); out["partition_types"][T]["relay_sites"]["u_ist_x_b_o_0/q[0]"] = [-7.4, 108.8]
    assert any("outside the outline" in b for b in C.check(out, T, ref, ".", 405.0, False)[0])


def test_shifted_seat_is_clamped_inside_outline():
    p = plan(); t = p["partition_types"][T]; t["relay_sites"]["u_ist_x_b_o_0/q[0]"] = [0.0, 700.0]
    t["internal_stations"][1]["regs_um"][0] = [1.0, 700.0]       # the re-spaced reg lands far east of x=1: the vector would push the seat past x=W if unclamped
    t["relay_sites"]["u_ist_x_b_o_0/q[0]"] = [t["outline_um"][0] - 1.0, 700.0]
    rep = {}; A.estation(t, t["outline_um"][0], rep, A.R.boxes(t, "."), 300.0)
    x, y = t["relay_sites"]["u_ist_x_b_o_0/q[0]"]
    assert 0 <= x <= t["outline_um"][0] and 0 <= y <= t["outline_um"][1]
