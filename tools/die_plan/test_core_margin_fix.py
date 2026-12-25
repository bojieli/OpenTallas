import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import core_margin_fix as F  # noqa: E402


def plan():
    t = dict(outline_um=[1000.0, 1000.0],
             hard_cores=[dict(inst="cl_a", origin_um=[100.0, 960.0], outline_um=[100.0, 20.0]), dict(inst="cl_b", origin_um=[100.0, 900.0], outline_um=[100.0, 20.0]),
                         dict(inst="big", origin_um=[500.0, 500.0], outline_um=[100.0, 100.0])],
             relay_sites={"r_in": [550.0, 550.0], "r_out": [10.0, 10.0], "r_edge": [500.0, 520.0]},
             internal_stations=[dict(conn="bus:x", regs_um=[[510.0, 590.0], [20.0, 20.0]])],
             clock=dict(landing_contract=dict(bands={"b": dict(rect_um=[100.0, 960.0, 200.0, 980.0], hard_core="cl_a")}), other=[100.0, 960.0, 200.0, 980.0]))
    return dict(partition_types={"T": t})


def test_moves_follow_with_band_rect():
    new = F.apply_moves(plan(), {"T": dict(move={"cl_a": [0.0, -8.64]}, bands={"b": [0.0, -8.64]})})
    t = new["partition_types"]["T"]
    assert t["hard_cores"][0]["origin_um"] == [100.0, 951.36]
    assert t["clock"]["other"] == [100.0, 951.36, 200.0, 971.36]
    assert t["clock"]["landing_contract"]["bands"]["b"]["rect_um"] == [100.0, 951.36, 200.0, 971.36]


def test_unstack_moves_only_what_is_under_a_core_to_the_nearest_exit():
    t = plan()["partition_types"]["T"]
    n, ns, far = F.unstack(t)
    assert (n, ns) == (2, 1)                                   # r_in, r_edge (on the core edge); one seat
    bs = F.boxes(t)
    assert not any(F.inside(p, b) for p in t["relay_sites"].values() for b in bs)
    assert not any(F.inside(p, b) for s in t["internal_stations"] for p in s["regs_um"] for b in bs)
    assert t["relay_sites"]["r_out"] == [10.0, 10.0]            # untouched
    assert far < 60.0


def test_fix_loop_widens_a_narrow_channel_and_reports_clean():
    def audit(p, tn):
        t = p["partition_types"][tn]
        a = next(h for h in t["hard_cores"] if h["inst"] == "cl_a")
        b = next(h for h in t["hard_cores"] if h["inst"] == "cl_b")
        gap = a["origin_um"][1] - (b["origin_um"][1] + b["outline_um"][1])
        return [] if gap >= 30.0 else ["NARROW-CHANNEL cl_b|cl_a axis y gap %.2f pins 100 need 30.0 at [0,0]" % gap]
    new, rep = F.fix(plan(), {"T": dict(move={"cl_a": [0.0, 0.0]}, bands={})}, audit)
    assert rep["T"]["defects"] == []
    a = next(h for h in new["partition_types"]["T"]["hard_cores"] if h["inst"] == "cl_a")
    b = next(h for h in new["partition_types"]["T"]["hard_cores"] if h["inst"] == "cl_b")
    assert a["origin_um"][1] - (b["origin_um"][1] + b["outline_um"][1]) >= 30.0
    assert (a["origin_um"][1] - 960.0) % 4.32 < 1e-6 or abs(((a["origin_um"][1] - 960.0) / 4.32) - round((a["origin_um"][1] - 960.0) / 4.32)) < 1e-6


def test_unfixable_defect_is_reported_not_hidden():
    new, rep = F.fix(plan(), {"T": dict(move={}, bands={})}, lambda p, tn: ["EDGE-MARGIN x face N 1.00 um to die edge, 10 pins, need 24.8"])
    assert rep["T"]["defects"] and rep["T"]["rounds"] == 1


def test_input_plan_not_modified():
    p = plan()
    import copy
    before = copy.deepcopy(p)
    F.fix(p, {"T": dict(move={"cl_a": [0.0, -8.64]}, bands={"b": [0.0, -8.64]})}, lambda pl, tn: [])
    assert p == before


def test_taps_leave_the_halo_of_a_moved_core():
    p = plan()
    t = p["partition_types"]["T"]
    t["clock"]["added_taps"] = [dict(name="clk_t1", xy=[552.0, 552.0]), dict(name="clk_t2", xy=[50.0, 50.0])]
    n, far = F.unstack_taps(t)
    assert n == 1
    x, y = t["clock"]["added_taps"][0]["xy"]
    assert not (491.36 < x < 608.64 and 491.36 < y < 608.64)                       # core 500..600 grown by 8.64
    assert t["clock"]["added_taps"][1]["xy"] == [50.0, 50.0]
