import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_pvjoinlink as R  # noqa: E402


def _plan(dx=540.0):
    join = dict(inst="pv__u_g0_j", module=R.JOIN)
    pairs = [dict(inst=f"pvg0_p{k}", module="kv3_pv_pair", origin_um=[50.0 + dx * (k % 2), 100.0 * k], outline_um=[380.16, 190.08])
             for k in range(4)]
    rows = [dict(inst="pv_u_g0_j", port="sf", side="sink", D=1, bits=[0, 2]), dict(inst="pv__u_T1Q0_r0", port="y", side="sink", D=4)]
    t = dict(hard_cores=[join] + pairs, relay_depth=rows)
    mod = {p: 3 for p in R.PORTS}
    return dict(partition_types=dict(kv3_pv_a=t), clock=dict(core_link_pipe=dict(types=["x"], modules={R.JOIN: mod})))


def test_types_are_the_side_by_side_ones():
    assert R.chosen_types(_plan()) == ["kv3_pv_a"] and R.chosen_types(_plan(0.0)) == []


def test_apply_moves_join_sink_rows_into_the_link_pipe():
    plan, rep = R.apply(_plan(), ["kv3_pv_a"])
    t = plan["partition_types"]["kv3_pv_a"]
    assert [r["inst"] for r in t["relay_depth"]] == ["pv__u_T1Q0_r0"]
    assert plan["clock"]["core_link_pipe"]["types"] == ["x", "kv3_pv_a"]
    assert rep["kv3_pv_a"]["relay_flops_removed"] == 3 and not rep["kv3_pv_a"]["was_piped"]


def test_unequal_depth_refused():
    p = _plan()
    p["clock"]["core_link_pipe"]["modules"][R.JOIN]["sf"] = 2
    with pytest.raises(ValueError):
        R.apply(p, ["kv3_pv_a"])


def test_seat_is_pushed_off_the_keepout_and_long_hop_reported():
    box = [(100.0, -50.0, 200.0, 50.0)]
    hop, pushed, left = R.leg((0.0, 0.0), (300.0, 0.0), 1, box)
    assert pushed == 1 and left == 0 and hop > 150.0
    assert R.leg((0.0, 0.0), (800.0, 0.0), 3, []) == (200.0, 0, 0)
    assert R.leg((0.0, 0.0), (2000.0, 0.0), 3, [])[0] > 405.0


def _type_and_pins(dx):
    cores = [dict(inst="pv__u_g0_j", module=R.JOIN)] + [dict(inst=f"pvg0_p{k}", module="kv3_pv_pair") for k in range(4)]
    pins = {"pv__u_g0_j": {p: [(0.0, 0.0)] for p in R.PORTS}}
    for k in range(4):
        pins[f"pvg0_p{k}"] = {"s0__ts": [(dx, 0.0)], "s1__fault": [(dx, 10.0)]}
    return dict(hard_cores=cores), pins.__getitem__


def test_check_type():
    t, pins = _type_and_pins(760.0)
    r = R.check_type(t, pins, [], 3, 405.0)
    assert r["ok"] and r["flops_added"] == 3 * 6 and r["max_rank_hop_um"] == 192.5
    t, pins = _type_and_pins(1700.0)
    assert not R.check_type(t, pins, [], 3, 405.0)["ok"]
