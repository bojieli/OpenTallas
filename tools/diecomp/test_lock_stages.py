"""python3 -m pytest -q tools/diecomp/test_lock_stages.py"""
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "autoloop"))
import cutreq as C  # noqa: E402
import lock_stages as L  # noqa: E402

PLAN = dict(partitions=[dict(name="a", type="A"), dict(name="b", type="B")],
            ports=[dict(id="l__0", src=dict(part="a"), dst=dict(part="b")),
                   dict(id="m__0", src=dict(part="b"), dst=dict(part="a"))],
            lanes=[dict(id="l", ports=["l__0"]), dict(id="m", ports=["m__0"])],
            clock=dict(landing_network=dict(count_aligned_cycles={"l__0": 3, "m__0": 3})))
REPORT = dict(compare=dict(rises={"l__0": [3, 4], "m__0": [3, 4]}))


def lock():
    return L.from_calign(REPORT, PLAN, C.empty_lock("HEAD"), "sha")


def test_entries_pass_the_cutreq_lock_check_and_are_idempotent():
    first = lock()
    assert C.check_lock(first) == [] and L.from_calign(REPORT, PLAN, first, "sha") == first
    assert sorted(L.entries(first)) == ["l__0", "m__0"]


def test_apply_adds_the_stages_and_refuses_a_stale_lock():
    new, done = L.apply(PLAN, lock())
    assert new["clock"]["landing_network"]["count_aligned_cycles"] == {"l__0": 4, "m__0": 4}
    assert PLAN["clock"]["landing_network"]["count_aligned_cycles"]["l__0"] == 3 and len(done) == 2
    stale = dict(PLAN, clock=dict(landing_network=dict(count_aligned_cycles={"l__0": 3})))
    with pytest.raises(L.LockStageError):
        L.apply(stale, lock())


def test_a_crossing_on_a_zero_budget_loop_is_named_and_only_it_is_skipped():
    record = dict(kcred=dict(station_budget_cycles={"1": 0}),
                  loops=[dict(lane=1, region="r", rx_rtt=32, forward_lanes={"l": 2}, return_lanes={})])
    blocked = L.blocked_by_loops(PLAN, lock(), record)
    assert list(blocked) == ["l__0"]
    new, done = L.apply(PLAN, lock(), blocked)
    assert [d["port"] for d in done] == ["m__0"] and new["clock"]["landing_network"]["count_aligned_cycles"]["l__0"] == 3
    assert L.pending(done, "p", [])["equivalence"] == "PENDING"
