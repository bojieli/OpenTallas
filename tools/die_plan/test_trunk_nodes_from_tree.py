"""trunk_nodes_from_tree: the built-clock file reach_relay_plan --trunks reads, made from a die clock tree (tree.json + ctree.v)."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import trunk_nodes_from_tree as T
import reach_relay_plan as RP

CTREE = """module ctree (root, t_q__clk_t0, t_q__clk_t1);
  input root; output t_q__clk_t0, t_q__clk_t1;
  wire n0, rn1_0, n1;
  BUFx24_ASAP7_75t_R b0 (.A(root), .Y(n0));
  CKINVDCx16_ASAP7_75t_R r1_0 (.A(n0), .Y(rn1_0));
  BUFx24_ASAP7_75t_R b1 (.A(rn1_0), .Y(n1));
  assign t_q__clk_t0 = n0;
  assign t_q__clk_t1 = n1;
endmodule
"""


def tree():
    return dict(meta=dict(site_legal=dict(detoured_legs=2)),
                sites={"b0": [0.0, 3.0], "r1_0": [230.0, 3.0], "b1": [455.0, 3.0]},
                taps=[dict(port="t_q__clk_t0", xy=[1.0, 3.0], path=["b0"]), dict(port="t_q__clk_t1", xy=[456.0, 3.0], path=["b0", "r1_0", "b1"])])


def plan():
    nodes = [dict(id="s0", clock_node="t_q__clk_t0", clock_node_xy_um=[1.0, 3.0]), dict(id="s1", clock_node="t_q__clk_t1", clock_node_xy_um=[456.0, 3.0])]
    return dict(clock=dict(landing_network=dict(start_tree=dict(provider=dict(nodes=nodes, edges=[])))))


def test_legs_and_stages_are_read_from_the_tree_and_the_netlist():
    d = T.build(tree(), CTREE, plan())
    assert d["schema"] == "opentallas.qc_trunk_nodes.v1" and d["detoured_legs_total"] == 2
    assert [(l["a"], l["b"], l["net"]) for l in d["legs"]] == [("b0", "r1_0", "n0"), ("r1_0", "b1", "rn1_0")]
    assert d["stages"]["s1"]["clock_net"] == "n1" and d["stages"]["s1"]["clock_node_xy_um"] == [456.0, 3.0] and d["stages"]["s0"]["region"] == "die"


def test_the_file_is_accepted_by_reach_relay_plan_loader():
    st, segs, meta = RP.load_trunks(T.build(tree(), CTREE, plan()))
    assert set(st) == {"s0", "s1"} and len(segs) == 2 and RP.by_region(segs, meta)["die"]


@pytest.mark.parametrize("what", ["site", "net", "tap", "empty"])
def test_refusals(what):
    t, c, p = tree(), CTREE, plan()
    if what == "site":
        del t["sites"]["r1_0"]
    if what == "net":
        c = c.replace("CKINVDCx16_ASAP7_75t_R r1_0 (.A(n0), .Y(rn1_0));", "")
    if what == "tap":
        c = c.replace("assign t_q__clk_t1 = n1;", "")
    if what == "empty":
        t["taps"] = [dict(port="t_q__clk_t0", xy=[1.0, 3.0], path=["b0"])]
    with pytest.raises(T.TrunkError):
        T.build(t, c, p)


def test_cli_writes_the_file_and_refuses_with_rc_2(tmp_path, capsys):
    for n, v in (("tree.json", json.dumps(tree())), ("ctree.v", CTREE), ("plan.json", json.dumps(plan()))):
        (tmp_path / n).write_text(v)
    args = ["--tree", str(tmp_path / "tree.json"), "--ctree", str(tmp_path / "ctree.v"), "--plan", str(tmp_path / "plan.json"), "--out", str(tmp_path / "o.json")]
    assert T.main(args) == 0 and json.loads((tmp_path / "o.json").read_text())["schema"] == T.SCHEMA
    (tmp_path / "ctree.v").write_text(CTREE.replace("assign t_q__clk_t1 = n1;", ""))
    assert T.main(args) == 2 and "REFUSED" in capsys.readouterr().err


def test_a_leg_shared_by_many_taps_is_one_leg():
    t = tree()
    t["taps"] += [dict(port="t_q__clk_t1", xy=[456.0, 3.0], path=["b0", "r1_0", "b1"]) for _ in range(5)]
    assert len(T.build(t, CTREE, plan())["legs"]) == 2
