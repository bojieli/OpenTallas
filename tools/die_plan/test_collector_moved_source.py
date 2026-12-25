"""A collector source whose landing pins the plan moved is judged at the plan's site (LANDING-PIN-SYNC 12-03)."""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import landing_collector as LCO  # noqa: E402

TREE = dict(root=[0, 0], relays=[dict(q="rst_n_t21", xy=[1261, 129], depth=6, tap=21),
                                 dict(q="rst_n_t17", xy=[1268, 955], depth=6, tap=17)])


def case(plan_xy, plan_node):
    src = dict(name="ft2_i", node="rst_n_t21", tap=21, xy_um=[1278.72, 80.1])
    plan = dict(src, node=plan_node, tap=int(plan_node.split("t")[-1]), xy_um=plan_xy)
    old_tree = dict(root=[0, 0], relays=[dict(r) for r in TREE["relays"]])
    old_tree["relays"].append(dict(q="rst_n_t99", xy=[5, 5], depth=1, tap=99))
    ptype = dict(clock=dict(landing_contract=dict(collector_tree=TREE, collector_local_sources=[plan], collector_children=[])))
    return ptype, dict(tree=old_tree, local_sources=[src], children=[])


def test_moved_source_takes_plan_site_and_node():
    ptype, row = case([1278.72, 886.3], "rst_n_t17")
    got, ch = LCO.plan_keyed_sources(ptype, copy.deepcopy(row))
    assert got["local_sources"][0]["node"] == "rst_n_t17" and got["local_sources"][0]["xy_um"] == [1278.72, 886.3]
    assert len(ch) == 1


def test_unmoved_source_with_reachable_sidecar_node_is_unchanged():
    ptype, row = case([1278.72, 80.1], "rst_n_t17")
    got, ch = LCO.plan_keyed_sources(ptype, row)
    assert got is row and ch == []
