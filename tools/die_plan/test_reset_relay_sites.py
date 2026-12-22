import pytest

import reset_relay_sites as M


class Map:
    """bay map of one type: rows {y nm: free ranges of body lower-left x nm}; body 1.62 um, site 54 nm (clock_free_bays.BayMap form)"""
    site, body = 54, (1620, 270)

    def __init__(self, rows):
        self.rows = {y: ("N", r, [a for a, _ in r]) for y, r in rows.items()}

    def nearest(self, x, y, accept=None, max_um=None):
        best = None
        for row, (_o, ranges, _s) in self.rows.items():
            for a, b in ranges:
                v = a
                while v <= b:
                    d = abs(v - x) + abs(row - y)
                    if d <= max_um * 1000 and (best is None or d < best[0]) and accept(v, row):
                        best = (d, (v, row))
                    v += self.site
        return best and best[1]


class Plan:
    """two parts side by side, type frame = die frame minus the origin"""
    def __init__(self, parts):
        self.parts = {n: dict(type=t, origin_um=[r[0], r[1]]) for n, (t, r) in parts.items()}
        self.types = {t: dict(outline_um=[r[2] - r[0], r[3] - r[1]]) for _n, (t, r) in parts.items()}

    def to_die(self, n, xy):
        o = self.parts[n]["origin_um"]
        return (xy[0] + o[0], xy[1] + o[1])

    def to_type(self, n, xy):
        o = self.parts[n]["origin_um"]
        return (xy[0] - o[0], xy[1] - o[1])


def sites(maps, legal=None, parts=None):
    P = Plan(parts or {"A": ("ta", (0, 0, 1000, 100)), "B": ("tb", (1000, 0, 2000, 100))})
    s = M.Sites(P, "/nowhere", legal, load=None)
    s.maps = dict(maps)
    s.seen = {k: v is not None for k, v in maps.items()}
    return s


def test_window_free_needs_one_free_range_under_the_whole_spot():
    m = Map({0: [[0, 5400], [10800, 12420]]})
    assert M.window_free(m, 0, 0, 4320) and M.window_free(m, 5400, 0, 1620) and not M.window_free(m, 5400, 0, 1620 + 54)
    assert M.window_free(m, 2700, 0, 4320)                    # bodies 2700 .. 5400 are free: the spot 2700 .. 7020 is
    assert not M.window_free(m, 2754, 0, 4320)                # one site further the last body would start at 5454
    assert not M.window_free(m, 10800, 0, 4320)               # a 3.24 um gap does not hold a 4.32 um spot
    assert M.window_free(m, 10800, 0, 3240)
    assert not M.window_free(m, 27, 0, 4320)                  # off the site grid
    assert not M.window_free(m, 0, 270, 4320) and not M.window_free(m, -54, 0, 4320)


def test_stages_needed_and_balance():
    assert M.stages_needed(405.0, 405, 380) == 0 and M.stages_needed(405.1, 405, 380) == 1
    assert M.stages_needed(822.8, 405, 380) == 2 and M.stages_needed(760.0, 405, 380) == 1 and M.stages_needed(1141.0, 405, 380) == 3
    assert M.balance({"n59": ("coll", 2), "ctlm": ("coll", 1), "x": ("other", 1)}) == {"n59": 2, "ctlm": 2, "x": 1}


def test_chain_sites_keeps_every_segment_within_the_step():
    a, b = (0.0, 0.0), (822.0, 0.0)
    ch = M.chain_sites(a, b, 2, 380.0, lambda t, ok: t if ok(t) else None)
    assert ch == [(274.0, 0.0), (548.0, 0.0)] and max(M.segments(a, ch, b)) == 274.0
    assert M.chain_sites(a, b, 1, 380.0, lambda t, ok: t if ok(t) else None) is None          # one stage cannot do 822 um in 380 um steps
    moved = M.chain_sites(a, b, 2, 380.0, lambda t, ok: next(c for c in ((t[0] + 200, 0.0), (t[0] + 100, 0.0)) if ok(c)))
    assert moved == [(374.0, 0.0), (748.0, 0.0)]              # stage 1: +200 would be 474 um from the source: refused, +100 taken; stage 2: +200 fits


def test_find_takes_the_nearest_free_spot_and_never_the_same_twice():
    m = Map({27000: [[100000, 130000]], 54000: [[300000, 310000]]})
    s = sites({"ta": m, "tb": None})
    c = s.find((105.0, 27.0), lambda c: True)
    assert c is not None and abs(c[0] - 105.0) < 0.06 and abs(c[1] - 27.135) < 1e-6 and s.last["part"] == "A"
    r = s.last["rect_um"]
    assert round(r[2] - r[0], 3) == 4.32 and round(r[3] - r[1], 3) == 0.27
    c2 = s.find((105.0, 27.0), lambda c: True)
    assert c2 is not None and abs(c2[0] - c[0]) >= 4.32 + M.STAGE_CLEAR_UM - 1e-6             # the first spot is taken, with its clearance
    assert s.find((105.0, 27.0), lambda c: c[0] > 290.0, search=120.0) is None                  # the only spot that passes ok() is beyond the search
    assert s.find((105.0, 27.0), lambda c: c[0] > 290.0, search=250.0)[0] > 290.0


def test_find_refuses_illegal_sites_and_parts_without_a_map():
    m = Map({27000: [[100000, 110000]]})
    assert sites({"ta": m, "tb": None}, legal=lambda p: False).find((105.0, 27.0), lambda c: True) is None
    assert sites({"ta": m, "tb": None}, legal=lambda p: p[0] >= 107.0).find((105.0, 27.0), lambda c: True)[0] >= 107.0 + 2.16
    s = sites({"ta": None, "tb": None})
    assert s.find((1500.0, 27.0), lambda c: True) is None    # tb has no bay map: nothing is offered, no site is invented
    s = sites({"ta": m, "tb": None})
    assert s.find((1105.0, 27.0), lambda c: True) is None    # nor is the map of another type read for a part without one
    assert s.taken == []


def test_find_looks_in_the_neighbour_part_when_the_part_under_the_target_is_full():
    s = sites({"ta": Map({}), "tb": Map({27000: [[10000, 20000]]})})
    c = s.find((980.0, 27.0), lambda c: True)
    assert c is not None and s.last["part"] == "B" and c[0] > 1000.0


def legs_fixture(extra=()):
    rows = [dict(part="n59", type="tn", parent="coll", site=6, source="coll.rst_o_1", a=[0.0, 27.0], b=[822.0, 27.0], hop_um=822.0),
            dict(part="ctlm", type="tc", parent="coll", site=9, source="coll.rst_o_2", a=[0.0, 54.0], b=[500.0, 54.0], hop_um=500.0),
            dict(part="near", type="tx", parent="coll", site=1, source="coll.rst_o_0", a=[0.0, 0.0], b=[300.0, 0.0], hop_um=300.0)]
    return rows + list(extra)


def wide():
    full = [[0, 1990000]]
    return sites({"ta": Map({27000: full, 54000: full})}, parts={"A": ("ta", (0, 0, 2000, 100))})


def test_plan_legs_seats_only_legs_over_the_hop_with_equal_depth_per_parent():
    decl, rows = M.plan_legs(legs_fixture(), 405.0, 25.0, wide(), log=lambda *_: None)
    assert set(decl) == {"n59", "ctlm"}                       # the 300 um leg takes no stage
    assert decl["n59"]["parent"] == "coll" and decl["n59"]["site"] == 6 and decl["ctlm"]["site"] == 9     # parent and output number as solved
    assert len(decl["n59"]["sites_um"]) == len(decl["ctlm"]["sites_um"]) == 2                 # ctlm alone needs 1: balanced to its sibling's 2
    by = {r["part"]: r for r in rows}
    assert by["ctlm"]["fewest_stages"] == 1 and by["ctlm"]["stages"] == 2
    for r in rows:
        assert r["max_segment_um"] <= 405.0 and len(r["segments_um"]) == r["stages"] + 1
    spots = [s["rect_um"] for r in rows for s in r["sites"]]
    for i, p in enumerate(spots):
        for q in spots[:i]:
            assert not (p[0] < q[2] and q[0] < p[2] and p[1] < q[3] and q[1] < p[3])           # no two stages on one spot


def test_plan_legs_goes_one_stage_deeper_when_a_gap_in_the_free_sites_breaks_the_chain():
    # free sites at 0..60, 390..430 and 600..640 um only.  2 stages: the first has to sit 62..380 um from the source, and the
    # free sites within the 150 um search of its place (274 um) start at 390 um: no chain.  3 stages (60, 411, 616 um) fit.
    s = sites({"ta": Map({27000: [[0, 60000], [390000, 430000], [600000, 640000]]})}, parts={"A": ("ta", (0, 0, 2000, 100))})
    said = []
    decl, rows = M.plan_legs([legs_fixture()[0]], 405.0, 25.0, s, log=said.append)
    assert len(decl["n59"]["sites_um"]) == 3 and rows[0]["fewest_stages"] == 2 and rows[0]["max_segment_um"] <= 405.0
    assert len(said) == 1 and "trying 3" in said[0] and len(s.taken) == 3                    # the failed depth gave its sites back


def test_plan_legs_fails_by_name_when_no_depth_has_a_chain_of_free_sites():
    s = sites({"ta": Map({27000: [[0, 60000]]})}, parts={"A": ("ta", (0, 0, 2000, 100))})
    with pytest.raises(M.RelayError, match="no chain of free relay sites for the legs of coll"):
        M.plan_legs([legs_fixture()[0]], 405.0, 25.0, s, log=lambda *_: None)
    assert s.taken == []


def test_plan_legs_refuses_a_final_segment_over_the_hop():
    s = wide()
    row = dict(legs_fixture()[0])
    with pytest.raises(M.RelayError, match="over the hop"):
        M.plan_legs([row], 405.0, -200.0, s, log=lambda *_: None)      # a planning step above the hop must not get through
