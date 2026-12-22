import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import pytest
import pinfix_core as P

RULE = {"M7": 40}


def pair(gap_x, ys=(0, 1000), ys2=(0, 2000)):
    return [["M7", 0, ys[0], 32, ys[1], "a"], ["M7", 32 + gap_x, ys2[0], 64 + gap_x, ys2[1], "b"]]


@pytest.mark.parametrize("gap", [4, 8, 13, 14, 39])
def test_close_pairs_are_reported_always(gap):
    rep, ed = P.analyse("blk", pair(gap), RULE)
    assert len(rep) == 1 and rep[0]["kind"] == "close" and rep[0]["dist_nm"] == gap and rep[0]["rule_nm"] == 40 and rep[0]["master"] == "blk"
    assert ed == {} and rep[0]["fixed"] is False                      # default: never trimmed
    assert rep[0]["contained"] is True                                # short pin inside the long one: report both, no silent trim


def test_exactly_the_rule_is_not_reported():
    assert P.analyse("blk", pair(40), RULE)[0] == []


def test_trim_option_only_when_the_short_pin_sticks_out():
    # short pin (a) 0..1500, long pin (b) 1000..3000, gap 8 in x: a can be cut to end 40 nm below b
    bx = [["M7", 0, 0, 32, 1500, "a"], ["M7", 40, 1000, 72, 3000, "b"]]
    rep, ed = P.analyse("blk", bx, RULE)
    assert rep[0]["kind"] == "close" and rep[0]["fixed"] is False and rep[0]["contained"] is False and ed == {}
    rep, ed = P.analyse("blk", [list(b) for b in bx], RULE, trim_close=True)
    assert rep[0]["fixed"] is True and rep[0]["now"] == [0, 0, 32, 960]            # 1000 - rule 40
    assert list(ed.values())[0] == (0, 0, 32, 960)


def test_contained_pin_is_never_trimmed_even_with_the_option():
    rep, ed = P.analyse("blk", pair(8), RULE, trim_close=True)
    assert rep[0]["fixed"] is False and rep[0]["contained"] is True and ed == {}


def test_overlap_keeps_the_legacy_fix_and_the_contained_failure():
    ov = [["M7", 0, 0, 32, 1500, "a"], ["M7", 16, 1000, 48, 3000, "b"]]
    rep, ed = P.analyse("blk", ov, RULE)
    assert rep[0]["kind"] == "overlap" and rep[0]["fixed"] is True and rep[0]["now"] == [0, 0, 32, 952]
    rep, ed = P.analyse("blk", [["M7", 0, 400, 32, 900, "a"], ["M7", 16, 0, 48, 2000, "b"]], RULE)
    assert rep[0]["fixed"] is False and rep[0]["contained"] is True


def test_same_net_and_far_pins_are_ignored_and_missing_rule_raises():
    assert P.analyse("blk", [["M7", 0, 0, 32, 100, "a"], ["M7", 10, 0, 42, 100, "a"]], RULE)[0] == []
    with pytest.raises(KeyError):
        P.analyse("blk", [["M9", 0, 0, 32, 100, "a"], ["M9", 40, 0, 72, 100, "b"]], RULE)
