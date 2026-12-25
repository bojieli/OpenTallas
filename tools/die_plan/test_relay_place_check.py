"""RELAYPLACE: one relay planted inside a routed block turns the gate red; streets, free strips and proven places stay green"""
import copy
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_gate_pre as PG
import relay_place_check as R

SHA = "ab" * 32


def plan(sites, rule="fail", label="DeepSeek ROM S81 die", orient="R0", **reset):
    r = dict(die_relays={"b": dict(parent="a", site=0, sites_um=sites)}, **reset)
    if rule:
        r["relay_place_rule"] = rule
    return dict(die=dict(label=label), reset=r, partition_types=dict(leaf=dict(outline_um=[1000., 600.]), street_stn__a__b=dict(outline_um=[100., 600.])),
                partitions=[dict(name="a", type="leaf", origin_um=[0., 0.], orient=orient), dict(name="st__a__b__jog", type="street_stn__a__b", origin_um=[1000., 0.]),
                            dict(name="b", type="leaf", origin_um=[1200., 0.])])


GOOD = [[1050., 300.], [1150., 300.], [500., 700.]]      # street station, free strip, above the blocks


def test_free_and_street_places_pass():
    assert R.findings(plan(GOOD)) == []


def test_one_planted_relay_is_red_and_named():
    f = R.findings(plan(GOOD + [[500., 300.]]))
    assert len(f) == 1 and f[0].startswith("FAIL RELAYPLACE hop to b: 1 relay") and "#3 (500.000, 300.000) in a (leaf)" in f[0]


@pytest.mark.parametrize("x,bad", [(1193.6, True), (1193.5, False)])
def test_the_start_twin_counts_too(x, bad):
    assert bool(R.findings(plan([[x, 300.]]))) is bad      # the twin ends 6.48 um right of the place, the block begins at 1200


@pytest.mark.parametrize("orient,q", [("R0", [200., 100.]), ("MX", [200., 500.]), ("MY", [800., 100.]), ("R180", [800., 500.])])
def test_proof_is_by_place_in_the_block_frame(orient, q):
    ok = dict(leaf=dict(db=SHA, sites_um=[q]))
    assert R.findings(plan([[200., 100.]], orient=orient, relay_place_proof=ok)) == []
    assert R.findings(plan([[200., 101.]], orient=orient, relay_place_proof=ok))
    assert R.findings(plan([[200., 100.]], orient=orient, relay_place_proof=dict(leaf=dict(db="todo", sites_um=[q]))))
    assert R.findings(plan([[200., 100.]], orient="R90", relay_place_proof=ok))      # unknown frame: never proven


def test_without_the_rule_s81_warns_and_other_dies_are_silent():
    bad = [[500., 300.]]
    f = R.findings(plan(bad, rule=None))
    assert len(f) == 1 and f[0].startswith("WARN RELAYPLACE 1 of 1")
    assert R.findings(plan(bad, rule=None, label="QC")) == []
    assert R.findings(plan(bad, label="QC"))[0].startswith("FAIL")
    assert R.findings(plan(bad, rule="off")) == []


def test_a_typo_or_an_unreadable_row_is_red():
    assert R.findings(plan(GOOD, rule="Fail"))[0].startswith("FAIL RELAYPLACE")
    p = plan([["x", 1.]])
    assert R.findings(p)[0].startswith("FAIL RELAYPLACE-UNCHECKED")
    q = copy.deepcopy(plan(GOOD))
    del q["partitions"][0]["origin_um"]
    assert R.findings(q)[0].startswith("FAIL RELAYPLACE-UNCHECKED")


def test_the_gate_calls_it_and_blocks():
    import gate_policy as GP
    assert "RELAYPLACE" in PG.CLASSES and GP.token_class("RELAYPLACE") is None and "RELAYPLACE" not in GP.SKIP_IN_BLOCK
    src = Path(PG.__file__).read_text()
    i = src.index('if "RELAYPLACE" not in skip:')
    assert "findings += RP.findings(_load(plan) or {})" in src[i:i + 400]


@pytest.mark.parametrize("die,s81", [("s81", True), ("S81 die", True), ("qwen_ctl", False), ("die_s810", False), (None, False), (dict(label="x S81"), True)])
def test_die_may_be_a_plain_name(die, s81):
    p = plan([[500., 300.]], rule=None)
    p["die"] = die
    assert bool(R.findings(p)) is s81


def test_a_plan_without_die_relays_or_partitions_is_silent_and_a_broken_reset_is_red():
    assert R.findings(dict(die="s81")) == [] and R.findings(dict(die="s81", reset={})) == []
    assert R.findings(dict(die="s81", reset="x"))[0].startswith("FAIL RELAYPLACE-UNCHECKED")
    assert R.findings(dict(die="s81", reset=dict(die_relays=["x"])))[0].startswith("FAIL RELAYPLACE-UNCHECKED")


def one_block(xy, size=(1000., 600.), origin=(0., 0.), orient="R0", more=()):
    """finding lines for one relay at xy beside block `a` (and the blocks `more`: (name, origin, size))"""
    blocks = [("a", origin, size, orient)] + [(n, o, s, "R0") for n, o, s in more]
    return R.findings(dict(die="s81", reset=dict(relay_place_rule="fail", die_relays=dict(b=dict(sites_um=[list(xy)]))),
                           partition_types={"t_" + n: dict(outline_um=list(s)) for n, o, s, _ in blocks},
                           partitions=[dict(name=n, type="t_" + n, origin_um=list(o), orient=q) for n, o, s, q in blocks]))


@pytest.mark.parametrize("orient", ["R90", "R270", "MXR90", "MYR90"])
def test_a_turned_block_has_width_and_height_swapped(orient):
    assert not one_block((800., 300.), orient=orient) and one_block((800., 300.))      # 600 wide now, 1000 before
    assert one_block((300., 800.), orient=orient) and not one_block((300., 800.))


@pytest.mark.parametrize("xy,bad", [((1002.1, 300.), True), ((1002.2, 300.), False),      # left end: 2.16 um left of the place
                                    ((700., 600.1), True), ((700., 600.2), False),        # half height 0.135 um, block below
                                    ((700., 49.9), True), ((700., 49.8), False)])         # and block above
def test_left_end_and_half_height_count(xy, bad):
    assert bool(one_block(xy, origin=(0., 50.), size=(1000., 550.))) is bad


@pytest.mark.parametrize("xy,origin,size", [((499., 300.), (502., 100.), (300., 400.)),      # block starts just right of the 500 um line
                                            ((501., 300.), (100., 100.), (399.5, 400.)),     # ends just left of it
                                            ((300., 499.9), (100., 500.01), (400., 300.)),   # starts just above
                                            ((300., 500.05), (100., 100.), (400., 399.95))])  # ends just below
def test_a_block_just_across_a_search_line_is_found(xy, origin, size):
    assert one_block(xy, origin=origin, size=size)


def test_overlapping_blocks_count_a_relay_once():
    f = one_block((500., 300.), more=[("c", (400., 200.), (500., 500.))])
    assert len(f) == 1 and "hop to b: 1 relay(s)" in f[0]
