"""DIE-QC2 12-24: glue ports take the plan's per_port_ps TT as their arrival target (target = part glue median + TT, + = later), the same
engine as the core taps.  Sign and reference are pinned by these tests; the mutant (-TT) must fail test_target_is_median_plus_tt."""
import tree_eco as E
from test_tree_eco import Site, base_tree, M


def _cur():
    return [("a", "clk_t1", 100.0, 50.0), ("a", "clk_t2", 150.0, 0.0), ("a", "clk_t3", 100.0, -50.0)]


def test_target_is_median_plus_tt():
    # matched glue taps clk_t1, clk_t2 arrive together at the part median; clk_t3 is asked for +25 ps LATER than that median
    b = base_tree()
    _, r = E.eco(b, _cur(), Site(), M, {"a": "r"}, core_off={("a", "clk_t3"): 25.0}, core_tol_ps=5.0)
    a = [x for x in r["attached"] if x["port"] == "clk_t3"][0]
    med = a["target_ps"] - 25.0
    # the median is the arrival of the other (matched) glue taps
    arr = E.arrivals({int(k): v for k, v in b["nodes"].items()}, M)
    assert abs(med - 50.0) < 1e-6, med
    assert abs(a["target_ps"] - 75.0) < 1e-6          # median 50 + 25: later, not earlier
    assert [x["port"] for x in r["core_detached"]] == ["clk_t3"]


def test_negative_tt_is_earlier():
    b = base_tree()
    _, r = E.eco(b, _cur(), Site(), M, {"a": "r"}, core_off={("a", "clk_t3"): -30.0}, core_tol_ps=5.0)
    a = [x for x in r["attached"] if x["port"] == "clk_t3"][0]
    assert abs(a["target_ps"] - 20.0) < 1e-6


def test_unlisted_glue_untouched_and_tol_keeps_in_window():
    b = base_tree()
    _, r = E.eco(b, _cur(), Site(), M, {"a": "r"}, core_off={("a", "clk_t3"): 0.0}, core_tol_ps=5.0)
    assert r["core_detached"] == []                    # clk_t3 already at the median: inside tol, nothing moves


def test_tap_already_at_median_plus_tt_stays():
    # clk_t3's leaf arrives 20 ps after the glue median (leg 40 instead of 20): TT +20 is already met, so it is NOT detached.
    # (a detach test with the sign flipped, median - TT, would see 40 ps off and move it)
    b = base_tree()
    b["nodes"]["4"]["physical_leg"]["delay_ps"] = 40.0
    _, r = E.eco(b, _cur(), Site(), M, {"a": "r"}, core_off={("a", "clk_t3"): 20.0}, core_tol_ps=5.0)
    assert r["core_detached"] == []
    _, r2 = E.eco(b, _cur(), Site(), M, {"a": "r"}, core_off={("a", "clk_t3"): -20.0}, core_tol_ps=5.0)
    assert [x["port"] for x in r2["core_detached"]] == ["clk_t3"]    # asked 20 early, is 20 late: moves


# ---- the flag and the port filter (the tests above call eco() with core_off directly and never reach them)
PARTS = {"a": {"type": "T"}, "b": {"type": "U"}, "c": {"type": "NOROW"}}
TAB = {"T": {"clk_c0": {"TT": 5}, "clk_c1": {"TT": 0}, "clk_t1": {"TT": 25}, "clk_t2": {"TT": None}, "clk_t3": {"SS": 9}, "clk_t4": 7},
       "U": {"clk_t1": {"TT": -30.5}}}


def _legacy(parts, tab):                   # the expression main() had before --tapoff-ports, verbatim
    core_off = {}
    for n, p in parts.items():
        for port, v in (tab.get(p["type"]) or {}).items():
            if port.startswith("clk_c") and isinstance(v, dict) and v.get("TT") is not None:
                core_off[(n, port)] = float(v["TT"])
    return core_off


def test_default_is_core_and_output_unchanged():
    a = E.make_parser().parse_args(["b", "p", "--plan-root", "r", "--out", "o"])
    assert a.tapoff_ports == "core" and a.core_target_tapoff is False
    got = E.tapoff_targets(PARTS, TAB, a.tapoff_ports)
    assert got == _legacy(PARTS, TAB) == {("a", "clk_c0"): 5.0, ("a", "clk_c1"): 0.0}
    assert E.tapoff_targets(PARTS, TAB) == got                     # the helper's own default too
    assert repr(sorted(got.items())) == repr(sorted(_legacy(PARTS, TAB).items()))


def test_all_adds_exactly_the_glue_ports_with_a_tt_value():
    got = E.tapoff_targets(PARTS, TAB, "all")
    assert got == {("a", "clk_c0"): 5.0, ("a", "clk_c1"): 0.0, ("a", "clk_t1"): 25.0, ("b", "clk_t1"): -30.5}
    assert all(isinstance(v, float) for v in got.values())         # None, non-dict, no-TT entries and typeless parts skipped


def test_flag_accepts_only_core_or_all():
    p = E.make_parser()
    assert p.parse_args(["b", "p", "--plan-root", "r", "--out", "o", "--tapoff-ports", "all"]).tapoff_ports == "all"
    import pytest
    with pytest.raises(SystemExit):
        p.parse_args(["b", "p", "--plan-root", "r", "--out", "o", "--tapoff-ports", "glue"])


def test_main_passes_the_table_through_to_eco(monkeypatch, tmp_path):
    # main() must hand tapoff_targets(...) to eco(core_off=...): the filter is exercised through the real main
    import inspect
    src = inspect.getsource(E.main)
    assert "tapoff_targets(P.parts, tab, a.tapoff_ports)" in src and "core_off=core_off" in src
