import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / (name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


CACHE = dict(plans={
    "head": dict(die="s81_head", plan_types={"hd_turn_a": "ot_s81hd_turn_a", "hd_tile": "ot_s81hd_tile"}, signed_types={"hd_turn_a": []}),
    "qc": dict(die="qwen_compute", plan_types={"sle_x": "sle_x"}, signed_types={})})


def test_alias_of_a_signed_name_counts_once():
    C = load("count_hourly")
    rows = [("s81_head", "ot_s81hd_turn_a", "t"), ("s81_head", "ot_s81hd_turn_a__a1_0101", "t"), ("s81_head", "ot_s81hd_tile_p", "t")]
    m = C.any_plan_members(CACHE, rows)
    assert list(m["defer"]) == [] and list(m["retired"]) == [("s81_head", "ot_s81hd_tile_p")]


def test_alias_of_an_unsigned_name_still_counts_once_under_that_name(monkeypatch):
    C = load("count_hourly")
    monkeypatch.setattr(C.count_alias, "aliases", lambda path=None: {("s81_head", "ot_s81hd_tile"): "hd_tile"})
    m = C.any_plan_members(CACHE, [("s81_head", "ot_s81hd_tile", "t"), ("s81_head", "hd_tile", "t")])
    assert list(m["defer"]) == [("s81_head", "hd_tile")] and m["retired"] == {}


def test_owner_retired_type_is_never_counted():
    C = load("count_hourly")
    rows = [("qwen_compute", "coll_ucie", "t"), ("qwen_compute", "qfd_qc_coll_ucie_part", "t")]
    assert C.any_plan_members(CACHE, rows) == dict(defer={}, retired={})
    P = load("release_tree_plan")
    assert list(P.owner_retired_types("qwen_compute", {"coll_ucie": {}, "sle_x": {}})) == ["coll_ucie"]
    assert P.owner_retired_types("s81", {"coll_ucie": {}}) == {}


def test_the_twelve_owner_aliases():
    A = load("count_alias").aliases()
    owner = {k: v for k, v in A.items() if not k[1].endswith("_part")}
    assert len(owner) == 12 and sorted(d for d, _ in owner).count("s81_head") == 8
    assert A[("s81_head", "hd_lep0N_w_part")] == "hd_lep0N_w"
