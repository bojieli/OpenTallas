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
