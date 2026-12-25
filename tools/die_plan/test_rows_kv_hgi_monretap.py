import copy

import pytest

import rows_kv_hgi_monretap as M


def relay(q, xy, depth=9, d="p"):
    return dict(q=q, d=d, xy=xy, depth=depth)


def fixture():
    raw = dict(partition_types={"kv3_hgi_v3": dict(clock=dict(landing_contract=dict(
        bands=dict(monitor_0=dict(rect_um=[0, 0, 10, 10]), monitor_1=dict(rect_um=[0, 0, 10, 10])),
        collector_children=[dict(index=0, seam=True, node="rst_n_t9", tap=9), dict(index=1, seam=True, node="rst_n_t2", tap=2)])))})
    side = dict(collector=dict(types=dict(kv3_hgi_v3=dict(children=[dict(index=0, node="rst_n_t9"), dict(index=1, node="rst_n_t2")]))))
    relays = [relay("rst_n_t9", (1500, 5)), relay("rst_n_t2", (20, 5)), relay("rst_n_t4", (6, 6), depth=8),
              relay("rst_n_t5", (60, 5))]
    return raw, side, relays


def test_only_the_far_monitor_moves_to_a_same_depth_tap():
    raw, side, relays = fixture()
    rows = M.retap(raw, lambda tn: relays, r"hgi", side)
    assert [(r["monitor"], r["old"], r["new"]) for r in rows] == [("u_cland_monitor_0", "rst_n_t9", "rst_n_t2")]
    ch = raw["partition_types"]["kv3_hgi_v3"]["clock"]["landing_contract"]["collector_children"]
    assert (ch[0]["node"], ch[0]["tap"]) == ("rst_n_t2", 2) and ch[1]["node"] == "rst_n_t2"
    assert side["collector"]["types"]["kv3_hgi_v3"]["children"][0]["node"] == "rst_n_t2"


def test_refuses_without_a_near_same_depth_tap():
    raw, _side, relays = fixture()
    with pytest.raises(ValueError):
        M.retap(raw, lambda tn: [relays[0], relays[2]], r"hgi")
    with pytest.raises(ValueError):
        M.retap(copy.deepcopy(fixture()[0]), lambda tn: [relays[0], relay("rst_n_t5", (900, 5))], r"hgi")
