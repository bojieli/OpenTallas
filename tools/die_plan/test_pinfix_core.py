import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import pytest
import pinfix_core as P

TABLE = {("M7", "x"): 32.0, ("M7", "y"): 40.0}


def rule(layer, axis):
    if (layer, axis) not in TABLE:
        raise KeyError(f"empty rule {layer} {axis}")
    return TABLE[(layer, axis)]


def U(nm, dbu=1000):      # nm -> dbu
    return round(nm * dbu / 1000)


def box(layer, x0, y0, x1, y1, net, dbu=1000):
    return [layer, U(x0, dbu), U(y0, dbu), U(x1, dbu), U(y1, dbu), net]


def side(gap, dbu=1000, y1=1000, y2=2000):
    return [box("M7", 0, 0, 32, y1, "a", dbu), box("M7", 32 + gap, 0, 64 + gap, y2, "b", dbu)]


@pytest.mark.parametrize("dbu", [1000, 2000, 4000])
@pytest.mark.parametrize("gap", [4, 8, 13, 14])
def test_side_by_side_below_32_reported_in_nm_whatever_the_dbu(gap, dbu):
    rep, ed = P.analyse("blk", side(gap, dbu), rule, dbu)
    assert len(rep) == 1 and rep[0]["kind"] == "close" and rep[0]["dist_nm"] == gap and rep[0]["rule_x_nm"] == 32.0 and rep[0]["rule_y_nm"] == 40.0
    assert rep[0]["contained"] is True and ed == {}


def test_side_by_side_32_and_39_follow_the_x_rule():
    assert P.analyse("blk", side(32), rule, 1000)[0] == []          # = rule: clean
    assert P.analyse("blk", side(31), rule, 1000)[0] != []


def test_tip_to_tip_uses_the_y_rule_36_is_reported_40_is_not():
    t = lambda g: [box("M7", 0, 0, 32, 500, "a"), box("M7", 0, 500 + g, 32, 1000, "b")]
    rep, _ = P.analyse("blk", t(36), rule, 1000)
    assert len(rep) == 1 and rep[0]["dy_nm"] == 36 and rep[0]["rule_y_nm"] == 40.0
    assert P.analyse("blk", t(40), rule, 1000)[0] == []


def test_sweep_cutoff_neither_misses_nor_invents():
    # a long box early, a distant box beyond the rule, a close box later in y order: only the close pair is reported
    bx = [box("M7", 0, 0, 32, 3000, "a"), box("M7", 40, 100, 72, 200, "b"), box("M7", 40, 3039, 72, 3500, "c"), box("M7", 400, 3010, 432, 3500, "d")]
    rep, _ = P.analyse("blk", bx, rule, 1000)
    pairs = sorted(tuple(sorted(r["pins"])) for r in rep)
    assert pairs == [("a", "b"), ("a", "c")]                           # c: tip 39 nm above a (y rule 40) and side overlap -> reported; d is far in x
    far = [box("M7", 0, 0, 32, 100, "a"), box("M7", 0, 140, 32, 300, "b")]            # exactly 40 in y: clean
    assert P.analyse("blk", far, rule, 1000)[0] == []


def test_trim_option_and_contained_never_trimmed():
    bx = [box("M7", 0, 0, 32, 1500, "a"), box("M7", 40, 1000, 72, 3000, "b")]
    rep, ed = P.analyse("blk", bx, rule, 1000)
    assert rep[0]["kind"] == "close" and rep[0]["fixed"] is False and rep[0]["contained"] is False and ed == {}
    rep, ed = P.analyse("blk", [list(b) for b in bx], rule, 1000, trim_close=True)
    assert rep[0]["fixed"] is True and rep[0]["now_nm"] == [0, 0, 32, 960]           # 1000 - rule_y 40
    assert list(ed.values())[0] == (0, 0, 32, 960)
    rep, ed = P.analyse("blk", side(8), rule, 1000, trim_close=True)
    assert rep[0]["fixed"] is False and rep[0]["contained"] is True and ed == {}


def test_edits_come_back_in_dbu():
    bx = [box("M7", 0, 0, 32, 1500, "a", 4000), box("M7", 40, 1000, 72, 3000, "b", 4000)]
    rep, ed = P.analyse("blk", bx, rule, 4000, trim_close=True)
    assert list(ed.values())[0] == (0, 0, 128, 3840) and rep[0]["now_nm"] == [0, 0, 32, 960]


def test_overlap_keeps_the_legacy_fix_and_the_contained_failure():
    ov = [box("M7", 0, 0, 32, 1500, "a"), box("M7", 16, 1000, 48, 3000, "b")]
    rep, _ = P.analyse("blk", ov, rule, 1000)
    assert rep[0]["kind"] == "overlap" and rep[0]["fixed"] is True and rep[0]["now_nm"] == [0, 0, 32, 952]
    rep, _ = P.analyse("blk", [box("M7", 0, 400, 32, 900, "a"), box("M7", 16, 0, 48, 2000, "b")], rule, 1000)
    assert rep[0]["fixed"] is False and rep[0]["contained"] is True


def test_same_net_ignored_and_empty_rule_table_stops():
    assert P.analyse("blk", [box("M7", 0, 0, 32, 100, "a"), box("M7", 10, 0, 42, 100, "a")], rule, 1000)[0] == []
    with pytest.raises(KeyError):
        P.analyse("blk", [box("M9", 0, 0, 32, 100, "a"), box("M9", 40, 0, 72, 100, "b")], rule, 1000)


def test_shared_rule_function_of_pin_gap():
    import pin_gap_rules as R
    assert R.min_gap_nm("M7", "x") == 32 and R.min_gap_nm("M7", "y") == 40
    rep, _ = P.analyse("blk", [box("M7", 0, 0, 32, 500, "a"), box("M7", 0, 536, 32, 1000, "b")], R.min_gap_nm, 1000)
    assert rep and rep[0]["rule_y_nm"] == 40
    with pytest.raises(R.RuleError):
        P.analyse("blk", [box("M99", 0, 0, 32, 500, "a")], R.min_gap_nm, 1000)


def test_corner_pair_judged_by_distance_like_the_scan():
    """two min-width M7 wires, dx 35, dy 10: distance 36.4 < 40 corner rule. The per-axis test skipped it while pin_gap_rules.pair_gap_nm reports it."""
    import pin_gap_rules as PR
    boxes = [box("M7", 0, 0, 32, 1000, "a"), box("M7", 32 + 35, 1000 + 10, 64 + 35, 2000, "b")]
    rep0, _ = P.analyse("blk", boxes, rule, 1000)
    assert rep0 == []                                                       # old per-axis behaviour (no pair_gap): the pair was missed
    rep, ed = P.analyse("blk", boxes, rule, 1000, pair_gap=PR.pair_gap_nm, pair_rule=PR.pair_min_xy, max_rule=PR.max_gap_nm)
    assert len(rep) == 1 and rep[0]["kind"] == "close" and rep[0]["dx_nm"] == 35 and rep[0]["dy_nm"] == 10 and not ed
    far = [box("M7", 0, 0, 32, 1000, "a"), box("M7", 32 + 35, 1000 + 25, 64 + 35, 2000, "b")]      # distance 43.0 >= 40: not a violation
    assert P.analyse("blk", far, rule, 1000, pair_gap=PR.pair_gap_nm, pair_rule=PR.pair_min_xy, max_rule=PR.max_gap_nm)[0] == []


# ---- explicit trim list (block owner's boxes): only listed pins are trimmed, nothing else, never silently
HOST = [box("M7", 764024, 216048, 764104, 216480, "rst_start_raw_5"), box("M7", 764112, 215904, 764144, 216672, "clk")]
LIST = {("blk", "rst_start_raw_5"): {"layer": "M7", "new_nm": [764024, 216048, 764056, 216480]}}


def test_listed_trim_replaces_only_the_listed_pin_box():
    rep, ed = P.analyse("blk", [list(b) for b in HOST], rule, 1000, trim_boxes=LIST)
    assert len(rep) == 1 and rep[0]["fixed"] is True and rep[0]["listed"] is True and rep[0]["trimmed_pin"] == "rst_start_raw_5"
    assert rep[0]["was_nm"] == [764024, 216048, 764104, 216480] and rep[0]["now_nm"] == [764024, 216048, 764056, 216480] and rep[0]["gap_after_nm"] == 56
    assert list(ed.values()) == [(764024, 216048, 764056, 216480)]


def test_unlisted_pair_stays_reported_and_the_legacy_y_trim_is_off():
    rep, ed = P.analyse("blk", [list(b) for b in HOST], rule, 1000, trim_boxes={})
    assert len(rep) == 1 and rep[0]["fixed"] is False and ed == {}
    other = {("blk", "zzz"): LIST[("blk", "rst_start_raw_5")]}
    assert P.analyse("blk", [list(b) for b in HOST], rule, 1000, trim_boxes=other)[1] == {}
    bx = [box("M7", 0, 0, 32, 1500, "a"), box("M7", 40, 1000, 72, 3000, "b")]               # a legacy-trimmable pair: not trimmed while a list is given
    rep, ed = P.analyse("blk", bx, rule, 1000, trim_close=True, trim_boxes={})
    assert rep[0]["fixed"] is False and ed == {}


def test_listed_box_must_lie_inside_the_old_box_and_clear_the_rule():
    wider = {("blk", "rst_start_raw_5"): {"layer": "M7", "new_nm": [764024, 216048, 764056, 216482]}}     # clears the rule but sticks 2 nm out of the old box
    rep, ed = P.analyse("blk", [list(b) for b in HOST], rule, 1000, trim_boxes=wider)
    assert rep[0]["fixed"] is False and ed == {}
    short = {("blk", "rst_start_raw_5"): {"layer": "M7", "new_nm": [764024, 216048, 764084, 216480]}}      # gap 28 nm < 32: does not clear
    rep, ed = P.analyse("blk", [list(b) for b in HOST], rule, 1000, trim_boxes=short)
    assert rep[0]["fixed"] is False and rep[0]["listed_but_not_clearing"] == "rst_start_raw_5" and ed == {}
    wrong_layer = {("blk", "rst_start_raw_5"): {"layer": "M6", "new_nm": [764024, 216048, 764056, 216480]}}
    assert P.analyse("blk", [list(b) for b in HOST], rule, 1000, trim_boxes=wrong_layer)[1] == {}


def test_listed_trim_in_dbu_4000():
    bx = [box("M7", 764024, 216048, 764104, 216480, "rst_start_raw_5", 4000), box("M7", 764112, 215904, 764144, 216672, "clk", 4000)]
    rep, ed = P.analyse("blk", bx, rule, 4000, trim_boxes=LIST)
    assert list(ed.values()) == [(U(764024, 4000), U(216048, 4000), U(764056, 4000), U(216480, 4000))] and rep[0]["fixed"] is True
