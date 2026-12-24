#!/usr/bin/env python3
"""check_written_ports (die_trial.py) reads the view_core_taps pin names (clk_c0/clk_c1) of a closed type from the view LEF too (HEAD-START-SOLVE 12-24): a tap on such a pin
used to fail with "no pin in view".  A type without view_core_taps asks for exactly the view_taps names as before."""
import ast
from pathlib import Path

SRC = Path(__file__).with_name("die_trial.py")
tree = ast.parse(SRC.read_text())
ASKED = []


class P:
    parts = {"p1": {"type": "T"}}
    types = {"T": {"clock": {"view_taps": [("clk_a", 0, 0)], "view_core_taps": [("clk_c0", 0, 0)]}}}

    def to_type(self, part, xy):
        return xy


def ns_for():
    def lef_pin_rects(lef, names):
        ASKED.append(set(names))
        return {n: [("M7", 0.0, 0.0, 1.0, 1.0)] for n in names}, None
    ns = {"_lef_pin_rects": lef_pin_rects, "TAP_PORT_NEAR_X_UM": 0.01, "TAP_STAGE_PIN_FIX": False, "TAP_M9_PORT_FIX": False}
    for n in tree.body:
        if isinstance(n, ast.FunctionDef) and n.name in ("check_written_ports", "classify_port_box"):
            exec(compile(ast.Module([n], []), str(SRC), "exec"), ns)
    return ns


def run(types):
    P.types = types
    ASKED.clear()
    w = [("tp", "M9", 0.5, 0.5, 0.48, 0.34, 0.52, 0.66)]
    return ns_for()["check_written_ports"](P(), {"T": "v.lef"}, [("tp", 0, 0, "p1", "clk_c0", 0)], w)


def test_a_core_tap_pin_is_found_in_the_view():
    counts, near, bad = run({"T": {"clock": {"view_taps": [("clk_a", 0, 0)], "view_core_taps": [("clk_c0", 0, 0)]}}})
    assert ASKED == [{"clk_a", "clk_c0"}] and bad == [] and counts["T"]["OVERLAP"] == 1


def test_without_view_core_taps_the_request_is_unchanged():
    counts, near, bad = run({"T": {"clock": {"view_taps": [("clk_a", 0, 0)]}}})
    assert ASKED == [{"clk_a"}] and bad == [("T", "p1", "tp", "no pin in view")]
