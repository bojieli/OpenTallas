import pytest

import rows_kv_hgi_collector as R


def type_():
    tree = dict(root=[0, 0], depth=2, relays=[dict(q="a", d="rst_root_n", xy=[300, 0]), dict(q="rst_n_t1", d="a", xy=[600, 0])])
    return dict(clock=dict(landing_contract=dict(collector_tree=tree, collector_local_sources=[dict(name="s", node="a", xy_um=[900, 0])])))


NATIVE = dict(root=[0, 0], depth=2, relays=[dict(q="a", d="rst_root_n", xy=[300, 0]), dict(q="rst_n_t1", d="a", xy=[600, 0]),
                                            dict(q="rst_n_t2", d="a", xy=[600, 40])])


def far(tn, t):
    lc = t["clock"]["landing_contract"]
    xy = {"rst_root_n": lc["collector_tree"]["root"], **{r["q"]: r["xy"] for r in lc["collector_tree"]["relays"]}}
    return [s for s in lc["collector_local_sources"] if R.man(xy[s["node"]], s["xy_um"]) > 405]


def test_source_moves_to_a_reachable_relay_and_sidecar_follows():
    raw = dict(partition_types=dict(kv3_hgi_v3=type_()))
    raw, rep, changed = R.apply(raw, R.DEFAULT_TYPES, lambda t: NATIVE, far)
    s = raw["partition_types"]["kv3_hgi_v3"]["clock"]["landing_contract"]["collector_local_sources"][0]
    assert changed == ["kv3_hgi_v3"] and s["node"] in ("rst_n_t1", "rst_n_t2") and s["tap"] in (1, 2)
    assert rep["kv3_hgi_v3"]["boot_delta"] == [1, 1] and rep["kv3_hgi_v3"]["after"] == 0
    side = dict(collector=dict(types=dict(kv3_hgi_v3=dict(local_sources=[dict(name="s", node="a")]))))
    assert R.sync_sidecar(side, raw, changed) == 1 and side["collector"]["types"]["kv3_hgi_v3"]["local_sources"][0]["node"] == s["node"]


def test_unreachable_source_leaves_the_type_alone():
    t = type_()
    t["clock"]["landing_contract"]["collector_local_sources"][0]["xy_um"] = [5000, 0]
    raw = dict(partition_types=dict(kv3_hgi_v3=t))
    _, rep, changed = R.apply(raw, R.DEFAULT_TYPES, lambda t: NATIVE, far)
    assert changed == [] and rep["kv3_hgi_v3"]["status"] == "blocked"
    assert raw["partition_types"]["kv3_hgi_v3"]["clock"]["landing_contract"]["collector_local_sources"][0]["node"] == "a"
    with pytest.raises(SystemExit):
        R.apply(dict(partition_types={}), R.DEFAULT_TYPES, lambda t: NATIVE, far)
