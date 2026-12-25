import rows_kv_hgstrip as H


def man(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1])


def hops_of(path):
    return sum(man(p, q) for p, q, _ in path)


# one slot in part A (2 stations), one in part B; the out pin of A is far from A's last station (the KV L536 / L2056 case)
CROSS = [("A", "s", "a_in", "a_out"), ("B", "s", "b_in", "b_out")]
PINS = {"a_in": [0.0, 0.0], "a_out": [1000.0, 0.0], "b_in": [1000.0, 0.0], "b_out": [1200.0, 0.0]}
REGS = [[0.0, 0.0], [10.0, 0.0], [20.0, 0.0], [1010.0, 0.0], [1200.0, 0.0]]
COUNT = {"A": 2, "B": 1}


def test_stations_go_on_the_wire_as_many_as_needed():
    paths = H.seam_paths(CROSS, REGS, PINS.__getitem__, lambda p, s: COUNT[p])
    assert len(paths) == len(REGS) - 1 and hops_of(paths[2]) == 990.0
    got = H.seam_stations(paths[2], [1, 3], 2, {0, 1})
    assert [(i, at) for i, at, _ in got] == [(0, 2), (0, 2)]
    pts = [REGS[2]] + [q for _, _, q in got] + [REGS[3]]
    assert max(man(a, b) for a, b in zip(pts, pts[1:])) <= 405.0


def test_pin_detour_and_unusable_piece():
    regs = [[0.0, 0.0], [10.0, 0.0], [990.0, 300.0], [990.0, 320.0], [1200.0, 0.0]]
    paths = H.seam_paths(CROSS, regs, PINS.__getitem__, lambda p, s: COUNT[p])
    got = H.seam_stations(paths[2], [1, 3], 2, {1})       # only B may take stations: nearest piece of B
    assert got and all(i == 1 and at == 0 for i, at, _ in got)
    assert H.seam_stations(paths[2], [1, 3], 2, set()) == []
