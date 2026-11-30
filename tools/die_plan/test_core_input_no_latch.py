"""clock.core_input_lockup.no_latch (C-NK-LOCKUP-HALF-CYCLE)"""
import pytest

import bind as B
import gen_phys as G


def plan(**extra):
    cfg = {"modules": {"nk": ["n_a", "tap", "rst_n"]}, "all": True, "pipe": 1}
    cfg.update(extra)
    return {"clock": {"core_input_lockup": cfg}}


def test_absent_key_keeps_latch():
    assert not B.core_input_latch_dropped(plan(), "cbn")
    assert B.core_input_latch(plan(), "cbn", "nk", "n_a")
    assert G.core_input_direct_anchor(plan(), "cbn") == ""


def test_listed_type_drops_every_latch_and_keeps_pipe_and_anchor():
    p = plan(no_latch=["cbn"])
    assert not B.core_input_latch(p, "cbn", "nk", "n_a")
    assert not B.core_input_latch(p, "cbn", "nk", "rst_n")
    assert B.core_input_lockup(p, "cbn", "nk") == ("n_a", "tap", "rst_n")  # still the same ports (pipe registers stay)
    assert G.core_input_direct_anchor(p, "cbn") == "set nka_direct {n_a rst_n tap}\n"
    assert B.core_input_latch(p, "other", "nk", "n_a")


def test_true_and_bad_value():
    assert B.core_input_latch_dropped(plan(no_latch=True), "x")
    with pytest.raises(ValueError):
        B.core_input_latch_dropped(plan(no_latch="cbn"), "x")
