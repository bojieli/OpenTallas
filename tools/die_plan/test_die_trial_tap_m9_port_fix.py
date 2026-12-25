#!/usr/bin/env python3
"""--tap-m9-port-fix of die_trial.py (DIE-HEAD private patch TAPFIX, COORD 12-24): an M9 tap port of a plan part that misses its block clock pin after the snap becomes a legal
M8 stub on the pin; the written-port check of M9 ports turns strict.  DEFAULT OFF: with the flag off the output and the check are those of main.  Functions pulled out by ast."""
import ast, math
from pathlib import Path

SRC = Path(__file__).with_name("die_trial.py")
tree = ast.parse(SRC.read_text())
FUNCS = {"m9_port_box", "m9_overlaps", "m9_port_ok", "pin_die_rects", "m9_port_on_pin", "_clock_port_lines_base", "classify_port_box", "snap_track", "snap_track_y", "stub_box"}
CONSTS = {"M9_PORT_W_UM", "M9_PORT_L_UM", "M9_PORT_GAP_UM", "TAP_PIN_W_UM", "TAP_PIN_LEN_UM", "TAP_STUB_GAP_UM", "TAP_PORT_NEAR_X_UM", "TAP_STUB_IGNORE_MODEL_PG"}


def ns_for(fix, pin_rects, stub=None):
    ns = {"math": math, "os": __import__("os"), "TAP_STAGE_PIN_FIX": False, "TAP_M9_PORT_FIX": fix, "TAP_M9_TRY_TRACK": False, "TAP_M9_FIXED": [], "TAP_M9_UNFIXED": [], "_PIN_CACHE": {}, "_PIN_NAMES": [],
          "WRITTEN_PORTS": [], "TAP_PIN_PG_CLEAR": False, "TAP_PIN_SNAP": True, "TAP_STUB_ON_TERMINAL": False, "TAP_M8_PORTS": None, "TAP_STUB_OBS": None,
          "TAP_TERMINAL_LEF": lambda part: "x.lef", "die_m8_stripes": lambda P: [], "TAP_STUB_IGNORE_MODEL_PG": False, "TAP_PORT_NEAR_X_UM": 0.01}
    for n in tree.body:
        if isinstance(n, ast.Assign) and any(x.id in CONSTS for t in n.targets for x in ast.walk(t) if isinstance(x, ast.Name)) and "environ" not in ast.unparse(n):
            exec(compile(ast.Module([n], []), str(SRC), "exec"), ns)
        if isinstance(n, ast.ClassDef) and n.name == "StubRegistry":
            exec(compile(ast.Module([n], []), str(SRC), "exec"), ns)
        if isinstance(n, ast.FunctionDef) and n.name in FUNCS:
            exec(compile(ast.Module([n], []), str(SRC), "exec"), ns)
    ns["_lef_pin_rects"] = lambda lef, names: ({nm: [("M7",) + r for r in pin_rects] for nm in names}, None)
    ns["stub_on_terminal"] = stub or (lambda P, st, part, pin, x, y, lef, ok=None: (x, y))
    return ns


class P:
    parts = {"blk": {}}

    def to_die(self, part, xy):
        return xy


# tap at (10.00, 20.00): snapped M9 x = 10.00 (track 0.04 + k*0.08), the pin lies 0.3 um to the right -> a miss
TAPS = [("tp1", 10.0, 20.0, "blk", "clk", 0)]
PIN = [(10.30, 19.5, 10.60, 20.5)]


def lines(ns):
    return ns["_clock_port_lines_base"](P(), (1.0, 1.0), TAPS)


def test_default_off_the_miss_stays_an_m9_port():
    ns = ns_for(False, PIN)
    out = lines(ns)
    assert any("-pin_name tp1 -layer M9" in l for l in out) and ns["TAP_M9_FIXED"] == [] and ns["TAP_M9_UNFIXED"] == [] and not any("-layer M8" in l for l in out)


def test_on_a_miss_becomes_an_m8_stub_on_the_pin_and_is_recorded():
    ns = ns_for(True, PIN, stub=lambda P, st, part, pin, x, y, lef, ok=None: (10.45, 20.0))
    out = lines(ns)
    assert any("-pin_name tp1 -layer M8 -location {10.450 20.000}" in l for l in out) and not any("-pin_name tp1 -layer M9" in l for l in out)
    assert [f[:2] for f in ns["TAP_M9_FIXED"]] == [("tp1", "M8")] and ns["TAP_M9_UNFIXED"] == []
    assert [w[:2] for w in ns["WRITTEN_PORTS"] if w[0] == "tp1"] == [("tp1", "M8")]


def test_a_stub_that_does_not_overlap_the_pin_is_not_taken():
    ns = ns_for(True, PIN, stub=lambda P, st, part, pin, x, y, lef, ok=None: (11.5, 20.0))
    out = lines(ns)
    assert any("-pin_name tp1 -layer M9" in l for l in out) and ns["TAP_M9_FIXED"] == [] and [u[0] for u in ns["TAP_M9_UNFIXED"]] == ["tp1"]


def test_on_a_hit_stays_an_m9_port():
    ns = ns_for(True, [(9.9, 19.5, 10.1, 20.5)])
    out = lines(ns)
    assert any("-pin_name tp1 -layer M9" in l for l in out) and ns["TAP_M9_FIXED"] == []


def test_on_with_no_legal_stub_the_port_stays_and_is_listed_unfixed():
    def refuse(P, st, part, pin, x, y, lef, ok=None):
        raise ValueError("no terminal stub")
    ns = ns_for(True, PIN, stub=refuse)
    out = lines(ns)
    assert any("-pin_name tp1 -layer M9" in l for l in out) and ns["TAP_M9_UNFIXED"] == [("tp1", "no terminal stub")]


def test_a_plan_free_stage_tap_is_untouched():
    ns = ns_for(True, PIN)
    out = ns["_clock_port_lines_base"](P(), (1.0, 1.0), [("st1", 10.0, 20.0, "stage_part", "clk", 0)])
    assert any("-pin_name st1 -layer M9" in l for l in out) and ns["TAP_M9_FIXED"] == [] and ns["TAP_M9_UNFIXED"] == []


def test_strict_overlap_for_m9_ports_only_when_asked():
    c = ns_for(True, PIN)["classify_port_box"]
    touch = (9.98, 19.5, 10.30, 20.5)                       # edge touch of the pin 10.30..10.60
    assert c(touch, PIN)[0] == "OVERLAP"                    # main: an edge touch is an overlap
    assert c(touch, PIN, near_x=0.0, strict=True)[0] is None
    assert c((10.28, 19.5, 10.32, 20.5), PIN, near_x=0.0, strict=True)[0] == "OVERLAP"


def test_the_check_is_strict_only_with_the_flag():
    s = SRC.read_text()
    assert 'm9 = TAP_M9_PORT_FIX and w[1] == "M9"' in s and 'globals()["TAP_M9_PORT_FIX"] = True' in s and "TAP_M9_PORT_FIX = False" in s


# ---- geometry values (PR-REVIEW-4 on #1140: 23 mutants of the new coordinate code were green) ------------------------------------------------------------------
def approx(a, b, e=1e-9):
    return all(abs(x - y) <= e for x, y in zip(a, b)) and len(a) == len(b)


def test_the_m9_port_box_is_exactly_0_04_by_0_32_around_the_point():
    ns = ns_for(True, PIN)
    assert approx(ns["m9_port_box"](10.0, 20.0), (9.98, 19.84, 10.02, 20.16))
    assert (ns["M9_PORT_W_UM"], ns["M9_PORT_L_UM"], ns["M9_PORT_GAP_UM"]) == (0.04, 0.32, 0.04)


def test_an_edge_touch_is_a_miss_and_one_nanometre_of_overlap_is_a_hit_on_all_four_sides():
    ns = ns_for(True, PIN)
    box = ns["m9_port_box"](10.0, 20.0)                      # 9.98 .. 10.02 x 19.84 .. 20.16
    ov = ns["m9_overlaps"]
    assert not ov(box, [(10.02, 19.0, 10.5, 21.0)]) and ov(box, [(10.019, 19.0, 10.5, 21.0)])        # right edge
    assert not ov(box, [(9.0, 19.0, 9.98, 21.0)]) and ov(box, [(9.0, 19.0, 9.981, 21.0)])            # left edge
    assert not ov(box, [(9.0, 20.16, 11.0, 21.0)]) and ov(box, [(9.0, 20.159, 11.0, 21.0)])          # top edge
    assert not ov(box, [(9.0, 19.0, 11.0, 19.84)]) and ov(box, [(9.0, 19.0, 11.0, 19.841)])          # bottom edge


def test_two_m9_ports_need_0_04_between_them_in_x_and_in_y():
    ns = ns_for(True, PIN)
    box = ns["m9_port_box"](10.0, 20.0)
    ok = ns["m9_port_ok"]
    for dx, want in ((0.039, False), (0.04, True), (0.041, True)):         # taken box starts dx right of the box edge 10.02
        assert ok(box, [(10.02 + dx, 19.84, 10.06 + dx, 20.16)]) is want, dx
    for dy, want in ((0.039, False), (0.04, True), (0.041, True)):
        assert ok(box, [(9.98, 20.16 + dy, 10.02, 20.48 + dy)]) is want, dy
    assert ok(box, [(9.0, 19.84, 9.9, 20.16)]) and not ok(box, [(9.99, 19.9, 10.0, 20.0)])      # far away / inside


def test_the_track_search_takes_the_cheapest_track_and_stops_at_three_tracks():
    ns = ns_for(True, PIN)
    f = ns["m9_port_on_pin"]
    x, y = f([(10.20, 19.5, 10.60, 20.5)], 10.04, 20.0, [])
    assert abs(x - 10.20) < 1e-9 and abs(y - 20.0) < 0.1               # k = 2 (10.12 misses, 10.28 would also hit but costs more)
    assert f([(10.28, 19.5, 10.60, 20.5)], 10.04, 20.0, []) is not None   # k = 3 is the last track searched
    assert f([(10.30, 19.5, 10.60, 20.5)], 10.04, 20.0, []) is None      # k = 4 would be needed
    assert f([(10.20, 19.5, 10.60, 20.5)], 10.04, 20.0, [(10.18, 19.0, 10.22, 21.0)]) is not None   # taken at k = 2: the next legal track
    assert abs(f([(10.20, 19.5, 10.60, 20.5)], 10.04, 20.0, [(10.18, 19.0, 10.22, 21.0)])[0] - 10.20) > 0.04


def test_the_m9_fix_refuses_without_the_terminal_lef_or_a_pin_rectangle():
    import pytest
    ns = ns_for(True, PIN)
    ns["TAP_TERMINAL_LEF"] = None
    with pytest.raises(ValueError, match="needs the terminal LEF"):
        lines(ns)
    ns = ns_for(True, [])
    with pytest.raises(ValueError, match="no M7/M8 pin rectangle"):
        lines(ns)
    ns = ns_for(False, [])
    ns["TAP_TERMINAL_LEF"] = None
    assert any("-layer M9" in l for l in lines(ns))                      # flag off: nothing asked, nothing refused


def test_the_cli_refuses_the_m9_fix_without_the_terminal_lef_and_the_stage_fix_with_real_start_cells():
    s = SRC.read_text()
    assert '--tap-m9-port-fix needs --tap-stub-on-terminal' in s and 'OT_START_GL names real START cells' in s
    assert 'os.environ.get("OT_START_GL")' in s and 'getattr(a, "tap_stage_pin_fix", False) and os.environ.get("OT_START_GL")' in s


def test_the_one_nanometre_tolerance_of_the_overlap_and_the_spacing_tests():
    ns = ns_for(True, PIN)
    box = ns["m9_port_box"](10.0, 20.0)
    assert not ns["m9_overlaps"](box, [(10.02 - 5e-10, 19.0, 10.5, 21.0)])        # an overlap below 1 nm is a miss (rounding of the written 3 decimals)
    assert ns["m9_overlaps"](box, [(10.02 - 2e-9, 19.0, 10.5, 21.0)])
    assert ns["m9_port_ok"](box, [(10.06 - 5e-10, 19.84, 10.1, 20.16)])           # a spacing short by less than 1 nm is still the 0.04 rule
    assert not ns["m9_port_ok"](box, [(10.06 - 2e-9, 19.84, 10.1, 20.16)])
