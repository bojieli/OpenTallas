"""hopfix_kv (S81-HOPS-RESET 12-11): station-0 re-site to the kit face flop, and the lens search for an inserted station."""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hopfix_kv as K  # noqa: E402


def slot(**kw):
    s = dict(name="ft0", stations=3, in_face="S", out_face="N", in_window_um=[6.0, 242.0],
             regs_um=[[340.0, 0.0], [300.0, 180.0], [300.0, 480.0]], bit_sites_um=[[[300.0, 180.0]], [[300.0, 480.0]]])
    s.update(kw)
    return s


def test_s0_face_point_per_face():
    t = dict(outline_um=[1000.0, 2000.0])
    assert K.s0_face_point(t, slot(in_face="S")) == [124.0, 0.0]
    assert K.s0_face_point(t, slot(in_face="N")) == [124.0, 2000.0]
    assert K.s0_face_point(t, slot(in_face="W")) == [0.0, 124.0]
    assert K.s0_face_point(t, slot(in_face="E")) == [1000.0, 124.0]
    assert K.s0_face_point(t, slot(in_window_um=None)) is None


def test_lens_points_keep_both_hops_within_limit_and_sort_by_larger_hop():
    pts = K._lens_points([0.0, 0.0], [0.0, 500.0], 405.0, (1000.0, 1000.0))
    assert pts
    for big, tot, x, y in pts:
        assert abs(x) + abs(y) <= 405.0 and abs(x) + abs(y - 500.0) <= 405.0
        assert big == max(abs(x) + abs(y), abs(x) + abs(y - 500.0))
    assert [p[0] for p in pts] == sorted(p[0] for p in pts)
    assert pts[0][0] <= 260.0                                   # a balanced split of a 500 um hop exists


def test_insert_lens_skips_macro_points_and_moves_the_neighbour_group(monkeypatch):
    K.LIMIT_UM[0] = 405.0
    s = slot(stations=2, regs_um=[[0.0, 0.0], [0.0, 551.0]], bit_sites_um=[[[0.0, 551.0]]])
    t = dict(outline_um=[1000.0, 1000.0])
    monkeypatch.setattr(K.SF, "macro_boxes", lambda t_: [(-5.0, 200.0, 5.0, 350.0)])          # the straight line is blocked
    monkeypatch.setattr(K.SF, "group_at", lambda t_, s_, st, delta, base=None: [[b[0] + delta[0], b[1] + delta[1]] for b in base])
    assert K._insert_lens(t, s, 0)
    assert s["stations"] == 3 and len(s["regs_um"]) == 3 and len(s["bit_sites_um"]) == 2
    x, y = s["regs_um"][1]
    assert not (-5.0 < x < 5.0 and 200.0 < y < 350.0)
    assert abs(x) + abs(y) <= 404.0 and abs(x) + abs(y - 551.0) <= 404.0


def test_insert_lens_refuses_when_no_group_seats(monkeypatch):
    K.LIMIT_UM[0] = 405.0
    s = slot(stations=2, regs_um=[[0.0, 0.0], [0.0, 551.0]], bit_sites_um=[[[0.0, 551.0]]])
    monkeypatch.setattr(K.SF, "macro_boxes", lambda t_: [])
    monkeypatch.setattr(K.SF, "group_at", lambda *a, **k: None)
    before = copy.deepcopy(s)
    assert not K._insert_lens(dict(outline_um=[1000.0, 1000.0]), s, 0)
    assert s == before


def test_insert_station_undoes_an_unbalanced_straight_seat_for_a_lens_point(monkeypatch):
    K.LIMIT_UM[0] = 405.0
    s = slot(stations=2, regs_um=[[0.0, 0.0], [0.0, 551.0]], bit_sites_um=[[[0.0, 551.0]]])
    t = dict(outline_um=[1000.0, 1000.0])

    def far_seat(t_, s_, j):           # the stock seat found only the 0.2 fraction: 110 + 441
        s_["regs_um"].insert(j + 1, [0.0, 110.0]); s_["bit_sites_um"].insert(j, [[0.0, 110.0]]); s_["stations"] += 1
        return True
    monkeypatch.setattr(K, "_ins", far_seat)
    monkeypatch.setattr(K.SF, "macro_boxes", lambda t_: [])
    monkeypatch.setattr(K.SF, "group_at", lambda t_, s_, st, delta, base=None: [[b[0] + delta[0], b[1] + delta[1]] for b in base])
    assert K.insert_station(t, s, 0)
    assert s["stations"] == 3 and len(s["regs_um"]) == 3
    r = s["regs_um"]
    assert max(abs(r[0][0] - r[1][0]) + abs(r[0][1] - r[1][1]), abs(r[2][0] - r[1][0]) + abs(r[2][1] - r[1][1])) <= 404.0


def test_insert_station_keeps_a_balanced_straight_seat(monkeypatch):
    K.LIMIT_UM[0] = 405.0
    s = slot(stations=2, regs_um=[[0.0, 0.0], [0.0, 551.0]], bit_sites_um=[[[0.0, 551.0]]])

    def mid_seat(t_, s_, j):
        s_["regs_um"].insert(j + 1, [0.0, 275.5]); s_["bit_sites_um"].insert(j, [[0.0, 275.5]]); s_["stations"] += 1
        return True
    monkeypatch.setattr(K, "_ins", mid_seat)
    assert K.insert_station({}, s, 0)
    assert s["regs_um"][1] == [0.0, 275.5] and K.LENS_SEATS[0] >= 0


def test_resite_s0_moves_to_the_face_only_when_the_hop_into_s0_shrinks(monkeypatch):
    t = dict(outline_um=[1000.0, 2000.0], ft_slots=[slot(), slot(name="ft1", regs_um=[[124.0, 0.0], [300.0, 180.0], [300.0, 480.0]])])
    raw = dict(partition_types={"T": t})
    monkeypatch.setattr(K, "s0_owners", lambda P, found, lim: [("T", "ft0"), ("T", "ft1")])
    state = {}

    def worst(P, tn, sn):
        s = next(x for x in t["ft_slots"] if x["name"] == sn)
        return abs(s["regs_um"][0][0] - 124.0) + 276.0              # hop into S0 = seam 276 + offset of S0 from the pin x
    monkeypatch.setattr(K, "worst_into_s0", worst)
    K.S0_RESITES.clear()
    assert K.resite_s0(None, raw, [], 405.0) == 1                   # ft1 is already at the pin: untouched
    assert t["ft_slots"][0]["regs_um"][0] == [124.0, 0.0] and "regs_um[0]" in t["ft_slots"][0]["note"]
    assert t["ft_slots"][1]["regs_um"][0] == [124.0, 0.0]
    assert K.S0_RESITES[0]["hop_before"] == 492.0 and K.S0_RESITES[0]["hop_after"] == 276.0


def test_resite_s0_skips_slots_with_a_station_zero_bit_group(monkeypatch):
    s = slot(bit_sites_um=[[[1.0, 1.0]], [[2.0, 2.0]], [[3.0, 3.0]]])          # one group per station: S0 has placed bits
    t = dict(outline_um=[1000.0, 2000.0], ft_slots=[s])
    monkeypatch.setattr(K, "s0_owners", lambda P, found, lim: [("T", "ft0")])
    monkeypatch.setattr(K, "worst_into_s0", lambda P, tn, sn: 500.0)
    K.S0_RESITES.clear()
    assert K.resite_s0(None, dict(partition_types={"T": t}), [], 405.0) == 0
    assert s["regs_um"][0] == [340.0, 0.0]
