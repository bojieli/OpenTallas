"""S81-SLIVER-SHORTS 2026-12-11: unit tests for pg_sliver_repair.py pure geometry (no odb, no docker).

The real geometry is col_h10_r2 cl8b686b3e (db a6cada09f021) macro dsfd_qbank_N u_bound.u_u_bn13: M5 supply comb on a
4.32 um pitch (VDD fingers 171.864 + 4.32 k, VSS fingers 171.672 + 4.32 k, 120 nm wide), die PG landing pads
(via5_6_120_288) on the M6 VDD rail y 831.648-831.936 every 2.7 um from x 158.22.  The record's two slivers on that row
are at x 171.72 and 193.32 (72 x 288 nm VDD|VSS)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pg_sliver_repair as R  # noqa: E402

U = 1000


def rect(x0, y0, x1, y1):
    return tuple(int(round(v * U)) for v in (x0, y0, x1, y1))


def real_row():
    pg, foreign, same = [], [], []
    for k in range(14):
        x = 158.22 + 2.7 * k
        pg.append(dict(id="VDD/0/%d/0" % k, net="VDD", kind="via", rect=rect(x, 831.648, x + 0.12, 831.936)))
    for k in range(14):
        v = ("VDD", rect(158.904 + 4.32 * k, 830.523, 159.024 + 4.32 * k, 837.021), "dsfd_qbank_N|bn13|VDD")
        s = ("VSS", rect(158.712 + 4.32 * k, 830.509, 158.832 + 4.32 * k, 837.035), "dsfd_qbank_N|bn13|VSS")
        foreign += [v, s]
        same += [v]
    return pg, foreign, same


def test_overlap_is_strict():
    assert R.overlap((0, 0, 10, 10), (5, 5, 15, 15))
    assert not R.overlap((0, 0, 10, 10), (10, 0, 20, 10))      # touching edge: no area, no short
    assert not R.overlap((0, 0, 10, 10), (0, 11, 10, 20))


def test_real_row_two_slivers_at_record_positions():
    pg, foreign, same = real_row()
    res = R.plan(pg, foreign, same_net=same)
    hit = sorted(i["rect"][0] / U for i in res["items"])
    # the record lists 171.72 and 193.32 on this row (also 214.92 would be past the comb: not generated here)
    assert 171.72 in hit and 193.32 in hit
    assert all(i["action"] == "delete-via" for i in res["items"])
    assert len(res["delete"]) == len(res["items"])
    assert res["by_owner"]["dsfd_qbank_N"] >= 2


def test_via_over_own_net_pin_only_is_kept():
    pg = [dict(id="a", net="VDD", kind="via", rect=rect(10.0, 0, 10.12, 0.288))]
    foreign = [("VDD", rect(10.0, -1, 10.12, 5), "m|i|VDD")]            # a real tie to its own net
    assert R.plan(pg, foreign)["delete"] == []


def test_via_over_other_net_pin_and_own_pin_is_deleted_and_counted_tie_lost():
    pg = [dict(id="a", net="VDD", kind="via", rect=rect(10.0, 0, 10.12, 0.288))]
    own = ("VDD", rect(10.1, -1, 10.3, 5), "m|i|VDD")
    other = ("VSS", rect(9.9, -1, 10.02, 5), "m|i|VSS")
    res = R.plan(pg, [own, other], same_net=[own])
    assert res["delete"] == ["a"] and res["ties_lost"] == 1 and res["items"][0]["tie_lost"] == 1


def test_via_over_signal_wire_and_open_pin_is_foreign():
    pg = [dict(id="a", net="VSS", kind="via", rect=rect(0, 0, 0.12, 0.288)),
          dict(id="b", net="VSS", kind="via", rect=rect(5, 0, 5.12, 0.288))]
    foreign = [("sigA", rect(0.096, 0, 0.12, 3), "wire|sigA"), ("<open>", rect(5.1, 0, 5.2, 1), "m|i|CLK")]
    assert R.plan(pg, foreign)["delete"] == ["a", "b"]


def test_clear_via_untouched():
    pg = [dict(id="a", net="VDD", kind="via", rect=rect(0, 0, 0.12, 0.288))]
    assert R.plan(pg, [("VSS", rect(0.2, 0, 0.32, 1), "m|i|VSS")])["delete"] == []


def test_strap_cut_and_pieces_vertical():
    strap = dict(id="s", net="VDD", kind="wire", rect=rect(213.876, 810.048, 213.996, 961.536))
    pin = ("VSS", rect(213.96, 900.0, 214.08, 919.332), "dsfd_node_NNfd|u|VSS")   # 36 nm over the strap, 19.3 um long
    res = R.plan([strap], [pin])
    assert res["delete"] == [] and list(res["cut"]) == ["s"]
    (a, b), = res["cut"]["s"]
    assert (a, b) == (900000 - R.CUT_MARGIN_DBU_DEFAULT, 919332 + R.CUT_MARGIN_DBU_DEFAULT)
    ps = R.pieces(strap["rect"], res["cut"]["s"], True)
    assert ps == [(213876, 810048, 213996, a), (213876, b, 213996, 961536)]
    # no piece overlaps the pin any more
    assert not any(R.overlap(p, pin[1]) for p in ps)


def test_pieces_edge_cases():
    r = (0, 0, 100, 1000)
    assert R.pieces(r, [(-50, 2000)], True) == []                 # whole strap overlapped
    assert R.pieces(r, [(0, 300)], True) == [(0, 300, 100, 1000)]
    assert R.pieces(r, [(700, 5000)], True) == [(0, 0, 100, 700)]
    assert R.pieces((0, 0, 1000, 100), [(300, 400)], False) == [(0, 0, 300, 100), (400, 0, 1000, 100)]


def test_strap_cuts_merge_when_pins_are_close():
    strap = dict(id="s", net="VDD", kind="wire", rect=rect(0, 0, 0.12, 100))
    pins = [("VSS", rect(0.1, 10, 0.2, 20), "m|1|VSS"), ("VSS", rect(0.1, 20.05, 0.2, 30), "m|2|VSS")]
    res = R.plan([strap], pins)
    assert len(res["cut"]["s"]) == 1


def test_deterministic_and_input_not_mutated():
    pg, foreign, same = real_row()
    a = R.plan(pg, foreign, same_net=same)
    b = R.plan(list(reversed(pg)), foreign, same_net=same)
    assert a == b


def test_plan_scales_linearly_enough():
    import time
    pg = [dict(id="v%d" % k, net="VDD", kind="via", rect=rect(k * 2.7 % 3000, k // 1000, k * 2.7 % 3000 + 0.12, k // 1000 + 0.288)) for k in range(60000)]
    foreign = [("VSS", rect(i * 4.32, 0, i * 4.32 + 0.12, 60), "m|i|VSS") for i in range(600)]
    t0 = time.time()
    R.plan(pg, foreign)
    assert time.time() - t0 < 20


def test_tie_lost_via_is_reseated_onto_its_own_pin():
    pg = [dict(id="a", net="VDD", kind="via", rect=rect(10.0, 0, 10.12, 0.288))]
    own = ("VDD", rect(10.1, -1, 10.3, 5), "m|i|VDD")
    other = ("VSS", rect(9.9, -1, 10.02, 5), "m|i|VSS")
    it = R.plan(pg, [own, other], same_net=[own])["items"][0]
    assert it["reseat_dx"] == [140]                           # pad centre 10.06 -> pin centre 10.2
    # a foreign finger where the shifted pad would land: no reseat
    block = ("VSS", rect(10.2, -1, 10.3, 5), "m|i|VSS2")
    assert R.plan(pg, [own, other, block], same_net=[own])["items"][0]["reseat_dx"] == []
    # real row: the ties only exist where the pad also overlaps a same-net finger
    pg2, foreign, same = real_row()
    for it in R.plan(pg2, foreign, same_net=same)["items"]:
        assert it["reseat_dx"] == [] or it["tie_lost"] >= 1
