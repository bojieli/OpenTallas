"""rows_qc_phy_pg: the QC PHY supply-region row adds only die.pg.domains + phy_pg_macros and flips the PHY macros to powered.
python3 -m pytest -q tools/die_plan/test_rows_qc_phy_pg.py"""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pytest  # noqa: E402
import rows_qc_phy_pg as R  # noqa: E402


def plan():
    def ptype(w, h, module, inst, org, ow, oh):
        return dict(outline_um=[w, h], module=module, contents=[dict(inst=inst, module=module, origin_um=org, outline_um=[ow, oh], orient=None),
                                                                 dict(inst="u_glue", module="glue", origin_um=None, outline_um=None)])
    return dict(die=dict(outline_um=[5000, 5000], pg=dict(grid=[], partition_pg_max="M7")),
                partition_types=dict(coll_ucie=ptype(100, 300, "m", "u_io", [0, 0], 100, 100),
                                     phy_serdes=ptype(100, 200, "ot_x_phy", "u_s", [0, 4], 100, 196),
                                     phy_serdes_b=ptype(100, 200, "ot_x_phy", "u_s2", [0, 0], 100, 196),
                                     phy_ucie_kv=ptype(100, 100, "ot_k_phy", "u_k", [0, 0], 100, 100)),
                partitions={})


def test_phy_macro_needs_exactly_one_placed_phy():
    t = plan()["partition_types"]["phy_serdes"]
    t["contents"].append(dict(t["contents"][0], inst="u_second"))
    with pytest.raises(SystemExit):
        R.phy_macro(t)
    assert R.phy_macro(plan()["partition_types"]["coll_ucie"])["inst"] == "u_io"


def test_refuses_an_overlay_on_existing_domains():
    p = plan()
    p["die"]["pg"]["domains"] = [dict(name="x")]
    with pytest.raises(SystemExit, match="already present"):
        R.apply(p)


def test_domain_geometry_and_only_two_plan_paths_change(monkeypatch):
    import schema as S

    class FakePlan:
        def __init__(self, raw, path):
            self.parts = {"a": dict(type="phy_serdes", origin_um=[10, 20]), "b": dict(type="phy_serdes", origin_um=[10, 400]),
                          "c": dict(type="coll_ucie", origin_um=[0, 900]), "d": dict(type="phy_serdes_b", origin_um=[0, 0]),
                          "e": dict(type="phy_ucie_kv", origin_um=[0, 2000])}

        def to_die(self, part, pt):
            o = self.parts[part]["origin_um"]
            return (o[0] + pt[0], o[1] + pt[1])
    monkeypatch.setattr(S, "Plan", FakePlan)
    p = plan()
    base = copy.deepcopy(p)
    wins = [dict(name=f"io_{n}", part=n, rect_um=[0, 0, 1, 1 + i]) for i, n in enumerate("abcde")]
    with pytest.raises(SystemExit, match="exactly one die.io window"):
        R.apply(copy.deepcopy(p), windows=wins[:3])
    done, doms = R.apply(p, windows=wins)
    assert len(doms) == 5 and set(done) == set(R.TYPES)
    by = {d["name"]: d for d in doms}
    assert by["phy_a"]["rect_um"] == [0, 0, 1, 1] and by["phy_a"]["io"] == ["io_a"]
    assert by["phy_a"]["bumps"]["rect_um"] == by["phy_a"]["rect_um"]
    assert by["phy_a"]["nets"] == ["VDDPHY", "VSS"] and [g["layer"] for g in by["phy_a"]["grid"]] == ["M8", "M9"]
    # diff of the plan: only die.pg.domains and partition_types.<t>.phy_pg_macros
    p["die"]["pg"].pop("domains")
    for t in R.TYPES:
        assert p["partition_types"][t].pop("phy_pg_macros")
    assert p == base
