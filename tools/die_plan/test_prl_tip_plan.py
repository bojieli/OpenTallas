"""Physical examples for guarded M4/M5 projections, coordinates in nm."""
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from prl_tip_plan import Pair, plan


PAIR = Pair("M4", 99, 100, 12, 36, "patch", "tail")
BARS = {0: [0, 100], 48: [99, 220]}
BOTH = {(0, 100): ("patch", 43), (48, 99): ("tail", 43)}


def test_one_nm_patch_and_protected_owner():
    assert plan(BARS, BARS, [PAIR], {}) == ([], [PAIR])
    assert plan(BARS, BARS, [PAIR], {(0, 100): ("patch", 43)}) == (
        [(0, 100, 143, "patch")], [])
    assert plan(BARS, BARS, [PAIR], BOTH) == ([(48, 99, 56, "tail")], [])


def test_split_for_both_merged_and_signal_clearance():
    # One pin cuts the room on the upper track. A lower-track wire limits
    # the other side. 20 + 23 is the only feasible solution.
    merged = {0: [0, 100, 168, 250], 48: [-80, 28, 99, 220]}
    wire = {0: merged[0], 48: BARS[48]}
    assert plan(merged, wire, [PAIR], BOTH) == (
        [(0, 100, 120, "patch"), (48, 99, 76, "tail")], [])


def test_pin_end_is_immovable_even_with_budget():
    wire = {0: [0, 95], 48: [105, 220]}
    assert plan(BARS, wire, [PAIR], BOTH) == ([], [PAIR])


def test_unchanged_tight_gap_and_facing_diagonal():
    bars = {**BARS, -48: [139, 250], 48: [20, 60, 99, 220]}
    assert plan(bars, bars, [PAIR], BOTH) == ([], [PAIR])


def test_clock_guard_and_m5_reversal():
    pair = Pair("M5", 99, 100, 12, 36, "clock", "data")
    bars = {48: BARS[0], 0: BARS[48]}
    assert plan(bars, bars, [pair], {(48, 100): ("data", 43)}) == (
        [(48, 100, 143, "data")], [])


def test_shared_space_propagates_or_rolls_back():
    # 100 and 170 have 22 nm to share. The latter has to move by 21,
    # forcing the first request to use at least 42 nm on a different track.
    bars = {0: [0, 100, 170, 280], 48: [99, 191]}
    b = Pair("M4", 170, 191, 12, 36, "right", "tail")
    caps = {**BOTH, (0, 170): ("right", 21), (48, 191): ("tail", 2)}
    result = plan(bars, bars, [PAIR, b], caps)
    assert result == plan(bars, bars, [b, PAIR], caps)
    assert result == ([(0, 170, 149, "right"), (48, 99, 56, "tail"),
                       (48, 191, 193, "tail")], [])
    caps[48, 99] = ("tail", 41)
    assert plan(bars, bars, [PAIR, b], caps) == (
        [(0, 170, 149, "right"), (48, 191, 193, "tail")], [PAIR])


def test_wire_only_projection_can_reject_pin_merge():
    wire = {0: [0, 100], 48: [99, 220], 96: [-100, 110]}
    merged = {**wire, 96: [-100, 160]}
    with pytest.raises(ValueError, match="unresolved overlap changed"):
        plan(merged, wire, [PAIR], {**BOTH, (48, 99): ("tail", 20)})


def test_reject_wrong_owner_or_malformed_geometry():
    with pytest.raises(ValueError, match="allowance"):
        plan(BARS, BARS, [PAIR], {(48, 99): ("wrong", 1)})
    with pytest.raises(ValueError, match="sorted"):
        plan(BARS, {0: [1, 2, 2, 5]}, [PAIR], BOTH)
    with pytest.raises(ValueError, match="matching metal"):
        plan({0: BARS[0]}, BARS, [PAIR], BOTH)
    with pytest.raises(ValueError, match="mixed"):
        plan(BARS, BARS, [PAIR, Pair("M5", 99, 100, 12, 36, "x", "y")], BOTH)


def test_propagate_to_an_accepted_request_then_undo_on_failure():
    # The two facing tips on track 0 can grow by only 11 nm in total.
    # Growing the left bar forces a previously accepted request at 159
    # to move its other tip instead.
    bars = {0: [0, 100, 159, 280], 48: [99, 183]}
    second = Pair("M4", 159, 183, 12, 36, "right", "tail")
    caps = {**BOTH, (0, 159): ("right", 20), (48, 183): ("tail", 19),
            (48, 99): ("tail", 33)}
    assert plan(bars, bars, [PAIR, second], caps) == (
        [(0, 100, 110, "patch"), (0, 159, 158, "right"),
         (48, 99, 66, "tail"), (48, 183, 202, "tail")], [])
    caps[48, 183] = ("tail", 18)
    assert plan(bars, bars, [PAIR, second], caps) == (
        [(0, 159, 148, "right"), (48, 183, 192, "tail")], [PAIR])


def test_legal_44_nm_and_zero_overlap_are_outside_planner():
    for length in (0, 44):
        pair = Pair("M4", 100 - length, 100, 12, 36, "patch", "tail")
        with pytest.raises(ValueError, match="invalid adjacent-track pair"):
            plan(BARS, BARS, [pair], BOTH)
