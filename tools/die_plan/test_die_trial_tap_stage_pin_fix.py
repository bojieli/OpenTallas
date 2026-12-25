#!/usr/bin/env python3
"""--tap-stage-pin-fix of die_trial.py (DIE-HEAD private patch TAPFIX2, COORD 12-24): a START-stage anchor tap must overlap its assumed anchor M7 pin (0.4 x 0.27 um around the tap
point); the kit moves a missing M9 port to an overlapping M8 track y, else to an M8 stub; the written-port check judges stage taps on that pin.  DEFAULT OFF.  Functions by ast."""
import ast, math
from pathlib import Path

SRC = Path(__file__).with_name("die_trial.py")
tree = ast.parse(SRC.read_text())
FUNCS = {"m9_port_box", "m9_overlaps", "m9_port_ok", "stage_anchor_rect", "stage_tap_on_pin", "_clock_port_lines_base", "classify_port_box", "check_written_ports", "snap_track", "snap_track_y", "stub_box"}
CONSTS = {"M9_PORT_W_UM", "M9_PORT_L_UM", "M9_PORT_GAP_UM", "TAP_PIN_W_UM", "TAP_PIN_LEN_UM", "TAP_STUB_GAP_UM", "TAP_PORT_NEAR_X_UM", "ANCHOR_PIN_HALF_UM"}


def ns_for(fix, taper=None):
    ns = {"math": math, "TAP_STAGE_PIN_FIX": fix, "TAP_M9_PORT_FIX": False, "TAP_M9_FIXED": [], "TAP_M9_UNFIXED": [], "_PIN_CACHE": {}, "_PIN_NAMES": [], "WRITTEN_PORTS": [],
          "TAP_PIN_PG_CLEAR": False, "TAP_PIN_SNAP": True, "TAP_STUB_ON_TERMINAL": False, "TAP_M8_PORTS": None, "TAP_STUB_OBS": None, "TAP_TERMINAL_LEF": None,
          "die_m8_stripes": lambda P: [], "TAP_STUB_IGNORE_MODEL_PG": False, "pin_die_rects": lambda *a: [], "tap_pin_pg_clear": taper or (lambda *a, **k: (_ for _ in ()).throw(ValueError("no stub")))}
    for n in tree.body:
        if isinstance(n, ast.Assign) and any(x.id in CONSTS for t in n.targets for x in ast.walk(t) if isinstance(x, ast.Name)):
            exec(compile(ast.Module([n], []), str(SRC), "exec"), ns)
        if isinstance(n, ast.ClassDef) and n.name == "StubRegistry":
            exec(compile(ast.Module([n], []), str(SRC), "exec"), ns)
        if isinstance(n, ast.FunctionDef) and n.name in FUNCS:
            exec(compile(ast.Module([n], []), str(SRC), "exec"), ns)
    return ns


class P:
    parts = {"blk": {"type": "T"}}
    types = {"T": {}}

    def to_die(self, part, xy):
        return xy

    def to_type(self, part, xy):
        return xy


# the stage tap at (10.00, 20.10): the snapped M9 y (20.12, 20.04 ... on the M8 y grid) may leave the 0.4 x 0.27 anchor pin around the point
TAPS = [("st1", 10.0, 20.10, "stage_part", "clk", 0)]


def lines(ns, taps=TAPS):
    return ns["_clock_port_lines_base"](P(), (1.0, 1.0), taps)


def test_default_off_nothing_changes():
    ns = ns_for(False)
    ns["snap_track_y"] = lambda v, rails=None: v + 0.5      # the snapped port misses its anchor: only the flag may act on it
    out = lines(ns)
    assert any("-pin_name st1 -layer M9" in l for l in out) and ns["TAP_M9_FIXED"] == [] and ns["TAP_M9_UNFIXED"] == []


def test_on_a_port_that_overlaps_the_anchor_is_left_alone():
    ns = ns_for(True)
    out = lines(ns, [("st1", 10.0, 20.12, "stage_part", "clk", 0)])      # snapped (10.04, ~20.12) lies inside 0.4 x 0.27 around the point
    assert any("-pin_name st1 -layer M9" in l for l in out) and ns["TAP_M9_FIXED"] == [] and ns["TAP_M9_UNFIXED"] == []


def test_on_a_missing_port_takes_an_m9_y_that_overlaps_the_anchor():
    ns = ns_for(True)
    # force a miss: the anchor pin is the rect around (x0_, y0_) = (10.0, 20.1) +- (0.2, 0.105); the snapped y is moved there by stage_tap_on_pin
    ns["snap_track_y"] = lambda v, rails=None: v + 0.5
    out = lines(ns)
    f = ns["TAP_M9_FIXED"]
    assert len(f) == 1 and f[0][1] == "M9" and f[0][4] == "stage-anchor" and abs(f[0][3][1] - 20.10) < 0.11
    assert any("-pin_name st1 -layer M9" in l for l in out)


def test_the_moved_port_keeps_the_m9_spacing_to_the_ports_already_written():
    ns = ns_for(True)
    pr = ns["stage_anchor_rect"](10.0, 20.10)
    taken = [ns["m9_port_box"](10.0, 20.45)]      # blocks the unmoved y 20.10 (box top 20.26 is within 0.04 of 20.29), not a lower one
    yy = ns["stage_tap_on_pin"](pr, 10.0, 20.10, taken)
    assert yy is not None and ns["m9_port_ok"](ns["m9_port_box"](10.0, yy), taken) and ns["m9_overlaps"](ns["m9_port_box"](10.0, yy), [pr])


def test_a_plan_part_tap_is_not_a_stage_tap():
    ns = ns_for(True)
    ns["snap_track_y"] = lambda v, rails=None: v + 0.5
    lines(ns, [("tp1", 10.0, 20.10, "blk", "clk", 0)])
    assert ns["TAP_M9_FIXED"] == []


def test_the_check_judges_stage_taps_on_the_anchor_only_with_the_flag():
    def run(fix, written_y):
        ns = ns_for(fix)
        w = [("st1", "M9", 10.0, written_y, 9.98, written_y - 0.16, 10.02, written_y + 0.16)]
        return ns["check_written_ports"](P(), {}, [("st1", 10.0, 20.10, "stage_part", "clk", 0)], w, declared={"stage_part"}), 
    (c_on, near, bad), = run(True, 20.10)
    assert bad == [] and c_on["stage_anchor"]["OVERLAP"] == 1
    (c_on, near, bad), = run(True, 21.50)
    assert bad and bad[0][0] == "stage_anchor"
    (c_off, near, bad), = run(False, 21.50)
    assert bad == [] and "stage_anchor" not in c_off


def test_wiring():
    s = SRC.read_text()
    assert 'globals()["TAP_STAGE_PIN_FIX"] = True' in s and "TAP_STAGE_PIN_FIX = False" in s


def test_the_anchor_pin_is_0_4_by_0_21_around_the_tap_point_and_the_nearest_y_wins():
    ns = ns_for(True)
    r = ns["stage_anchor_rect"](10.0, 20.0)
    assert all(abs(a - b) < 1e-9 for a, b in zip(r, (9.8, 19.895, 10.2, 20.105)))
    pr = ns["stage_anchor_rect"](10.0, 20.10)
    assert abs(ns["stage_tap_on_pin"](pr, 10.0, 20.10, []) - 20.10) < 1e-9                       # the unsnapped pin y is the cheapest
    blocked = [ns["m9_port_box"](10.0, 20.45)]
    yy = ns["stage_tap_on_pin"](pr, 10.0, 20.10, blocked)
    assert yy is not None and abs(yy - 20.10) > 1e-9 and abs(yy - 20.10) <= 0.2 and ns["m9_port_ok"](ns["m9_port_box"](10.0, yy), blocked)
    assert ns["stage_tap_on_pin"](pr, 10.0, 20.10, [ns["m9_port_box"](10.0, 20.10)]) is None      # a pin only 0.21 tall: no y keeps 0.04 from a port on it
