"""plan_standin(waypoints=True): a chain goes around hard cores by L paths and up to two box-corner waypoints; option off = unchanged."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reanchor_grown as R  # noqa: E402

OUT = (3000.0, 1000.0)
ROOT = (100.0, 500.0)
WALL = [(950.0, 200.0, 1250.0, 800.0)]            # across the straight line from the root to the target, with room above and below
ARGS = dict(relays=[], root_xy=ROOT, root_net="rst_root", ported=set(), reach=300.0, outline=OUT, clear=4.0, next_n=900, why="t")


def go(target, depth, boxes, **kw):
    a = dict(ARGS); a.update(kw)
    return R.plan_standin(target, depth, a["relays"], a["root_xy"], a["root_net"], a["ported"], a["reach"], a["outline"], a["clear"], boxes,
                          a["next_n"], a["why"], **({"waypoints": kw["waypoints"]} if "waypoints" in kw else {}))


def check_chain(rows, boxes, target, reach=300.0, root=ROOT):
    prev = root
    for r in rows:
        assert R._man(prev, r["xy"]) <= reach + 1e-6
        assert not any(a < r["xy"][0] < c and b < r["xy"][1] < d for a, b, c, d in boxes)
        prev = r["xy"]
    assert rows[-1]["xy"] == [round(target[0], 3), round(target[1], 3)] or R._man(rows[-1]["xy"], target) <= 50
    assert [r["depth"] for r in rows] == list(range(1, len(rows) + 1))


def test_straight_line_through_a_core_fails_without_waypoints_and_passes_with_them():
    # 9 hops of 300 span the 1300 + detour; depth 7 straight gets points inside the wall
    t = (1500.0, 500.0)
    rows, err = go(t, 7, WALL)
    assert rows is None and "no legal site chain" in err
    rows, err = go(t, 7, WALL, waypoints=True)
    assert err is None and len(rows) == 7
    check_chain(rows, WALL, t)
    assert any(r["xy"][1] > 800 or r["xy"][1] < 200 for r in rows)          # it really went around


def test_option_off_and_a_clear_straight_line_give_the_same_rows():
    t = (1500.0, 500.0)
    assert go(t, 7, []) == go(t, 7, [], waypoints=True)
    far = [(1000.0, 900.0, 1100.0, 990.0)]
    assert go(t, 7, far) == go(t, 7, far, waypoints=True)
    assert go(t, 7, WALL) == go(t, 7, WALL, waypoints=False)


def test_a_detour_that_is_too_long_for_the_depth_still_stops_with_the_reason():
    t = (1500.0, 500.0)
    rows, err = go(t, 5, WALL, waypoints=True)                               # 1400 straight, 5*300 = 1500, the detour needs ~1800
    assert rows is None and err and "depth 5" in err


def test_waypoint_chain_never_has_a_hop_over_the_reach_and_ends_on_the_target():
    for t in [(1500.0, 500.0), (1400.0, 300.0), (1600.0, 700.0)]:
        rows, err = go(t, 8, WALL, waypoints=True)
        assert err is None, err
        check_chain(rows, WALL, t)
        assert rows[-1]["xy"] == [t[0], t[1]]


def test_two_walls_in_a_row_a_detour_with_two_waypoints_is_found_and_no_site_is_in_a_core():
    boxes = [(900.0, 0.0, 1000.0, 900.0), (1200.0, 100.0, 1300.0, 1000.0)]  # one wall from the bottom, one from the top: an S route
    t = (1500.0, 500.0)
    d = R._detours(ROOT, t, OUT, 4.0, boxes)
    assert d and all(len(p) >= 5 for p in d)                                  # no L path or single corner clears both walls: every detour has two waypoints
    rows, err = go(t, 9, boxes, waypoints=True)
    assert err is None, err
    check_chain(rows, boxes, t)


def test_the_target_inside_a_box_is_not_hidden_by_waypoints():
    rows, err = go((1050.0, 500.0), 7, WALL, waypoints=True)
    assert rows is None or R._man(rows[-1]["xy"], (1050.0, 500.0)) <= 50     # nudged out by <= 50 um or refused, never inside
    if rows:
        assert not any(a < rows[-1]["xy"][0] < c and b < rows[-1]["xy"][1] < d for a, b, c, d in WALL)


def test_the_shortest_detour_comes_first_and_the_cap_decides_which_detours_are_tried(monkeypatch):
    d = R._detours(ROOT, (1500.0, 500.0), OUT, 4.0, [(900.0, 0.0, 1000.0, 900.0), (1200.0, 100.0, 1300.0, 1000.0)])
    ln = [sum(R._man(p[i], p[i + 1]) for i in range(len(p) - 1)) for p in d]
    assert ln == sorted(ln) and 1 < len(d) <= R.WAYPOINT_MAX
    # the root hugs the outline (y=2 < clear): the shortest detour has sites nudged off the edge and a hop over the reach, so it is refused;
    # the next one is accepted.  With the cap at 1 only the shortest is tried, so the plan stops; with 2 it passes.
    root, box, t, depth = (100.0, 2.0), [(1066.748831125131, 24.834088330350458, 1203.7031195866132, 746.6592264554027)], (1906.0612134205, 291.3090222277792), 7
    def run():
        return R.plan_standin(t, depth, [], root, "r", set(), 300.0, OUT, 4.0, box, 900, "x", waypoints=True)
    assert run()[0] is not None
    monkeypatch.setattr(R, "WAYPOINT_MAX", 1)
    assert run()[0] is None
    monkeypatch.setattr(R, "WAYPOINT_MAX", 2)
    assert run()[0] is not None
    assert R.plan_standin(t, depth, [], root, "r", set(), 300.0, OUT, 4.0, box, 900, "x")[0] is None       # option off: stops, as before


def test_leg_clear_and_detours_helpers():
    assert R._leg_clear((0, 0), (500, 0), WALL) and not R._leg_clear((0, 500), (2000, 500), WALL)
    assert R._leg_clear((950, 0), (950, 1000), WALL)                        # along an edge touches nothing
    for p in R._detours((100.0, 500.0), (1500.0, 500.0), OUT, 4.0, WALL):
        assert all(R._leg_clear(p[i], p[i + 1], WALL) for i in range(len(p) - 1))
    assert R._along([(0, 0), (100, 0), (100, 50)], 120) == (100.0, 20.0)


def _reanchor_with(monkeypatch, **kw):
    import test_reanchor_grown as T
    seen = []
    real = R.plan_standin
    def spy(*a, **k):
        seen.append(dict(k))
        return real(*a, **k)
    monkeypatch.setattr(R, "plan_standin", spy)
    out, _, err = R.reanchor(T.plan_s(("rst_rl_9", 3, (650.0, 0.0))), "T", ".", tree=T.tree3(), ported_fn=lambda t: set(), standins=True, reach=500.0,
                             outline=(1000.0, 1000.0), clear=8.64, boxes=(), **kw)
    assert err is None
    return seen


def test_reanchor_passes_waypoints_to_the_planner_only_when_asked(monkeypatch):
    on = _reanchor_with(monkeypatch, waypoints=True)
    assert on and all(k.get("waypoints") is True for k in on)
    off = _reanchor_with(monkeypatch)
    assert off and all("waypoints" not in k for k in off)


def test_reanchor_cli_takes_the_waypoints_flag(monkeypatch, capsys):
    got = {}
    def fake_reanchor(*a, **k):
        got.update(k); return None, [], "stop"
    monkeypatch.setattr(R, "reanchor", fake_reanchor)
    src = Path(R.__file__).read_text()
    assert '"--waypoints"' in src and 'waypoints="--waypoints" in argv' in src
