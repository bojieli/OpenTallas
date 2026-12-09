import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_ftreseat as F

DENSE = [[0.0, 575.0]] + [[307.0 + 200.0 * i, 290.0] for i in range(18)]      # 19 stations, ~200 um apart


def test_dense_slot_goes_to_the_reach():
    new, why = F.reseat_slot(DENSE, 3818.88, 1520.0, [], [], [], 340.0)
    assert why is None and new[0] == DENSE[0] and new[-1] == DENSE[-1]
    hops = [F.man(a, b) for a, b in zip(new, new[1:])]
    assert max(hops) <= 340.0 and len(new) == math.ceil(F.path_len(DENSE) / 340.0) + 1 < len(DENSE)
    assert all(F.man(b, new[0]) > F.man(a, new[0]) for a, b in zip(new, new[1:]))      # forward only


def test_station_avoids_a_macro_and_a_reserved_site():
    L = F.path_len(DENSE)
    n = math.ceil(L / 340.0) + 1
    q = F.point_at(DENSE, L * 3 / (n - 1))
    box = (q[0] - 40, q[1] - 40, q[0] + 40, q[1] + 40)
    new, why = F.reseat_slot(DENSE, 3818.88, 1520.0, [box], [], [(q[0] + 60, q[1])], 340.0)
    assert why is None
    assert not any(box[0] < x < box[2] and box[1] < y < box[3] for x, y in new)
    assert all(abs(x - q[0] - 60) >= 8.64 or abs(y - q[1]) >= 8.64 for x, y in new)


def test_no_legal_seat_keeps_the_slot_and_says_why():
    wall = (100.0, -10.0, 3700.0, 1600.0)                        # a macro over the whole path
    new, why = F.reseat_slot(DENSE, 3818.88, 1520.0, [wall], [], [], 340.0)
    assert new is None and "no legal seat" in why


def test_sparse_slot_is_left_alone():
    sparse = [[0.0, 0.0], [300.0, 0.0], [600.0, 0.0]]
    new, why = F.reseat_slot(sparse, 700.0, 100.0, [], [], [], 340.0)
    assert new is None and why.startswith("already")


def test_uneven_slot_at_the_needed_count_is_respaced_without_a_new_station():
    uneven = [[0.0, 0.0], [100.0, 0.0], [200.0, 0.0], [600.0, 0.0], [700.0, 0.0], [800.0, 0.0], [1100.0, 0.0]]
    # 1100 um / 340 -> 4 hops -> 5 stations: fewer than 7, so this one shrinks; an even 4-hop slot of 5 is 'needs 5 = have 5'
    five = [[0.0, 0.0], [150.0, 0.0], [300.0, 0.0], [700.0, 0.0], [1300.0, 0.0]]
    new, why = F.reseat_slot(five, 1400.0, 100.0, [], [], [], 340.0)
    assert why is None and len(new) == 5 and max(F.man(a, b) for a, b in zip(new, new[1:])) <= 340.0
    new, why = F.reseat_slot(uneven, 1200.0, 100.0, [], [], [], 340.0)
    assert why is None and len(new) == 5


def test_bit_sites_follow_the_stations():
    tpl = [[10.0 + 2.808 * (i % 3), 100.0 + 0.27 * (i // 3)] for i in range(30)]
    slot = {"name": "ft", "width": 30, "bit_sites_um": [tpl] * 4, "bit_site_cell_um": [1.404, 0.27]}
    new = [[0.0, 0.0], [300.0, 50.0], [600.0, 50.0], [900.0, 50.0], [1200.0, 0.0]]
    F.rebuild_bit_sites(slot, new)
    st = slot["bit_sites_um"]
    assert len(st) == len(new) - 1 and all(len(s) == 30 for s in st)
    for j, s in enumerate(st):
        cx = (min(p[0] for p in s) + max(p[0] for p in s)) / 2
        cy = (min(p[1] for p in s) + max(p[1] for p in s)) / 2
        assert abs(cx - new[j + 1][0]) < 0.2 and abs(cy - new[j + 1][1]) < 0.6
    assert F.bank_size(slot)[1] > 2.0


def test_narrow_limit_is_the_signal_reach_and_never_adds_stations():
    dense = [[300.0 * i, 0.0] for i in range(8)]                    # 2,100 um, 300 apart
    new, why = F.reseat_slot(dense, 2200.0, 100.0, [], [], [], 405.0)
    assert why is None and len(new) == 7 and max(F.man(a, b) for a, b in zip(new, new[1:])) <= 405.0
    new, why = F.reseat_slot(dense, 2200.0, 100.0, [], [], [], 340.0)
    assert new is None and why.startswith("already 8")             # 340 needs all 8: left alone, nothing added
