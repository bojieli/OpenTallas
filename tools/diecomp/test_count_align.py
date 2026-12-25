"""count_align: the pass's own arithmetic (the solver it wraps has its own tests: tools/die_plan/test_count_align_*)."""
import copy
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import count_align as C  # noqa: E402


def plan():
    return dict(
        partitions=[dict(name="a", type="ta", origin_um=[0, 0]), dict(name="b", type="tb", origin_um=[100, 0]),
                    dict(name="c", type="tb", origin_um=[200, 0])],
        partition_types=dict(ta=dict(outline_um=[10, 10]), tb=dict(outline_um=[10, 10])),
        ports=[dict(id="l__0", src=dict(part="a", bus="o"), dst=dict(part="b", bus="i")),
               dict(id="l__1", src=dict(part="b", bus="o"), dst=dict(part="c", bus="i"))],
        lanes=[dict(id="l", ports=["l__0", "l__1"])],
        clock=dict(landing_network=dict(count_aligned_cycles={"l__0": 3, "l__1": 2})))


def sidecar(relay=False, k=5, src="b"):
    parts = {"b": dict(region="r", role="origin", src=None, stages=0)}
    if relay:
        parts["h"] = dict(region="r", role="relay", src="b", stages=2)
    return dict(ports=[dict(port="p", src=src, dst="x")],
                count_aligned=dict(parts=parts, ports={"p": dict(K=k, depth=4, sched_lat=4, freg=0)}))


def test_scoped_table_applies_the_relay_identity_to_changed_crossings_only():
    base, side = sidecar(), sidecar(relay=True, k=7, src="h")
    ports, rows = C.scoped_table(base, side)
    assert ports["p"]["K"] == 7 and rows[0]["K_old"] == 5 and rows[0]["K_new"] == 7
    assert C.scoped_table(base, copy.deepcopy(base)) == (base["count_aligned"]["ports"], [])


def test_scoped_table_refuses_a_k_that_is_not_the_identity():
    with pytest.raises(SystemExit):
        C.scoped_table(sidecar(), sidecar(relay=True, k=6, src="h"))


def test_stale_lock_is_refused():
    assert C.locked_cycles(plan(), dict(sched_lat={"l__0": 3, "l__1": 2})) == {"l__0": 3, "l__1": 2}
    with pytest.raises(SystemExit):
        C.locked_cycles(plan(), dict(sched_lat={"l__0": 4, "l__1": 2}))


def test_region_map_is_centre_in_box_and_fails_closed():
    side = dict(regions=[dict(tag="r0", box_um=[0, 0, 150, 20]), dict(tag="r1", box_um=[150, 0, 300, 20])])
    assert C.region_map(plan(), side) == {"a": "r0", "b": "r0", "c": "r1"}
    with pytest.raises(SystemExit):
        C.region_map(plan(), dict(regions=side["regions"][:1]))


def test_plus_entries_and_apply():
    rep = dict(compare=dict(rises={"l__0": [3, 4], "l__1": [2, 3]}))
    doc = C.plus_entries(plan(), rep, "s" * 64)
    assert doc["lag_delta_per_lane"] == {"l": dict(lag_scope="lane:tb:i", delta_cycles=2, crossings=["l__0", "l__1"])}
    assert len(doc["entries"]) == 2
    cycles = {"l__0": 3, "l__1": 2}
    assert C.apply_plus(cycles, doc) == {"l__0": 4, "l__1": 3} and cycles["l__0"] == 3
    with pytest.raises(SystemExit):                    # an entry made against another value is refused
        C.apply_plus({"l__0": 4, "l__1": 2}, doc)
    with pytest.raises(SystemExit):
        C.plus_entries(plan(), dict(compare=dict(rises={"l__0": [2, 3]})), "s" * 64)
