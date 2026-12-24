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


# ---- review fixes (PR-REVIEW-4): clamp bounds, free_near, bank_balance, parse_bank, duplicates, checker refusals ----
import pytest  # noqa: E402

CORE = (500.0, 500.0, 600.0, 600.0)


def inside_core(q):
    return CORE[0] <= q[0] <= CORE[2] and CORE[1] <= q[1] <= CORE[3]


def boxes_of(t):
    return A.R.boxes(t, ".")


def row_plan(conn, frm, to, regs, seats=None):
    t = dict(outline_um=[1520.64, 1477.44], clock={"taps": [1]},
             hard_cores=[dict(inst="core", origin_um=[500, 500], orient="R0", outline_um=[100, 100])],
             internal_stations=[dict(conn=conn, from_um=frm, to_um=to, regs_um=regs)], relay_sites=dict(seats or {}))
    return {"partition_types": {T: t}}


def test_clamp_y_north_edge_and_lower_bounds():
    for seat, reg0 in (([100.0, 1476.0], [100.0, 1.0]),            # north edge: unclamped y goes past H
                       ([1.0, 700.0], [1400.0, 700.0]),            # x < 0 after a westward vector
                       ([700.0, 1.0], [700.0, 1400.0])):           # y < 0 after a southward vector
        p = plan(); t = p["partition_types"][T]
        t["internal_stations"][1]["regs_um"][0] = reg0
        t["relay_sites"]["u_ist_x_b_o_0/q[0]"] = seat
        A.estation(t, t["outline_um"][0], {}, boxes_of(t), 300.0)
        x, y = t["relay_sites"]["u_ist_x_b_o_0/q[0]"]
        assert 0 <= x <= t["outline_um"][0] and 0 <= y <= t["outline_um"][1], (seat, x, y)


def test_free_near_inside_core_and_nothing_free():
    t = plan()["partition_types"][T]; b = boxes_of(t)
    assert A.free_near([10.0, 10.0], b, 1520.64, 1477.44) == [10.0, 10.0]
    q = A.free_near([550.0, 550.0], b, 1520.64, 1477.44)
    assert q is not None and not inside_core(q) and 0 <= q[0] <= 1520.64
    full = A.R.boxes(dict(hard_cores=[dict(inst="all", origin_um=[0, 0], orient="R0", outline_um=[1600, 1600])]), ".")
    assert A.free_near([50.0, 50.0], full, 1520.64, 1477.44) is None
    with pytest.raises(ValueError, match="no free site"):
        A.need_free([50.0, 50.0], full, 1520.64, 1477.44, "x")


def test_estation_fails_loud_when_no_site_is_free():
    p = row_plan("bus:x_a_i", [1226.88, 50.0], [200.0, 50.0], [[900.0, 50.0], [600.0, 50.0], [300.0, 50.0]])
    t = p["partition_types"][T]; t["hard_cores"] = [dict(inst="all", origin_um=[0, 0], orient="R0", outline_um=[1600, 1600])]
    with pytest.raises(ValueError, match="no free site"):
        A.estation(t, t["outline_um"][0], {}, boxes_of(t), 300.0)


def test_respaced_regs_leave_the_core():
    # equal arclength on y=550 puts reg 2 at x=530.16, inside the core: free_near must move it out
    p = row_plan("bus:x_a_i", [1226.88, 550.0], [200.0, 550.0], [[900.0, 550.0], [600.0, 550.0], [400.0, 550.0]])
    t = p["partition_types"][T]
    A.estation(t, t["outline_um"][0], {}, boxes_of(t), 300.0)
    regs = t["internal_stations"][0]["regs_um"]
    assert len(regs) == 3 and not any(inside_core(r) for r in regs)


def test_shifted_seat_leaves_the_core():
    p = row_plan("bus:x_c_o", [100.0, 550.0], [1226.88, 550.0], [[300.0, 550.0], [600.0, 700.0], [900.0, 550.0]],
                 {"u_ist_x_c_o_0/q[0]": [400.0, 550.0]})            # reg 0 moves +155 um: the seat would land at x=555, inside the core
    t = p["partition_types"][T]
    A.estation(t, t["outline_um"][0], {}, boxes_of(t), 300.0)
    assert not inside_core(t["relay_sites"]["u_ist_x_c_o_0/q[0]"])


def test_over_hop_row_at_grown_face_is_respaced():
    p = row_plan("bus:x_a_i", [1520.64, 50.0], [200.0, 50.0], [[1500.0, 50.0], [1450.0, 50.0], [1400.0, 50.0]])
    t = p["partition_types"][T]; rep = {}
    A.estation(t, t["outline_um"][0], rep, boxes_of(t), 300.0)
    assert [r["row"] for r in rep["estation_rows"]] == [0]
    xs = [r[0] for r in t["internal_stations"][0]["regs_um"]]
    assert xs == sorted(xs, reverse=True) and xs[-1] < 700 and t["internal_stations"][0]["from_um"] == [1520.64, 50.0]
    p2 = row_plan("bus:x_a_i", [1520.64, 50.0], [1400.0, 50.0], [[1500.0, 50.0]])       # short hop: untouched
    A.estation(p2["partition_types"][T], 1520.64, {}, boxes_of(p2["partition_types"][T]), 300.0)
    assert p2["partition_types"][T]["internal_stations"][0]["regs_um"] == [[1500.0, 50.0]]


def test_parse_bank():
    ln = "BF rdc 12 662.634 289.035 | S 661.5 306.855 FF | P 665.334 268.392 u_bound.u_vc {addr[12]}"
    nof = "BF vwc 3 1.0 2.0 | S 5.0 6.0 | P 7.0 8.0 m {a}"
    nos = "BF vwa 4 1.0 2.0 | S  | P 7.0 8.0 m {a}"
    esc = "BF rdc\\ 9 1.0 2.0 | S 3.0 4.0 FF | P 5.0 6.0 m {a}".replace("rdc\\ ", "rdc ")
    rows = A.parse_bank_lines([ln, nof, nos, "junk line", "", esc])
    assert [r["idx"] for r in rows] == [12, 3, 4, 9]
    assert rows[0]["s"] == (661.5, 306.855) and rows[0]["p"] == (665.334, 268.392) and rows[0]["f"] == (662.634, 289.035)
    assert rows[1]["s"] is None and rows[2]["s"] is None


def bank_row(bank, idx, f, s, p):
    return dict(bank=bank, idx=idx, f=f, s=s, p=p, mac="m")


def test_bank_balance_cases():
    t = plan()["partition_types"][T]; b = boxes_of(t); rep = {}
    rows = [bank_row("rdc", 0, (300.0, 300.0), (50.0, 50.0), (1000.0, 50.0)),       # hops 250/700 -> balanced
            bank_row("rdc", 1, (300.0, 300.0), (290.0, 300.0), (310.0, 300.0)),       # already <= hop: untouched
            bank_row("zzz", 2, (300.0, 300.0), (50.0, 50.0), (1000.0, 50.0)),         # not a bank: ignored
            bank_row("vwc", 3, (300.0, 300.0), None, (1000.0, 50.0)),                 # no source: skipped
            bank_row("vwc", 4, (525.0, 50.0), (50.0, 50.0), (1000.0, 50.0))]          # flop already at the balance point: no better seat
    A.bank_balance(t, rows, 300.0, rep, b)
    rs = t["relay_sites"]
    k0 = "u_u_suvm_u_vm8q_u_rdc/q[0]"
    assert k0 in rs and max(A.l1((50, 50), rs[k0]), A.l1(rs[k0], (1000, 50))) < 700 and not inside_core(rs[k0])
    assert not any(k in rs for k in ("u_u_suvm_u_vm8q_u_rdc/q[1]", "u_u_suvm_u_vm8q_u_zzz/q[2]", "u_u_suvm_u_vm8q_u_vwc/q[3]", "u_u_suvm_u_vm8q_u_vwc/q[4]"))
    assert rep["bank_seats_set"] == 1 and rep["bank_skipped"] == 3


def test_bank_seats_are_unique_and_checker_refuses_new_duplicates():
    rows = [bank_row("rdc", i, (300.0, 300.0), (50.0, 50.0), (1000.0, 50.0)) for i in range(3)]
    t1 = plan()["partition_types"][T]; A.bank_balance(t1, rows, 300.0, {}, boxes_of(t1))
    seats = [tuple(t1["relay_sites"][f"u_u_suvm_u_vm8q_u_rdc/q[{i}]"]) for i in range(3)]
    assert len(set(seats)) == 3 and all(not inside_core(q) for q in seats)
    assert all(max(A.l1((50, 50), q), A.l1(q, (1000, 50))) < 700 for q in seats)
    ref = plan(); p = copy.deepcopy(ref); p["partition_types"][T]["relay_sites"] = {**ref["partition_types"][T]["relay_sites"], **t1["relay_sites"]}
    bad, info = C.check(p, T, ref, ".", 405.0, False)
    assert info["new_duplicate_seats"] == 0 and not any("share a site" in b for b in bad)
    dup = copy.deepcopy(p); dup["partition_types"][T]["relay_sites"]["u_u_suvm_u_vm8q_u_rdc/q[2]"] = list(seats[0])
    bad, info = C.check(dup, T, ref, ".", 405.0, False)
    assert info["new_duplicate_seats"] == 1 and any("share a site" in b for b in bad)
    pre = copy.deepcopy(ref); pre["partition_types"][T]["relay_sites"]["dup_a/q[0]"] = [5.0, 5.0]; pre["partition_types"][T]["relay_sites"]["dup_b/q[0]"] = [5.0, 5.0]
    same = copy.deepcopy(pre)
    bad, info = C.check(same, T, pre, ".", 405.0, False)          # a duplicate the REF already had is not new
    assert info["new_duplicate_seats"] == 0 and info["ref_duplicate_seats"] == 1


def test_bank_seat_avoids_an_existing_seat_and_shifted_seats_stay_distinct():
    t = plan()["partition_types"][T]
    first = A.l1((0, 0), (0, 0))
    rows = [bank_row("rdc", 0, (300.0, 300.0), (50.0, 50.0), (1000.0, 50.0))]
    t0 = copy.deepcopy(t); A.bank_balance(t0, rows, 300.0, {}, boxes_of(t0)); best = tuple(t0["relay_sites"]["u_u_suvm_u_vm8q_u_rdc/q[0]"])
    t["relay_sites"]["occupant/q[0]"] = list(best)                # another seat already holds the best site
    A.bank_balance(t, rows, 300.0, {}, boxes_of(t))
    assert tuple(t["relay_sites"]["u_u_suvm_u_vm8q_u_rdc/q[0]"]) != best and first == 0
    p = row_plan("bus:x_c_o", [100.0, 700.0], [1226.88, 700.0], [[300.0, 700.0], [600.0, 700.0], [900.0, 700.0]],
                 {"u_ist_x_c_o_0/q[0]": [300.0, 700.0], "u_ist_x_c_o_0/q[1]": [1519.0, 700.0], "u_ist_x_c_o_0/q[2]": [1520.0, 700.0]})
    tt = p["partition_types"][T]; A.estation(tt, tt["outline_um"][0], {}, boxes_of(tt), 300.0)
    pos = [tuple(v) for v in tt["relay_sites"].values()]
    assert len(set(pos)) == len(pos)


def test_checker_refuses_bank_seat_in_core_shifted_seat_in_core_and_ref_diff():
    p, _ = moved(); ref = plan()
    b = copy.deepcopy(p); b["partition_types"][T]["relay_sites"]["u_u_suvm_u_vm8q_u_rdc/q[0]"] = [550.0, 550.0]
    assert any("inside a hard core or outside" in x and "seat u_u_suvm" in x for x in C.check(b, T, ref, ".", 405.0, False)[0])
    s = copy.deepcopy(p); s["partition_types"][T]["relay_sites"]["u_ist_x_b_o_0/q[0]"] = [550.0, 550.0]
    assert any("moved into a hard core" in x for x in C.check(s, T, ref, ".", 405.0, False)[0])
    d = copy.deepcopy(p); d["partition_types"][T]["hard_cores"][0]["origin_um"] = [510, 500]
    assert any("differs from REF outside" in x for x in C.check(d, T, ref, ".", 405.0, False)[0])
    k = copy.deepcopy(p); del k["partition_types"][T]["relay_sites"]["other"]
    assert any("dropped" in x for x in C.check(k, T, ref, ".", 405.0, False)[0])
