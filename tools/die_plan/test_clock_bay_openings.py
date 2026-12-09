"""openings only where the map proves the database free; merged only across proven-free spans; exact decomposition"""
import clock_bay_openings as O
import clock_free_bays as B
from test_clock_free_bays import make


def overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def wires(tmp_path):
    nets = (" - a ( x y ) + USE SIGNAL\n   + ROUTED M3 ( 3000 0 ) ( * 270 )\n   NEW M5 ( 7000 0 ) ( * 270 )\n"
            "   NEW M1 ( 9000 100 ) ( 9100 * ) ;\n")
    return make(tmp_path, nets=nets)("stack")


def test_openings_never_cover_block_metal(tmp_path):
    m = wires(tmp_path)
    bays = [(x, 0) for x in (0, 1620, 3780, 5994) if m.free(x, 0)]
    assert len(bays) >= 3
    got = O.openings(m, bays)
    metal = {"M3": (2991, -9, 3009, 279), "M5": (6988, -12, 7012, 282), "M1": (8991, 91, 9109, 109)}
    for L, r in metal.items():
        assert not any(overlap(o, r) for o in got[L]), (L, got[L])
    for x, y in bays:                                      # every bay keeps its body on M1 / M2 and two columns above
        assert any(o[0] <= x and o[2] >= x + 1620 for o in got["M1"])
        assert sum(1 for o in got["M3"] if overlap(o, (x, y, x + 1620, y + 270))) >= 1


def test_merge_only_across_proven_free_span(tmp_path):
    m = wires(tmp_path)
    a = O.body_openings(m, [(0, 270), (1620, 270), (3240, 270)])
    assert a == [(0, 270, 4860, 540)]                      # one legal run
    b = O.body_openings(m, [(0, 270), (9180, 270)])        # the M1 wire (y 0.1) splits the runs of row 0 only
    assert len(b) == 1
    c = O.body_openings(m, [(0, 0), (9180, 0)])
    assert len(c) == 2
    cols = O.column_openings(m, [(1620, 0), (3780, 0)])
    assert all(not overlap(o, (2991, 0, 3009, 270)) for o in cols)


def test_rect_minus_is_exact():
    r = (0, 0, 100, 100)
    holes = [(10, 10, 20, 20), (15, 15, 30, 30), (50, 0, 60, 100)]
    for got in (O.rect_minus(r, holes), O._decompose(r, holes)):
        cells = {(i, j) for i in range(100) for j in range(100) if not any(a <= i < c and b <= j < d for a, b, c, d in holes)}
        have = [(i, j) for a, b, c, d in got for i in range(a, c) for j in range(b, d)]
        assert len(have) == len(set(have)) and set(have) == cells


def test_open_lef_cuts_obs_and_pg_m7_only_and_access(tmp_path):
    lef = """MACRO t
  PIN VDD
    USE POWER ;
    PORT
      LAYER M7 ;
        RECT 0.000 0.000 10.800 0.270 ;
    END
  END VDD
  PIN a[0]
    USE SIGNAL ;
    PORT
      LAYER M5 ;
        RECT 0.000 0.000 1.000 0.270 ;
    END
  END a[0]
  OBS
    LAYER M1 ;
      RECT 0.000 0.000 10.800 1.080 ;
    LAYER M3 ;
      RECT 0.000 0.000 10.800 1.080 ;
  END
END t
"""
    m = wires(tmp_path)
    bays = [(0, 0)]
    opens = O.openings(m, bays)
    new, st = O.open_lef(lef, opens)
    assert "RECT 0.000 0.000 1.000 0.270 ;" in new          # signal pin untouched
    import block_metal as BM
    obs = BM.lef_parts(new)[2]
    assert not any(overlap(r, (0, 0, 1620, 270)) for r in obs["M1"])
    assert st["M1"][0] == 1 and st["M3"][1] >= 2
    a = O.access(m, bays, obs)
    assert a == dict(bays=1, two=1, one=0, none=0, body_blocked=0, blocked_by={})
    a = O.access(m, bays, dict(obs, M6=[(0, 0, 1620, 270)]))
    assert a["none"] == 1 and a["blocked_by"]["M6"] > 0


def test_columns_avoid_block_metal(tmp_path):
    m = wires(tmp_path)
    free = O.Columns(m)(0, 0)
    assert len(free) == 2 and free == m.two_columns(0, 0)
    blocked = dict(M4=[free[0]])
    got = O.Columns(m, blocked)(0, 0)
    assert got and not any(overlap(c, free[0]) for c in got)
    assert O.Columns(m, dict(M6=[(0, 0, 1620, 270)]))(0, 0) == []
    cols = O.openings(m, [(0, 0)], columns=O.Columns(m, blocked))["M4"]
    assert not any(overlap(o, free[0]) for o in cols)


def test_three_columns_for_a_flop_bay(tmp_path):
    m = wires(tmp_path)
    c = O.Columns(m, n=3)(0, 0)
    assert len(c) == 3 and all(a[2] <= b[0] for a, b in zip(c, c[1:]))
    got = O.openings(m, [(0, 0)], columns=O.Columns(m, n=3))["M5"]
    assert all(any(o[0] <= a and o[2] >= cc for o in got) for a, _, cc, _ in c)


def test_margin_widens_every_opening_in_x_only():
    import clock_bay_openings as BO
    assert BO.widen([(1000, 5, 2620, 275)], 200) == [(800, 5, 2820, 275)]
    assert BO.widen([(100, 5, 300, 275)], 200) == [(0, 5, 500, 275)]
    assert BO.widen([(1, 2, 3, 4)], 0) == [(1, 2, 3, 4)]
